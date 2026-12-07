"""E1 breadth handoff from sanitized discovery and pinned T-SQL definitions."""
import hashlib
import json
import logging
import re
import subprocess
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from functools import lru_cache
from pathlib import Path
from urllib.parse import quote

import sqlglot
from sqlglot import exp

logging.getLogger("sqlglot").setLevel(logging.CRITICAL)
ROOT = Path(sys.argv[1]).resolve()
EX = ROOT / "exports/discovery"
STAGING = ROOT / "inventory/_staging/breadth"
REV = "137c0c044ae9f19e3e29f16dabe02a7a863d2fce"
SQL_DBS = {"wideworldimporters": "sql-wwi-oltp", "wideworldimportersdw": "sql-wwi-dw",
           "wideworldimportersstaging": "sql-wwi-staging"}
SQL_KINDS = {"U": "table", "V": "view", "P": "procedure", "PC": "procedure", "SO": "sequence", "ET": "external_table",
             **dict.fromkeys(("FN", "IF", "TF", "FS", "FT"), "function")}
dataset_kinds = {"table", "view", "external_table"}
family_map = {**dict.fromkeys(dataset_kinds, "dataset"), **dict.fromkeys(("procedure","function"),"routine"),
              **dict.fromkeys(("package","etl_step"),"etl"), **dict.fromkeys(("etl_job","schedule"),"orchestration"),
              **dict.fromkeys(("report","semantic_model"),"consumer"), **dict.fromkeys(("role","policy"),"governance")}
envelope = dict(schema_version="0.1", run_id="e1-wwi-pass1",
                generated_at=datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00","Z"),
                generator="estate-assess@0.1.0", provisional=True)

assets, definitions, evidence_by_file, lookup = {}, defaultdict(list), {}, defaultdict(set)
edges, jobs, statuses = {}, [], defaultdict(Counter)
fragment_rows, unknown_rows = [], []
omission_path = "inventory/_staging/breadth/sql-fragments.jsonl"


def canonical(system, kind, name):
    return f"{system}:{kind}:" + quote(name.casefold(), safe="._-$").lower()


def evidence(path, n, source="agent-authored:breadth@1"):
    if path not in evidence_by_file:
        evidence_by_file[path] = hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
    return dict(kind="file", ref=f"{path}#L{n}", checksum=evidence_by_file[path], extractor=source)


def rows(file):
    relative = file.relative_to(ROOT).as_posix()
    with file.open(encoding="utf-8") as fp:
        for n, text in enumerate(fp,1):
            yield json.loads(text), evidence(relative,n)


def add(system, kind, name, source, live=False):
    key = canonical(system, kind, name)
    a = assets.setdefault(key, dict(id=key, system=system, kind=kind, name=name,
                                    family=family_map.get(kind,"other"), presence=dict(nonprod=False,prod=None,drift="unknown"),
                                    sources=[], owner=None, confidence="medium", assessed_depth="inventory",
                                    metrics=dict(parse_status="not_applicable"),
                                    usage=dict(window_days=90, coverage_days=None, executions=None, distinct_users=None,
                                               source="none",usage_tier="unknown")))
    if source not in a["sources"]:
        a["sources"].append(source)
    if live:
        a["presence"]["nonprod"] = True
        a["name"] = name
        a["confidence"] = "high"
    lookup[system,name.casefold()].add(key)
    return key


def resolve(system, name, kinds=None):
    result = sorted(k for k in lookup[system,name.casefold()] if not kinds or assets[k]["kind"] in kinds)
    if len(result)==1:
        return result[0]
    if not result and "." not in name:
        matches = {k for (s,n), values in lookup.items() if s==system and n.endswith("."+name.casefold())
                   for k in values if not kinds or assets[k]["kind"] in kinds}
        if len(matches)==1:
            return next(iter(matches))
    return None


def edge(start,end,kind,method,source,confidence="high"):
    k=(start,end,kind,method)
    if k not in edges:
        edges[k]=dict(**{"from":start,"to":end},type=kind,method=method,evidence=[],confidence=confidence,
                      cross_system=assets[start]["system"]!=assets[end]["system"])
    if source not in edges[k]["evidence"]:
        edges[k]["evidence"].append(source)


def unresolved(start,target,kind,source,reason,occurrence=""):
    token=hashlib.sha256(f'{start}\0{source["ref"]}\0{target}\0{reason}\0{occurrence}'.encode()).hexdigest()[:20]
    key=f'{assets[start]["system"]}:other:unresolved.{token}'
    k=(start,key,kind,"inferred")
    if k not in edges:
        edges[k]=dict(**{"from":start,"to":key},type=kind,method="inferred",evidence=[source],
                      confidence="low",unresolved_target=target)
        unknown_rows.append((key,start,target,reason,source["ref"]))


for file in sorted(EX.glob("*-git.jsonl")):
    system=file.stem.removesuffix("-git")
    for row, source in rows(file):
        key=add(system,row["kind"],row["name"],source)
        definitions[key].append((row,source))
for file in sorted(EX.glob("*-objects.jsonl")):
    system=file.stem.removesuffix("-objects")
    for row, source in rows(file):
        key=add(system,SQL_KINDS.get(row["type"].strip(),"other"),f'{row["schema_name"]}.{row["name"]}',source,live=True)
        if row.get("owning_role"):
            assets[key]["owner"]=row["owning_role"]
for file in sorted(EX.glob("*-role_grants.jsonl")):
    system=file.stem.removesuffix("-role_grants")
    seen=set()
    for row, source in rows(file):
        role=row["role_name"]
        if role not in seen:
            add(system,"role",role,source,live=True)
            seen.add(role)
for file in sorted(EX.glob("*-row_estimates.jsonl")):
    system=file.stem.removesuffix("-row_estimates")
    for row, source in rows(file):
        key=resolve(system,f'{row["schema_name"]}.{row["name"]}',{"table"})
        if key:
            assets[key]["metrics"]["row_count"]=row["estimated_rows"]
            assets[key]["sources"].append(source)
for file in sorted(EX.glob("*-foreign_keys.jsonl")):
    system=file.stem.removesuffix("-foreign_keys")
    for row,source in rows(file):
        a=resolve(system,f'{row["schema_name"]}.{row["name"]}',{"table"})
        b=resolve(system,f'{row["referenced_schema"]}.{row["referenced_name"]}',{"table"})
        if a and b:
            edge(a,b,"depends_on","declared",source)
        elif a:
            unresolved(a,f'{row["referenced_schema"]}.{row["referenced_name"]}',"depends_on",source,"FK endpoint outside registry")
for file in sorted(EX.glob("*-targeted_dependencies.jsonl")):
    system=file.stem.removesuffix("-targeted_dependencies")
    for row,source in rows(file):
        a=resolve(system,row["anchor"],{"procedure","view"})
        name=".".join(s for s in (row["referenced_schema_name"],row["referenced_entity_name"]) if s)
        database=row.get("referenced_database_name")
        target_system=SQL_DBS.get(database.casefold()) if database else system
        b=resolve(target_system,name) if target_system else None
        if a and b and not row["is_caller_dependent"]:
            edge(a,b,"depends_on","declared",source)
        elif a:
            unresolved(a,(f"{database}." if database else "")+name,"depends_on",source,"catalog target ambiguous, caller-dependent or outside approved scope")

TOKEN=re.compile(r"(?is)--[^\n]*|/\*|\*/|N?'(?:''|[^'])*'|\[(?:\]\]|[^\]])*\]|\"(?:\"\"|[^\"])*\"|[();]")
GO=re.compile(r"(?im)^[ \t]*GO(?:[ \t]+\d+)?[ \t]*(?:--[^\n]*)?$")
EMBED=re.compile(r"(?im)^[ \t]*(?=SELECT\b|INSERT\b|UPDATE\b|DELETE\b|MERGE\b|EXEC(?:UTE)?\b|WITH\b)")
SAFE=re.compile(r"[\w #@$().\[\]-]{1,160}\Z")


@lru_cache(maxsize=20)
def original(path):
    return subprocess.check_output(["git","show",f"{REV}:{path}"]).decode("utf-8-sig",errors="replace").splitlines(keepends=True)


def fragments(text, procedural):
    mask=list(text)
    boundary={0,len(text)}
    depth=0
    comments=0
    at=0
    for m in TOKEN.finditer(text):
        token=m[0]
        if comments:
            for idx in range(at,m.end()):
                if mask[idx]!="\n":
                    mask[idx]=" "
            if token=="/*":
                comments+=1
            elif token=="*/":
                comments-=1
        elif token=="/*":
            comments=1
            mask[m.start():m.end()]="  "
        elif token.startswith(("--","'","N'","n'","[",'"')):
            for idx in range(m.start(),m.end()):
                if mask[idx]!="\n":
                    mask[idx]=" "
        elif token=="(":
            depth+=1
        elif token==")":
            depth=max(0,depth-1)
        elif token==";" and not depth:
            boundary.add(m.end())
        at=m.end()
    if comments:
        for idx in range(at,len(mask)):
            if mask[idx]!="\n":
                mask[idx]=" "
    hidden="".join(mask)
    for match in GO.finditer(hidden):
        boundary.update((match.start(),match.end()))
    if procedural:
        # Top-level-looking DML starts in control blocks. Avoid starts inside parentheses,
        # and don't split continuations immediately after a CTE, UNION or INSERT.
        starts={m.start() for m in EMBED.finditer(hidden)}
        depth=0
        previous=""
        for n,l in enumerate(hidden.splitlines(keepends=True)):
            if n==0:
                pos=0
            if pos in starts and depth==0 and previous and not re.search(r"(?i)\b(?:UNION(?:\s+ALL)?|AS|INSERT|WITH)\s*$",previous):
                boundary.add(pos)
            depth=max(0, depth+l.count("(")-l.count(")"))
            if l.strip():
                previous=l.rstrip()
            pos+=len(l)
    ordered=sorted(boundary)
    for a,b in zip(ordered,ordered[1:]):
        content=text[a:b]
        if hidden[a:b].strip(" \r\n\t;") and not GO.fullmatch(hidden[a:b].strip()):
            lead=len(content)-len(content.lstrip())
            start=a+lead
            if start<b:
                yield start,b,content.strip(),hidden[a:b]


def fragment_evidence(n):
    return dict(kind="file",ref=f"{omission_path}#L{n}",extractor="agent-authored:tsql-sqlglot@28.10.1")


def safe_identifier(name):
    return isinstance(name,str) and SAFE.fullmatch(name) is not None


def ast_refs(node):
    ctes={x.alias_or_name.casefold() for x in node.find_all(exp.CTE)}
    for t in node.find_all(exp.Table):
        if not isinstance(t.this, exp.Identifier) or not t.name or t.name.startswith(("#","@")):
            continue
        name=t.name
        parts=[p.name for p in t.parts if isinstance(p,exp.Identifier)]
        if not parts or len(parts)==1 and name.casefold() in ctes or not all(map(safe_identifier,parts)):
            continue
        parent=t.parent
        if isinstance(parent,exp.Schema):
            parent=parent.parent
        target=getattr(parent,"this",None)
        owns_target=target is t or isinstance(target,exp.Schema) and target.this is t
        if isinstance(parent,exp.Create) and owns_target:
            continue
        kind="writes" if isinstance(parent,(exp.Insert,exp.Update,exp.Delete,exp.Merge)) and owns_target else "reads"
        yield tuple(parts),kind


for key, items in sorted(definitions.items()):
    a=assets[key]
    if not a["system"].startswith("sql-"):
        continue
    for definition, normalized in items:
        if definition.get("dialect_kind") is None:
            continue
        filepath=definition["path"]
        first,last=definition["source_line"],definition["source_end_line"]
        text="".join(original(filepath)[first-1:last])
        for start,stop,query,masked in fragments(text,a["kind"] in {"procedure","function"}):
            row_start=first+text.count("\n",0,start)
            row_end=first+text.count("\n",0,max(start,stop-1))
            result="parsed"
            try:
                node=sqlglot.parse_one(query,read="tsql")
                if node is None or isinstance(node,(exp.Command,exp.Alias,exp.Column,exp.Identifier,exp.Literal)) or node.find(exp.Command):
                    result="opaque"
            except (sqlglot.errors.SqlglotError,RecursionError,ValueError,IndexError):
                result="failed"
            statuses[key][result]+=1
            fragment_rows.append(dict(asset=key,path=filepath,start_line=row_start,end_line=row_end,status=result))
            ref=fragment_evidence(len(fragment_rows))
            if result!="parsed":
                unresolved(key,f"T-SQL {result} span {row_start}-{row_end}","depends_on",ref,
                           "T-SQL fragment did not produce a usable AST; source check required")
                continue
            if re.search(r"\b(?:sp_executesql|OPENQUERY|OPENROWSET)\b|\bEXEC(?:UTE)?\s*\(",masked,re.I):
                unresolved(key,"dynamic or external statement target","depends_on",ref,"Static result is insufficient for runtime target")
            for parts,kind in ast_refs(node):
                name=".".join(parts[-2:])
                s=a["system"] if len(parts)<3 else SQL_DBS.get(parts[-3].casefold()) if len(parts)==3 else None
                # A single-part T-SQL name can depend on the effective default schema; do not guess.
                target=resolve(s,name,dataset_kinds) if s and len(parts)>=2 else None
                if target and target!=key:
                    edge(key,target,kind,"parsed",ref,"medium")
                elif not target:
                    unresolved(key,".".join(parts),kind,ref,"T-SQL reference not resolved against a proven namespace")

for key, items in sorted(definitions.items()):
    a=assets[key]
    system,kind=a["system"],a["kind"]
    if system.startswith("sql-"):
        continue
    for r,ref in items:
        if kind=="package":
            if r.get("parse_error"):
                statuses[key]["failed"]+=1
                unresolved(key,"DTSX definition unavailable","depends_on",ref,"Missing or unreadable package")
            else:
                statuses[key]["parsed"]+=1
            if r.get("embedded_sql_mentions") or r.get("expressions") or r.get("custom_component_risk"):
                statuses[key]["partial"]+=1
                unresolved(key,"embedded SQL, expressions or custom component targets","depends_on",ref,
                           "Full package SQL/runtime resolution deferred; no values extracted")
            if r.get("oracle_boundary"):
                unresolved(key,"Oracle source (out of scope)","reads",ref,"Package definition is in scope; external estate excluded")
            for call in r.get("declared_calls",[]):
                callee=resolve(system,Path(call).stem,{"package"})
                if callee:
                    edge(key,callee,"calls","declared",ref)
                else:
                    unresolved(key,call,"calls",ref,"Package alias does not match a unique declared package")
        if kind=="etl_step":
            parent=resolve(system,r["parent_name"],{"package"})
            if parent:
                edge(parent,key,"contains","declared",ref)
                a["parent"]=parent
            else:
                unresolved(key,r["parent_name"],"depends_on",ref,"Source orchestration plan root absent from package registry")
            for name in r.get("planned_calls",[]):
                target=resolve(system,name,{"package"})
                if target:
                    edge(key,target,"calls","declared",ref)
                else:
                    unresolved(key,name,"calls",ref,"Package named in source plan did not resolve")
            for up,condition,expression in r.get("upstream_conditions",[]):
                prior=resolve(system,f'{r["parent_name"]}.{up}',{"etl_step"})
                if prior:
                    edge(key,prior,"depends_on","declared",ref)
                else:
                    unresolved(key,up,"depends_on",ref,"Predecessor not registered from source plan")
            if r.get("has_sql"):
                unresolved(key,"embedded orchestration SQL target","depends_on",ref,"SQL free text excluded from source plan derivative")
            statuses[key]["parsed"]+=1
        if kind=="etl_job":
            target_list=[]
            for package in r.get("packages",[]):
                matches = [t for s in ("ssis-wwi-stock","ssis-wwi-custom") if (t:=resolve(s,Path(package).stem,{"package"}))]
                if len(matches)==1:
                    edge(key,matches[0],"schedules","declared",ref)
                    target_list.extend(matches)
                else:
                    unresolved(key,package,"schedules",ref,"Static job package token did not match a unique DTSX")
            unresolved(key,"SQL Agent command, retries and conditional targets","depends_on",ref,
                       "Source job present; command bodies and runtime target resolution excluded")
            schedule=r.get("schedule")
            fields=r.get("schedule_fields",{})
            reported=(schedule+"; "+", ".join(f"{k}={v}" for k,v in sorted(fields.items()))) if schedule else None
            jobs.append(dict(asset=key,scheduler="SQL Server Agent",schedule=reported,trigger="time" if schedule and fields.get("freq_type") in (1,4,8,16,32) else "unknown",
                             runs=sorted(set(target_list)),proposed_target="undecided",calendar_sensitive=r["calendar_sensitive"],
                             sla=None,notes="Static job only; scheduler history, timezone and runtime outcome unknown."))
            statuses[key]["partial"]+=1
        if kind=="schedule":
            job=resolve(system,r["attaches_to"],{"etl_job"})
            if job:
                edge(key,job,"schedules","declared",ref)
        if system=="ssas-wwi" and r.get("project"):
            project=resolve(system,Path(r["project"]).stem,{"other"})
            if project:
                edge(project,key,"contains","declared",ref)
            if kind=="semantic_model":
                unresolved(key,"SSAS DSV-to-deployed SQL bindings","reads",ref,"Canonical cube present; runtime provider and object aliases not resolved")
            statuses[key]["parsed"]+=1
        if kind=="report":
            unresolved(key,f'{r["declared_sql_system"]}: source tables and model identities not proven',"reads",ref,
                       "Power BI layout and README only; semantic model metadata deferred at Gate 1")
            statuses[key]["partial"]+=1

STAGING.mkdir(parents=True,exist_ok=True)
fragments_path=ROOT/omission_path
fragments_path.write_text("".join(json.dumps(r,sort_keys=True)+"\n" for r in fragment_rows),encoding="utf-8")
segment_hash=hashlib.sha256(fragments_path.read_bytes()).hexdigest()
for e in edges.values():
    for s in e["evidence"]:
        if s["ref"].startswith(omission_path+"#"):
            s["checksum"]=segment_hash

incoming,outgoing,unresolved_count=defaultdict(set),defaultdict(set),Counter()
for r in edges.values():
    if r.get("unresolved_target"):
        unresolved_count[r["from"]]+=1
    elif r["method"]!="inferred" and r["type"]!="contains":
        incoming[r["to"]].add(r["from"])
        outgoing[r["from"]].add(r["to"])

ISSUES={
    "cursor":("performance","medium"), "loop":("performance","low"), "exception":("behavior_risk","low"),
    "dynamic":("behavior_risk","high"), "temporary":("behavior_risk","low"), "merge":("behavior_risk","medium"),
    "pivot":("parity","medium"), "xml_json":("parity","medium"), "external":("blocker","high"),
    "temporal":("behavior_risk","medium"), "partitioned":("behavior_risk","low"),
    "custom":("blocker","high"), "expressions":("behavior_risk","medium"), "parse_gap":("unknown","info")
}
SEV={"info":0,"low":5,"medium":15,"high":25,"critical":35}

for key,a in assets.items():
    ps=statuses[key]
    missing=ps["failed"]+ps["opaque"]+ps["partial"]
    m=a["metrics"]
    if missing:
        m["parse_status"]="partial" if ps["parsed"] or ps["partial"] else "failed"
    elif ps["parsed"]:
        m["parse_status"]="parsed"
    m["fan_in"]=len(incoming[key])
    m["fan_out"]=len(outgoing[key])
    m["unresolved_refs"]=unresolved_count[key]
    if ps["parsed"]:
        a["assessed_depth"]="parsed"
    items=definitions[key]
    features=Counter()
    statement_total=None
    coupling=0
    for r,_ in items:
        features.update({k:v for k,v in r.get("features",{}).items() if k in ISSUES})
        if r.get("custom_component_risk"):
            features["custom"]+=1
        if r.get("oracle_boundary"):
            features["external"]+=1
        if r.get("expressions"):
            features["expressions"]+=r["expressions"]
        val=len(r["statement_start_lines"]) if "statement_start_lines" in r else r.get("step_count",r.get("task_count"))
        if val is not None:
            statement_total=(statement_total or 0)+val
        if r.get("schedule"):
            coupling +=1
    if a["kind"]=="package":
        coupled_steps=[(step, items) for step,items in definitions.items() if step.startswith(key.replace(":package:",":etl_step:")+".")]
        if coupled_steps:
            statement_total=max(statement_total or 0,len(coupled_steps))
            coupling=len({(c,bool(e)) for _,parts in coupled_steps for row,_ in parts for _,c,e in row.get("upstream_conditions",[])})
            if any("Oracle" in row.get("step_name","") for _,parts in coupled_steps for row,_ in parts):
                features["external"]+=1
    if missing:
        features["parse_gap"]+=missing
    if statement_total is not None:
        m["statements"]=statement_total
    size=0 if statement_total is None or statement_total<=10 else 5 if statement_total<=30 else 10 if statement_total<=50 else 15
    control=5*(bool(features["cursor"] or features["loop"])+bool(features["exception"]))
    issues=[dict(code=("tsql." if a["system"].startswith("sql-") else "export.")+k,category=ISSUES[k][0],
                 severity=ISSUES[k][1],count=v,evidence=a["sources"][:1]) for k,v in sorted(features.items())]
    severity=max([SEV[x["severity"]] for x in issues],default=0)
    behavior=min(10,5*sum(x["category"]=="behavior_risk" for x in issues))
    variety=min(10,3*len(issues))
    dynamic=10 if features["dynamic"] else 0
    external=10 if features["external"] or features["custom"] else 0
    reach=m["fan_in"]+m["fan_out"]
    fanout=0 if reach<5 else 3 if reach<=20 else 5
    coupling=min(5,coupling)
    parse=5 if m["parse_status"]=="partial" else 15 if m["parse_status"]=="failed" else 0
    drivers=[f"lexical statement or step count {statement_total if statement_total is not None else 'unmeasured'}: {size}",
             f"control constructs: {control}; nesting unmeasured",f"highest severity: {severity}",f"issue variety: {variety}",
             f"dynamic SQL: {dynamic}",f"behavior risks: {behavior}",f"external/custom: {external}",
             f"unique resolved fan in/out: {fanout}",f"documented orchestration constraints: {coupling}",f"parse adjustment: {parse}",
             "Breadth score is provisional; unsupported or deployment-only factors unmeasured."]
    score=min(100,sum((size,control,severity,variety,dynamic,behavior,external,fanout,coupling,parse)))
    a["complexity"]=dict(score=score,tier="LOW" if score<20 else "MEDIUM" if score<45 else "HIGH" if score<70 else "VERY_HIGH",
                         drivers=drivers,issues=issues)
    a["rationale"]=("Visible in local non-prod catalog; source and production equivalence not asserted."
                    if a["presence"]["nonprod"] else "Source definition only; live non-prod not observed in the allowed boundary, not claimed absent.")

provenance={key:{"":"FACT","/family":"INFERRED","/confidence":"INFERRED","/complexity":"INFERRED","/rationale":"INFERRED",
                 "/metrics/parse_status":"INFERRED","/assessed_depth":"INFERRED",
                 **({"/presence/nonprod":"INFERRED"} if not a["presence"]["nonprod"] else {})} for key,a in assets.items()}


def save(path,data):
    (ROOT/path).write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")


save("inventory/assets.json",dict(envelope,assets=sorted(assets.values(),key=lambda a:a["id"]),value_provenance=provenance,
                                  coverage=dict(prod_objects=None,assessed=[],shared_utility=[],unreachable=[],unresolved=[])))
save("inventory/lineage.json",dict(envelope,edges=[edges[k] for k in sorted(edges)]))
save("inventory/orchestration-map.json",dict(envelope,jobs=sorted(jobs,key=lambda j:j["asset"])))
(STAGING/"unresolved.jsonl").write_text("".join(json.dumps(dict(id=k,asset=a,target=t,reason=s,ref=r),sort_keys=True)+"\n"
                                               for k,a,t,s,r in sorted(unknown_rows)),encoding="utf-8")
summary=dict(assets=len(assets),by_system=dict(sorted(Counter(a["system"] for a in assets.values()).items())),
             tiers=dict(sorted(Counter(a["complexity"]["tier"] for a in assets.values()).items())),
             nonprod_visible=sum(a["presence"]["nonprod"] for a in assets.values()),
             edges=len(edges),unresolved=len(unknown_rows),jobs=len(jobs),
             fragments=dict(Counter(f["status"] for f in fragment_rows)),
             parse_status=dict(Counter(a["metrics"]["parse_status"] for a in assets.values())))
save("inventory/_staging/breadth/summary.json",summary)
print(json.dumps(summary,sort_keys=True))
