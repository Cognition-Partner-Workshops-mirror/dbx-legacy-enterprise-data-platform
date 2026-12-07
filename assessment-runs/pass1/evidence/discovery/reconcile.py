"""Verify and reconcile the E1 fixture attachments without executing any input."""
import csv
import hashlib
import json
import re
import shutil
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[2]
SINK = ROOT / "exports/prod-pack/accepted"
INV = ROOT / "inventory"
SYSTEMS = {"sql-wwi-oltp": "WideWorldImporters", "sql-wwi-dw": "WideWorldImportersDW",
           "sql-wwi-staging": "WideWorldImportersStaging"}
KINDS = {"U": "table", "V": "view", "P": "procedure", "PC": "procedure", "FN": "function", "IF": "function",
         "TF": "function", "FS": "function", "FT": "function", "SO": "sequence", "ET": "external_table",
         "SN": "other", "TR": "other"}
HEADERS = {
    "environment": "database_name product_version compatibility_level capture_utc query_store_enabled",
    "objects": "schema_name name type type_description module_sha256",
    "row-estimates": "schema_name name estimated_rows reserved_bytes partition_count",
    "indexes": "schema_name name index_name type_desc is_primary_key is_unique column_name key_ordinal partition_ordinal",
    "governance": "role_name class_desc permission_name state_desc schema_name name minor_id",
    "query-store-coverage": "actual_state_desc query_capture_mode_desc stale_query_threshold_days interval_length_minutes first_interval_utc last_interval_utc",
    "query-store-statements": "query_id module_schema module_name interval_start_utc interval_end_utc execution_type_desc executions total_duration_ms",
    "query-store-procedures": "module_schema module_name interval_start_utc interval_end_utc execution_type_desc observed_statement_queries statement_executions total_statement_duration_ms",
    "normalized-usage-synthetic": "system_id template_digest normalized_template principal_hash client_label interval_start_utc interval_end_utc executions total_duration_ms",
    "jobs": "job_name job_id enabled schedule_name freq_type freq_interval freq_subday_type freq_subday_interval freq_relative_interval freq_recurrence_factor active_start_date active_start_time source_timezone",
    "history": "job_name job_id window_start_utc window_end_utc runs failures last_run_utc total_duration_seconds",
}
UNAVAILABLE = {"ssis-wwi-stock-run-history.csv", "ssis-wwi-custom-run-history.csv", "pbi-wwi-usage.csv",
               "pbi-wwi-deployed-metadata.csv", "ssas-wwi-deployed-metadata.csv"}
SAFE = re.compile(r"(?i)password\s*[:=]|access[_ ]token\s*[:=]|-----BEGIN [A-Z ]*PRIVATE KEY|jdbc:|Server=|https?://|@[\w.-]+\.[a-z]{2,}")
HEX = re.compile(r"(?i)[0-9a-f]{64}\Z")
TEMPLATE = re.compile(r"(?i)(?:SELECT|EXEC)\s+[\w\s\[\].,()=*?<>@+-]+\Z")


def digest(value):
    return hashlib.sha256(value).hexdigest()


def utc(value):
    dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if dt.utcoffset() is None or dt.utcoffset().total_seconds():
        raise ValueError("Expected a UTC timestamp")
    return dt


def require(test, message):
    if not test:
        raise ValueError(message)


def key(system, kind, name):
    return f"{system}:{kind}:" + quote(name.casefold(), safe="._-$").lower()


def read(name):
    return json.loads((INV / f"{name}.json").read_text())


def save(name, doc):
    (INV / f"{name}.json").write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")


def load(attachments):
    manifest_path, = attachments.glob("*/manifest.json")
    manifest = json.loads(manifest_path.read_text())
    require((manifest["version"], manifest["environment"], manifest["run_id"], manifest["digest_algorithm"]) ==
            ("e1-prod-pack@2", "production", "e1-wwi-pass1", "SHA-256"), "Wrong pack identity")
    issued = utc(manifest["generated_at_utc"])
    require(manifest["owner_attestation"]["object_scope_complete"] is True, "Missing scoped object visibility attestation")
    allowed = {f"{s}-{k}.csv": (s, k) for s in SYSTEMS for k in HEADERS if k not in {"jobs", "history"}}
    allowed.update({f"{s}-normalized-usage-observed.csv": (s, "normalized-usage-observed") for s in SYSTEMS})
    allowed.update({f"agent-wwi-{k}.csv": ("agent-wwi", k) for k in ("jobs", "history")})
    allowed.update({name: None for name in UNAVAILABLE})
    seen, accepted, missing, data, originals = set(), [], [], {}, {}
    for f in manifest["files"]:
        n = f["file_name"]
        require(n not in seen and n in allowed, "Duplicate or out-of-scope manifest entry")
        seen.add(n)
        pair = allowed[n]
        if pair:
            manifest_kind = "normalized-usage" if pair[1].startswith("normalized-usage-") else pair[1]
            require((f["system_id"], f["artifact_kind"]) == (pair[0], manifest_kind), f"{n}: manifest system/type mismatch")
        found = list(attachments.glob(f"*/{n}"))
        if f["rows"] is None:
            require(not found and f["sha256"] is None and f["exclusions_or_missing_reason"],
                    f"{n}: missing-file attestation mismatch")
            missing.append(n)
            continue
        require(pair and pair[1] in HEADERS and len(found) == 1, f"{n}: undeclared or duplicate attachment")
        kind = pair[1]
        b = found[0].read_bytes()
        require(digest(b) == f["sha256"], f"{n}: SHA-256 mismatch")
        require(not SAFE.search(b.decode("utf-8")), f"{n}: prohibited field patterns; quarantine")
        require(type(f["rows"]) is int and f["rows"] >= 0 and utc(f["capture_at_utc"]) <= issued,
                f"{n}: invalid count or capture date")
        synth = kind.endswith("-synthetic")
        expected = ("synthetic", "synthetic_fixture") if synth else ("production", "observed_production")
        require((f["environment"], f["evidence_class"]) == expected, f"{n}: evidence class mismatch")
        with found[0].open(encoding="utf-8", newline="") as stream:
            reader = csv.DictReader(stream)
            require(reader.fieldnames == HEADERS[kind].split(), f"{n}: unexpected columns")
            rows = []
            for row in reader:
                require(None not in row and all(v is not None and "\n" not in v and "\r" not in v for v in row.values()),
                        f"{n}: invalid record shape")
                rows.append(row)
        require(len(rows) == f["rows"], f"{n}: row count mismatch")
        if kind == "objects":
            require(f["complete"] is True and "HASHBYTES" in f["digest_comparability"], f"{n}: completeness or digest unknown")
            require(all(row["type"].strip() in KINDS and row["schema_name"] and row["name"] and
                        (not row["module_sha256"] or HEX.fullmatch(row["module_sha256"])) for row in rows),
                    f"{n}: invalid object row")
        if kind == "environment":
            require(len(rows) == 1 and rows[0]["database_name"] == SYSTEMS[pair[0]], "Database identity mismatch")
        if synth:
            first, last = utc(f["coverage_start_utc"]), utc(f["coverage_end_utc"])
            require((last - first).days == 90 and f["fixture_generation_method"], f"{n}: invalid fixture window/provenance")
            for r in rows:
                require(r["system_id"] == pair[0] and TEMPLATE.fullmatch(r["normalized_template"]) and
                        not re.search(r"\b\d+\b", r["normalized_template"]) and
                        digest(r["normalized_template"].encode()) == r["template_digest"] and
                        HEX.fullmatch(r["principal_hash"]) and
                        first <= utc(r["interval_start_utc"]) < utc(r["interval_end_utc"]) <= last,
                        f"{n}: invalid or unsafe synthetic template")
        if kind == "history" or kind.startswith("query-store-"):
            # Short/partial observations cannot become a complete 90-day counter.
            require(f["complete"] is not True, f"{n}: review apparent complete observation before allowing usage claims")
        if kind in {"query-store-statements", "query-store-procedures"}:
            require(all(utc(r["interval_start_utc"]) < utc(r["interval_end_utc"]) <= issued for r in rows),
                    f"{n}: invalid interval")
        if kind == "jobs":
            require(f["complete"] is True and all(r["source_timezone"] == "UTC" and r["job_name"].startswith("WWI - ")
                                                  for r in rows), f"{n}: incorrect Agent scope")
        where = "synthetic" if synth else "observed"
        originals[n] = (found[0], where)
        data[pair] = rows
        accepted.append(n)
    extras = {x.name for x in attachments.glob("*/*.csv")} - set(accepted)
    require(not extras and seen == set(allowed), "Unmanifested CSV or missing expected declaration; quarantine")
    for n, (source, where) in originals.items():
        target = SINK / where / n
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
    shutil.copyfile(manifest_path, SINK / "manifest.json")
    return manifest, data, accepted, missing, digest(manifest_path.read_bytes())


def reconcile(manifest, data):
    doc, orch = read("assets"), read("orchestration-map")
    assets = {a["id"]: a for a in doc["assets"]}
    provenance = doc["value_provenance"]
    mapping_doc = read("target-map")
    mappings = {row["asset"]: row for row in mapping_doc["mappings"]}
    seen_prod = set()
    drift_examples = defaultdict(list)
    system_counts = Counter()
    comparisons = Counter()
    profile = {f["file_name"]: f for f in manifest["files"]}
    existing_jobs = {j["asset"]: j for j in orch["jobs"]}

    def register(system, kind, name, filename, n):
        k = key(system, kind, name)
        ref = dict(kind="file", ref=f"exports/prod-pack/accepted/observed/{filename}#L{n}",
                   checksum=profile[filename]["sha256"], extractor="agent-authored:prod-intake@1")
        if k not in assets:
            assets[k] = dict(id=k,system=system,kind=kind,name=name,
                             family="orchestration" if kind=="etl_job" else "routine" if kind in {"procedure","function"}
                                    else "dataset" if kind in {"table","view","external_table"} else "other",
                             presence=dict(nonprod=False,prod=None,drift="unknown"),sources=[],
                             owner="technical owner",confidence="medium",assessed_depth="inventory",
                             metrics=dict(parse_status="not_applicable"),
                             usage=dict(window_days=90,coverage_days=None,executions=None,distinct_users=None,source="none",usage_tier="unknown"),
                             disposition="Undecided",decided_by="agent",
                             rationale="Production catalog only; definition/lineage depth and readiness not established.")
            provenance[k] = {"":"FACT","/presence/nonprod":"INFERRED","/family":"INFERRED","/disposition":"INFERRED",
                             "/rationale":"INFERRED","/confidence":"INFERRED"}
            mappings[k] = dict(asset=k,disposition="Undecided",target_kind="none",target_name=None,target_path=None,
                               confidence="medium",notes="Production-only observation; blocked on definition and handoff.")
        a=assets[k]
        require(k not in seen_prod, f"{system}: duplicate canonical production object")
        if ref not in a["sources"]:
            a["sources"].append(ref)
        a["presence"]["prod"]=True
        provenance[k]["/presence/prod"]="FACT"
        provenance[k]["/presence/drift"]="INFERRED"
        a["owner"]="technical owner"
        seen_prod.add(k)
        system_counts[system]+=1
        return k,a

    for system in SYSTEMS:
        baseline={}
        f=ROOT/"exports/discovery"/f"{system}-objects.jsonl"
        for l in f.read_text().splitlines():
            row=json.loads(l)
            baseline[key(system,KINDS[row["type"].strip()],row["schema_name"]+"."+row["name"])]=row["module_sha256"]
        for n,row in enumerate(data[system,"objects"],2):
            k,a=register(system,KINDS[row["type"].strip()],row["schema_name"]+"."+row["name"],f"{system}-objects.csv",n)
            old=baseline.get(k)
            new=row["module_sha256"]
            if k not in baseline:
                drift="prod_only"
                comparisons["prod_only"]+=1
            elif old and new:
                drift="none" if old.casefold()==new.casefold() else "definition_differs"
                comparisons[drift]+=1
            else:
                drift="unknown"
                comparisons["unknown"]+=1
            a["presence"]["drift"]=drift
            if drift in {"prod_only","definition_differs","none"} and len(drift_examples[drift])<5:
                drift_examples[drift].append(k)
        for k in baseline.keys()-seen_prod:
            assets[k]["presence"].update(prod=False,drift="nonprod_only")
            provenance[k].update({"/presence/prod":"INFERRED","/presence/drift":"INFERRED"})
            comparisons["nonprod_only"]+=1

    for n,row in enumerate(data["agent-wwi","jobs"],2):
        k,a=register("agent-wwi","etl_job",row["job_name"],"agent-wwi-jobs.csv",n)
        schedule = (row["schedule_name"] + "; freq_type=" + row["freq_type"] + "; UTC") if row["schedule_name"] else None
        entry = existing_jobs.setdefault(k,dict(asset=k,scheduler="SQL Server Agent",runs=[],proposed_target="undecided"))
        entry.update(schedule=schedule,trigger="time" if row["freq_type"] in {"1","4","8","16","32"} else "unknown",
                     calendar_sensitive=row["freq_type"] in {"16","32"},sla=None,
                     notes="Production fixture job metadata; msdb history is header-only with incomplete coverage. Invocation targets not exported.")
    for k,j in existing_jobs.items():
        if k not in seen_prod:
            assets[k]["presence"]["prod"]=False
            provenance[k]["/presence/prod"]="INFERRED"
            j["notes"] += " Not in the complete WWI-prefix deployed Agent list on this fixture; retained as a static candidate."
    orch["jobs"]=sorted(existing_jobs.values(),key=lambda j:j["asset"])
    buckets={name:[] for name in ("assessed","shared_utility","unreachable","unresolved")}
    for k in sorted(seen_prod):
        a=assets[k]
        p=a["presence"]
        if p["drift"]=="prod_only" or not a["metrics"].get("statements") and a["kind"]=="etl_job":
            bucket="unreachable"
        elif a["metrics"]["parse_status"] in {"failed","partial"} and a["kind"] in {"procedure","function","view"}:
            bucket="unresolved"
        else:
            bucket="assessed"
        buckets[bucket].append(k)
    doc["coverage"]=dict(prod_objects=None,**buckets)
    doc["assets"]=sorted(assets.values(),key=lambda a:a["id"])
    mapping_doc["mappings"]=sorted(mappings.values(),key=lambda a:a["asset"])
    save("assets",doc)
    save("orchestration-map",orch)
    save("target-map",mapping_doc)
    return dict(deployed_by_system=system_counts,confirmed=len(seen_prod),estate_denominator=None,
                coverage_buckets={k:len(v) for k,v in buckets.items()},module_comparisons=comparisons,
                drift_examples=drift_examples,query_store_counts={s:len(data[s,"query-store-statements"]) for s in SYSTEMS},
                agent_history_records=len(data["agent-wwi","history"]),synthetic_records=sum(
                    len(data.get((s,"normalized-usage-synthetic"),[])) for s in SYSTEMS),
                usage_window_complete=False)


def main():
    manifest,data,accepted,missing,sha=load(Path(sys.argv[1]))
    summary=reconcile(manifest,data)
    summary.update(accepted=sorted(accepted),missing=sorted(missing),manifest_sha256=sha,
                   decision="Accepted as E1 fixture evidence. Scope is not actual customer production; no workload ranking from synthetic or short evidence.")
    (SINK/"intake-summary.json").write_text(json.dumps(summary,indent=2)+"\n")
    print(f"E1 intake: {len(accepted)} validated CSVs, {len(missing)} explicitly unavailable; "
          f"{summary['confirmed']} confirmed scoped objects/jobs; {summary['synthetic_records']} synthetic rows kept separate.")
    print(json.dumps({k:summary[k] for k in ("deployed_by_system","coverage_buckets","module_comparisons","query_store_counts")}))


if __name__=="__main__":
    main()
