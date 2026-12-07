"""Verify the E1 DBA attachment set, then reconcile it with the Gate 2 snapshot."""
import csv
from collections import Counter
from datetime import datetime, timezone
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import quote

R = Path(__file__).resolve().parents[1]
GATE = "88aaaa76945e48f16af571809b5d8b1af1bfe127"
ALIASES = {"wwi-oltp": "WideWorldImporters", "wwi-dw": "WideWorldImportersDW",
           "wwi-staging": "WideWorldImportersStaging", "wwi-agent": "msdb"}
TYPES = {"U":"table", "V":"view", "P":"procedure", "PC":"procedure",
         "FN":"function", "IF":"function", "TF":"function", "FS":"function",
         "FT":"function", "SO":"sequence", "ET":"external_table",
         "SQ":"other", "TR":"other", "TA":"other", "SN":"other"}
HEADERS = {
    "deployed-objects": "schema_name object_name object_type type_desc module_sha256",
    "schemas": "schema_name",
    "columns": "schema_name object_name column_id column_name type_name max_length precision scale is_nullable is_identity",
    "indexes-and-keys": "schema_name object_name index_name index_type is_primary_key is_unique_constraint is_unique key_ordinal partition_ordinal is_included_column column_name partition_scheme",
    "table-estimates": "schema_name object_name estimated_rows partitions",
    "role-grants": "database_role class_desc schema_name object_name column_id permission_name state_desc",
    "agent-jobs": "job_name enabled schedule_name schedule_enabled freq_type freq_interval freq_subday_type freq_subday_interval freq_relative_interval freq_recurrence_factor active_start_date active_end_date active_start_time active_end_time",
    "agent-steps": "job_name step_id step_name subsystem database_name on_success_action on_success_step_id on_fail_action on_fail_step_id retry_attempts retry_interval",
    "agent-history": "job_name local_day runs failures cancelled_runs total_duration_seconds",
    "normalized-usage": "system_id utc_day template_sha256 normalized_template client_label principal_pseudonym execution_count total_duration_us first_execution_utc last_execution_utc",
}
SAFE = re.compile(r"[\w .,#$/@%()\[\]:+-]{0,180}")
DENY = re.compile(r"(?i)(?:https?://|(?:password|pwd|secret|token|server)\s*=|-----BEGIN|[\w.+-]+@[\w.-]+\.[a-z]{2,})")
NULL = {"", "NULL", "None"}
PACK = "exports/prod-pack"
sha = lambda b: hashlib.sha256(b).hexdigest()
now = datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def baseline(name):
    root = subprocess.check_output(["git","rev-parse","--show-toplevel"], cwd=R, text=True).strip()
    path = (R / "inventory" / name).relative_to(root)
    return json.loads(subprocess.check_output(["git","show",f"{GATE}:{path}"], cwd=R))


def write(path, value):
    (R/path).write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")


def ident(system, kind, *names):
    fqn = ".".join(quote(x.casefold(), safe="_-~").replace(".", "%2e") for x in names)
    return f"{system}:{kind}:{fqn}"


def open_pack(attachments):
    files = {}
    for p in attachments.glob("*/*"):
        if p.name == "manifest.json" or p.suffix.lower() == ".csv":
            assert p.is_file() and not p.is_symlink() and p.name not in files, p.name
            files[p.name] = p
    raw_manifest = files["manifest.json"].read_bytes()
    m = json.loads(raw_manifest)
    assert m["environment"] == "production" and m["redaction_reviewed"] is True
    assert m["input_pin"] == GATE and m["hash_algorithm"] == "sha256"
    assert "Synthetic production fixture only" in m["coverage_status"]
    assert not DENY.search(raw_manifest.decode())
    entries = m["files"]
    assert len(entries)==len({x["path"] for x in entries})
    assert set(files) == {"manifest.json"} | {x["path"] for x in entries}
    assert not set(files) & {x["path"] for x in m["missing_exports"]}
    data = {}
    for e in entries:
        name, kind = e["path"], e["artifact_kind"]
        assert set(m["required_file_fields"]) <= e.keys()
        [system] = e["system_ids"]
        assert ALIASES[system] == e["actual_database_or_service_alias"]
        dates = [datetime.fromisoformat(e[k].replace("Z","+00:00")) for k in ("utc_start","utc_end")]
        assert dates[0].utcoffset() == dates[1].utcoffset() == timezone.utc.utcoffset(None) and dates[0] <= dates[1]
        assert type(e["complete"]) is bool
        raw = files[name].read_bytes()
        assert e["sha256"] == sha(raw), name
        text = raw.decode("utf-8-sig")
        assert not DENY.search(text), name
        reader = csv.DictReader(io.StringIO(text, newline=""), strict=True)
        header = HEADERS[kind].split()
        assert reader.fieldnames == header, name
        rows = []
        for row in reader:
            assert set(row) == set(header) and all(v is not None for v in row.values()), name
            assert all(SAFE.fullmatch(v) for k,v in row.items() if k!="normalized_template"), name
            if kind == "normalized-usage":
                template = row["normalized_template"]
                assert e["evidence_class"]=="synthetic_fixture" and "-synthetic.csv" in name
                assert row["system_id"]==system and row["client_label"]=="E1 benchmark replay"
                assert sha(template.encode())==row["template_sha256"].lower()
                assert re.fullmatch(r"(?:SELECT|EXEC) [\w .,*()[\]@=?]+", template) and not re.search(r"\b\d+\b", template)
            else:
                assert e["evidence_class"]=="observed_fixture_metadata", name
            if kind=="deployed-objects":
                assert row["module_sha256"] in NULL or re.fullmatch(r"[a-fA-F0-9]{64}", row["module_sha256"])
            rows.append((reader.line_num, row))
        assert len(rows)==e["rows"], name
        data[(system,kind)] = (e, rows, raw)
    return m, raw_manifest, data


def cite(path, line, digest):
    return {"kind":"file","ref":f"{path}#L{line}","checksum":digest,"extractor":"agent-authored:e1-pack@1"}


def main():
    m, raw_manifest, data = open_pack(Path(sys.argv[1]))
    a, l, o, q = (baseline(x+".json") for x in ("assets","lineage","orchestration-map","open-questions"))
    assets = {x["id"]:x for x in a["assets"]}
    provenance = a["value_provenance"]
    coverage = a["coverage"]
    comparison = []
    manifest = f"{PACK}/manifest.json"
    manifest_ref = cite(manifest, 1, sha(raw_manifest))
    definitions = {}
    catalogs = {}
    fixture_confirmed = set()
    new_edges = []
    job_rows = {j["asset"]:j for j in o["jobs"]}

    def rows(system, kind):
        e, rr, _ = data[system, kind]
        for line, row in rr:
            yield row, cite(f"{PACK}/{e['path']}", line, e["sha256"])

    def deployed(system, kind, names, proof, detail, drift="unknown", parent=None):
        identifier = ident(system,kind,*names)
        existing = identifier in assets
        if not existing:
            assets[identifier] = dict(id=identifier,system=system,kind=kind,name=".".join(names),
                                      sources=[],presence=dict(nonprod=False), owner=None, confidence="high",
                                      assessed_depth="inventory",metrics=dict(parse_status="not_applicable"),
                                      usage=dict(window_days=90,coverage_days=None,executions=None,distinct_users=None,
                                                 usage_rank=None,usage_tier="unknown",source="none"))
            provenance[identifier] = {"":"FACT"}
        row = assets[identifier]
        row["sources"].append(proof)
        row["presence"].update(prod=True,drift=drift)
        row["rationale"] = detail
        if parent:
            row["parent"] = parent
        fixture_confirmed.add(identifier)
        group = "assessed" if existing else "unresolved"
        coverage[group].append(identifier)
        return identifier

    def edge(src, dst, direction, proof, unresolved=None):
        item = dict(**{"from":src,"to":dst},type=direction,method="declared",evidence=[proof],confidence="high")
        if unresolved:
            item.update(unresolved_target=unresolved,confidence="medium")
        l["edges"].append(item)
        new_edges.append(item)

    for system in list(ALIASES)[:3]:
        local_path = f"exports/sqlserver/{system}.jsonl"
        raw = (R/local_path).read_bytes()
        local = {}
        for n, line in enumerate(raw.splitlines(),1):
            x = json.loads(line)
            if x["record_type"]=="object":
                key = ident(system,TYPES[x["type"].strip()],x["schema_name"],x["name"])
                assert key not in local, key
                local[key] = (x,cite(local_path,n,sha(raw)))
        seen = set()
        for obj,proof in rows(system,"deployed-objects"):
            names = (obj["schema_name"],obj["object_name"])
            kind = TYPES[obj["object_type"]]
            identifier = ident(system,kind,*names)
            assert identifier not in seen, identifier
            seen.add(identifier)
            prior, prior_proof = local.get(identifier, ({},None))
            pd = obj["module_sha256"].lower()
            nd = prior.get("module_sha256","").lower()
            comparable = bool(re.fullmatch(r"[0-9a-f]{64}",pd) and re.fullmatch(r"[0-9a-f]{64}",nd))
            drift = ("none" if pd==nd else "definition_differs") if comparable else "unknown"
            note = ("Comparable stored SQL module digests " + ("match." if pd==nd else "differ.")) if comparable else "No comparable definition digests; presence only."
            deployed(system,kind,names,proof,"Seen in the DBA-designated production fixture catalog. "+note,drift)
            comparison.append(dict(asset=identifier,system=system,production=proof,nonprod=prior_proof,drift=drift,
                                   definition_comparable=comparable,production_type=obj["object_type"]))
        catalogs[system] = {"accepted_catalog_objects":len(seen),"local_catalog_matches":len(seen & local.keys())}
        for obj,proof in rows(system,"schemas"):
            deployed(system,"schema",(obj["schema_name"],),proof,"Schema seen in the DBA-designated production fixture export; built-in/role schema exclusions apply.")
        for obj,proof in rows(system,"table-estimates"):
            name = ident(system,"table",obj["schema_name"],obj["object_name"])
            if name in seen:
                definitions[name] = dict(row_estimate=int(obj["estimated_rows"]),partitions=int(obj["partitions"]),evidence=proof)
        for identifier, asset in assets.items():
            if asset["system"] != system or identifier in seen or identifier not in local:
                continue
            typ = local[identifier][0]["type"].strip()
            assert typ in TYPES
            asset["presence"].update(prod=False,drift="nonprod_only")
            asset["sources"].append(manifest_ref)
            asset["rationale"] = "Reader-visible locally and absent from the complete comparable DBA fixture listing of declared SQL types."
            comparison.append(dict(asset=identifier,system=system,production=manifest_ref,nonprod=local[identifier][1],
                                   drift="nonprod_only",definition_comparable=False,production_type=None))

    system = "wwi-agent"
    deployed_jobs = set()
    for job,proof in rows(system,"agent-jobs"):
        name = job["job_name"]
        jid = deployed(system,"etl_job",(name,),proof,"Job observed in DBA fixture. Header-only history does not establish zero use.")
        deployed_jobs.add(jid)
        schedule = job["schedule_name"]
        if schedule not in NULL:
            sid = deployed(system,"schedule",(schedule,),proof,"DBA-confirmed schedule metadata, independent of history.")
            edge(sid,jid,"schedules",proof)
        job_rows[jid] = dict(asset=jid,scheduler="SQL Server Agent",schedule=(
            f"{schedule}; freq_type={job['freq_type']}; "
            f"schedule_enabled={job['schedule_enabled']}; UTC") if schedule not in NULL else None,
            trigger="time" if schedule not in NULL and job["schedule_enabled"]=="1" else "unknown",
            sla=None,runs=[],calendar_sensitive=job["freq_type"] in {"16","32"},
            proposed_target="undecided",notes="DBA fixture only. Schedule and job definitions do not prove runs; window history incomplete and header-only. Commands withheld.")
    for step,proof in rows(system,"agent-steps"):
        name = step["job_name"]
        jid = ident(system,"etl_job",name)
        assert jid in deployed_jobs
        tid = deployed(system,"task",(name,step["step_name"]),proof,"DBA fixture step; command intentionally withheld.",parent=jid)
        edge(jid,tid,"contains",proof)
        label = "DBA did not export the Agent step command or dependency."
        edge(tid,f"{system}:other:unresolved.{sha(tid.encode())[:20]}","depends_on",proof,label)
    for jid, job in job_rows.items():
        if jid in deployed_jobs:
            continue
        assets[jid]["presence"]["prod"] = False
        assets[jid]["sources"].append(manifest_ref)
        assets[jid]["rationale"] = "Pinned job definition not deployed in the DBA fixture per the owner-confirmed complete job listing."
        job["notes"] = "Pinned definition only; not deployed in the DBA fixture. Effective runtime settings and use are unverified."

    for item in new_edges:
        src, dst = item["from"],item["to"]
        if "unresolved_target" in item:
            assets[src]["metrics"]["unresolved_refs"] = assets[src]["metrics"].get("unresolved_refs",0) + 1
        else:
            for name, field in ((src,"fan_out"),(dst,"fan_in")):
                assets[name]["metrics"][field] = assets[name]["metrics"].get(field,0) + 1
    for question in q["questions"]:
        if question["id"] == "Q-004":
            question.update(status="answered",answer="Owner confirmed WideWorldImportersStaging in the DBA fixture. Preserve WideWorldImporters_Staging as the estate contract alias.",
                            answered_at="2026-12-07T05:33:00Z",answered_by="DBA",
                            assumption="Use wwi-staging for the confirmed DBA fixture alias; no assertion beyond this snapshot.")
    a["assets"] = sorted(assets.values(), key=lambda x:x["id"])
    for group, contents in coverage.items():
        if group!="prod_objects":
            contents.sort()
    o["jobs"] = sorted(job_rows.values(),key=lambda x:x["asset"])
    distinct = {x for g,b in coverage.items() if g!="prod_objects" for x in b}
    assert distinct == fixture_confirmed and sum(len(b) for g,b in coverage.items() if g!="prod_objects")==len(distinct)
    assert sum(x["accepted_catalog_objects"] for x in catalogs.values())==sum(
        data[s,"deployed-objects"][0]["rows"] for s in catalogs)
    for doc in (a,l,o,q):
        doc["generated_at"] = now
    target = R/PACK
    target.mkdir(exist_ok=True)
    (target/"manifest.json").write_bytes(raw_manifest)
    for e,rr,raw in data.values():
        (target/e["path"]).write_bytes(raw)
    for filename,doc in zip(("assets","lineage","orchestration-map","open-questions"),(a,l,o,q)):
        write("inventory/"+filename+".json",doc)
    report = dict(manifest_sha256=sha(raw_manifest),attachments=1+len(data),gaps=len(m["missing_exports"]),
                  aliases=ALIASES, catalog=catalogs, fixture_confirmed=len(distinct), declared_agent_jobs_not_deployed=len(job_rows)-len(deployed_jobs),
                  agent_history_rows=len(data["wwi-agent","agent-history"][1]),comparisons=comparison,table_estimates=definitions,
                  drift_counts=Counter(row["drift"] for row in comparison),observed_usage=False,
                  capture_note=m["production_connection_note"],
                  manifest_identity_claim=m["catalog_snapshot_review"],
                  manifest_identity_discrepancy="Catalog headers and row counts validate, but 827 local identity matches out of 829 rows, not 829 matches. The two fixture-only OLTP identities and one local-only identity are documented in comparisons.",
                  receipt_event="event-01a24efe54147cf6a69423889505dbd1")
    write("inventory/_state/prod-pack-reconciliation.json",report)
    print(f"Accepted {1+len(data)} original attachments with {report['gaps']} documented gaps; "
          f"{len(distinct)} fixture-confirmed assets; catalog matches {catalogs}; "
          f"definition comparisons {dict(report['drift_counts'])}; observed usage unavailable.")


if __name__ == "__main__":
    main()
