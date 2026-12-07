"""Produce a mechanical E1 breadth snapshot; never execute artifact code."""
from collections import Counter, defaultdict
from datetime import datetime, timezone
import hashlib
import json
import logging
from pathlib import Path
import re
from urllib.parse import quote

from lxml import etree
import sqlglot
from sqlglot import exp
logging.getLogger("sqlglot").setLevel(logging.ERROR)

R = Path(__file__).resolve().parents[1]
SRC = R.parents[1]
EX = R / "exports"
INV = R / "inventory"
PIN = "137c0c044ae9f19e3e29f16dabe02a7a863d2fce"
TIME = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
ENV = dict(schema_version="0.1", run_id="e1-wwi-pass2", generated_at=TIME, generator="estate-assess@0.2.0", provisional=True)
SQLSYS = {"wideworldimporters": "wwi-oltp", "wideworldimportersdw": "wwi-dw",
          "wideworldimportersstaging": "wwi-staging", "wideworldimporters_staging": "wwi-staging",
          "$(oltpdatabase)": "wwi-oltp", "$(dwdatabase)": "wwi-dw", "$(stagingdatabase)": "wwi-staging"}
TYPES = dict(U="table", V="view", P="procedure", PC="procedure", FN="function", IF="function",
             TF="function", FS="function", FT="function", SO="sequence", SQ="other", TR="other",
             TA="other", SN="other", ET="external_table", schema="schema")
KIND = {"proc": "procedure", "security policy": "policy", "role": "role", "trigger": "other",
        "synonym": "other", "type": "other", "queue": "other", "service": "other",
        "partition scheme": "other", "partition function": "other", "database role": "role",
        "external table": "external_table"}
IDS = r'\[[^\]\r\n]*(?:\]\][^\]\r\n]*)*\]|"(?:""|[^"\r\n])+"|\$\([A-Za-z_]\w*\)|[A-Za-z_#@][\w#$@]*'
FQN = rf'(?:{IDS})(?:[ \t]*\.[ \t]*(?:{IDS}))*'
TOKEN = re.compile(
    r"""["](?:["]["]|[^"\r\n])+["]|\[[^\]\r\n]*(?:\]\][^\]\r\n]*)*\]|/\*[\s\S]*?\*/|--[^\r\n]*|'(?:''|[^'])*'""")
DECL = re.compile(rf'\b(?P<op>CREATE(?:\s+OR\s+ALTER)?|ALTER)\s+(?P<kind>EXTERNAL TABLE|SECURITY POLICY|PARTITION FUNCTION|PARTITION SCHEME|TABLE|VIEW|PROCEDURE|PROC|FUNCTION|TRIGGER|SCHEMA|SEQUENCE|SYNONYM|TYPE|QUEUE|SERVICE|ROLE)\s+(?P<name>{FQN})', re.I)
REF = re.compile(rf'\b(DELETE\s+FROM|INSERT\s+(?:INTO\s+)?|MERGE\s+(?:INTO\s+)?|UPDATE\s+|FROM\s+|JOIN\s+|INTO\s+|REFERENCES\s+|EXEC(?:UTE)?\s+(?:@\w+\s*=\s*)?)\s*(?P<name>{FQN})', re.I)
DYNAMIC = re.compile(r'\b(?:sp_executesql|EXEC(?:UTE)?\s*\(|EXEC(?:UTE)?\s+@\w+)', re.I)
SQLSTART = re.compile(r"(?im)(?:^|[ \t]*(?<=\bBEGIN)|[ \t]*(?<=\bELSE))\s*(?=(?:select|insert|update|delete|merge|with|exec(?:ute)?)\b)")
NAME_RE = re.compile(r"^[\w #@./$()%:\[\]-]{1,180}$", re.UNICODE)
A = {}
L = defaultdict(set)
E = {}
J = []
F = []
facts = []
pending = []
COMPLEX = defaultdict(Counter)

def readj(rel):
    return [(i, json.loads(s)) for i, s in enumerate((R / rel).read_text().splitlines(), 1)]

def dump(rel, obj):
    (R / rel).write_text(json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True) + "\n")

def dump_lines(rel, seq):
    (R / rel).write_text("".join(json.dumps(v, ensure_ascii=False, sort_keys=True) + "\n" for v in seq))

def hashstr(s):
    return hashlib.sha256(s.encode()).hexdigest()

def digest(rel):
    return hashlib.sha256((R / rel).read_bytes()).hexdigest()

def ev(rel, line=1, checksum=None):
    v = dict(kind="file", ref=f"{rel}#L{line}", extractor="agent-authored:e1-breadth@1")
    if checksum:
        v["checksum"] = checksum
    return v

def qid(s, kind, names):
    return f"{s}:{kind}:" + ".".join(quote(x.casefold(), safe="_-~").replace(".", "%2e") for x in names)

def parts(name):
    return [m.group().strip("[]\"").replace("]]", "]").replace('""', '"') for m in re.finditer(IDS, name)]

def a(s, k, names, proof, source_type, live=False):
    id_ = qid(s, k, names)
    if id_ in A and A[id_]["name"] != ".".join(names):
        existing = A[id_]["name"]
        if existing.casefold() != ".".join(names).casefold():
            id_ += ".case-" + hashstr(".".join(names))[:8]
    d = A.setdefault(id_, dict(id=id_, system=s, kind=k, name=".".join(names),
        presence=dict(nonprod=False, prod=None, drift="unknown"), sources=[],
        owner=None, confidence="high", metrics=dict(parse_status="not_applicable"),
        usage=dict(window_days=90, executions=None, distinct_users=None, usage_rank=None,
                   source="none", coverage_days=None, usage_tier="unknown"), assessed_depth="inventory"))
    if proof not in d["sources"]:
        d["sources"].append(proof)
    if live:
        d["presence"]["nonprod"] = True
    for name in (tuple(n.casefold() for n in names),):
        L[(s, name)].add(id_)
    return id_

def new(s, k, names, path, line, type_, extra=None):
    facts.append(dict(path=path, line=line, system=s, kind=k, name=".".join(names), source_type=type_, **(extra or {})))
    return a(s, k, names, ev("exports/source/declarations.jsonl", len(facts)), type_)

def xm(path):
    return etree.parse(SRC / path, etree.XMLParser(no_network=True, resolve_entities=False)).getroot()

def tag(x):
    return etree.QName(x).localname

def at(x):
    return {tag(k): v for k, v in x.attrib.items()}

def attrs(path):
    return ((tag(x.tag), at(x), x) for x in xm(path).iter() if isinstance(x.tag, str))

def fscan(txt):
    def mask(m):
        token = m.group()
        if token.startswith(("[", '"')):
            return token
        masked = "".join(c if c in "\r\n" else " " for c in token)
        return "'" + masked[1:-1] + "'" if token.startswith("'") else masked
    return TOKEN.sub(mask, txt)

def line(txt, i):
    return txt.count("\n", 0, i) + 1

def location(path, l1, l2=None):
    return (path, l1, l2 or l1)

def add(src, to, typ, method, loc, what=None):
    key = (src, to, typ, method)
    if key not in E or (loc, what) not in E[key]:
        E.setdefault(key, []).append((loc, what))

def unknown(src, typ, loc, label, method="inferred", occurrence=0):
    seed = "\0".join(map(str, (src, *loc, label, occurrence)))
    token = hashstr(seed)[:18]
    to = f"{A[src]['system']}:other:unresolved.{token}"
    add(src, to, typ, method, loc, label if NAME_RE.fullmatch(label) else "unresolved structural reference")
    return to

def resolve(s, ns, allowed):
    if len(ns) == 3:
        s = SQLSYS.get(ns[0].casefold())
        ns = ns[1:]
    if not s or len(ns) != 2:
        return None
    out = [id_ for id_ in L.get((s, tuple(n.casefold() for n in ns)), ()) if A[id_]["kind"] in allowed]
    return out[0] if len(out) == 1 else None

def sqlsys(path):
    if path.startswith("wwi-ssdt/") or path.startswith("sqlserver/oltp/"):
        return ["wwi-oltp"]
    if path.startswith("sqlserver/control/"):
        return ["wwi-dw", "wwi-staging"]
    if path.startswith(("sqlserver/staging/", "sqlserver/reference/")):
        return ["wwi-staging"]
    if path.startswith("sqlserver/security/"):
        return []
    return ["wwi-dw"]

def schem(for_name, kind):
    return ["dbo", *for_name] if len(for_name) == 1 and kind not in ("schema", "role", "other") else for_name

def sql_inventory(path):
    raw = (SRC / path).read_text(encoding="utf-8-sig", errors="replace")
    clean = fscan(raw)
    decls = [m for m in DECL.finditer(clean) if not parts(m["name"])[-1].startswith(("#", "@"))]
    for idx, m in enumerate(decls):
        kind = m["kind"].lower()
        kind = KIND.get(kind, kind)
        ns = schem(parts(m["name"]), kind)
        end = decls[idx+1].start() if idx+1 < len(decls) else len(clean)
        l0 = line(clean, m.start())
        systems = sqlsys(path)
        if not systems:
            use = list(re.finditer(rf"\bUSE\s+({IDS})", clean[:m.start()], re.I))
            systems = [SQLSYS.get(parts(use[-1][1])[0].lower())] if use else ["wwi-agent"]
            systems = [s for s in systems if s]
        for s in systems:
            if m["op"].upper() == "ALTER":
                id_ = resolve(s, ns, {kind})
                if not id_:
                    continue
                facts.append(dict(path=path, line=l0, system=s, kind=kind, name=".".join(ns), source_type="ALTER overlay"))
                A[id_]["sources"].append(ev("exports/source/declarations.jsonl", len(facts)))
            else:
                id_ = new(s, kind, ns, path, l0, m["kind"].casefold())
            F.append((id_, path, clean[m.end():end], l0, line(clean, m.end())))

def safe_struct(v):
    v = (v or "").strip()
    return v if NAME_RE.fullmatch(v) else None

def source_dependency(src, s, text, loc, hinted=None):
    loc = (loc[0], loc[1] + text[:len(text) - len(text.lstrip())].count("\n"), loc[2])
    text = text.strip()
    if not text:
        return
    if hinted and re.fullmatch(FQN, text):
        text = "EXEC " + text
    clean = fscan(text)
    if DYNAMIC.search(clean):
        unknown(src, "depends_on", loc, "dynamic SQL or variable target")
        COMPLEX[src]["dynamic"] += 1
    try:
        parsed = sqlglot.parse(clean, read="tsql")
        ok = bool(parsed) and not any(isinstance(n, exp.Command) for n in parsed if n is not None)
    except (sqlglot.errors.SqlglotError, RecursionError, ValueError):
        ok = False
    if not ok:
        unknown(src, "depends_on", loc, "partial or unparsed SQL fragment")
        COMPLEX[src]["unparsed"] += 1
    kindmap = {"calls": {"procedure", "function"}, "reads": {"table", "view", "external_table", "other"},
               "writes": {"table", "view", "external_table", "other"},
               "depends_on": {"table", "view", "external_table"}}
    locals_ = {x.casefold() for x in re.findall(rf"(?i)(?:\bWITH\b|,)\s+({IDS})\s+AS\s*\(", clean)}
    ast_tables = set()
    if ok:
        for ast in parsed:
            if ast is None:
                continue
            for cte in ast.find_all(exp.CTE):
                locals_.add(cte.alias_or_name.casefold())
            for table in ast.find_all(exp.Table):
                ast_tables.add(tuple(x.casefold() for x in (table.catalog, table.db, table.name) if x))
    write_alias = re.match(rf"(?:UPDATE|DELETE)\s+(?:FROM\s+)?({IDS})\b", clean, re.I)
    binds = {}
    if write_alias and "." not in write_alias[1]:
        for bind in re.finditer(rf"\b(?:FROM|JOIN)\s+({FQN})\s+(?:AS\s+)?({IDS})", clean, re.I):
            if bind[2].casefold() == write_alias[1].casefold():
                binds[write_alias[1].casefold()] = parts(bind[1])
    for i, m in enumerate(REF.finditer(clean)):
        op = m[1].strip().upper()
        ns = parts(m["name"])
        if not ns or ns[0].startswith(("#", "@")) or (len(ns) == 1 and ns[0].casefold() in locals_):
            continue
        typ = "reads" if op in {"FROM", "JOIN"} else "calls" if op.startswith("EXEC") else "depends_on" if op == "REFERENCES" else "writes"
        if typ == "reads" and ns in binds.values() and op == "FROM":
            continue
        if typ == "writes" and len(ns) == 1:
            ns = binds.get(ns[0].casefold(), ns)
        if len(ns) == 1 and ns[0].lower() in {"set", "select", "values", "output", "sp_executesql", "inserted", "deleted", "openjson", "openquery", "openrowset"}:
            continue
        to = resolve(s, ns, kindmap[typ])
        extent = location(loc[0], loc[1]+line(clean, m.start())-1)
        if to and to != src:
            parsed_target = tuple(x.casefold() for x in ns) in ast_tables
            add(src, to, typ, "parsed" if parsed_target else "inferred", extent)
        elif not to:
            unknown(src, typ, extent, ".".join(ns), occurrence=i)

def sql_fragments():
    for id_, path, txt, l0, bodyline in F:
        stats = COMPLEX[id_]
        for key, pattern in {"loop": r"\bWHILE\b", "cursor": r"\bCURSOR\b", "try": r"\bBEGIN\s+(?:TRY|CATCH)\b",
             "merge": r"\bMERGE\b", "temp": r"(?<!\w)#\w+", "pivot": r"\b(?:UN)?PIVOT\b",
             "xmljson": r"\b(?:OPENJSON|FOR\s+XML|FOR\s+JSON|XMLNAMESPACES)\b",
             "recursive": r"\bMAXRECURSION\b", "external": r"\b(?:OPENQUERY|OPENROWSET|sp_execute_external_script)\b"}.items():
            stats[key] += len(re.findall(pattern, txt, re.I))
        events = [m.start() for m in SQLSTART.finditer(txt)]
        markers = re.compile(r"(?im)^[ \t]*GO(?:[ \t]+\d+)?[ \t]*(?=\r?$)|\[[^\]\r\n]+\]|'(?:''|[^'])*'|[();]")
        depth = 0
        semis, regions, batches = [], [], []
        cursor = iter(events)
        next_event = next(cursor, None)
        for m in markers.finditer(txt):
            while next_event is not None and next_event < m.start():
                if depth == 0:
                    regions.append(next_event)
                next_event = next(cursor, None)
            while next_event is not None and next_event < m.end():
                next_event = next(cursor, None)
            v = m.group().strip()
            if v == "(":
                depth += 1
            elif v == ")":
                depth = max(0, depth - 1)
            elif v == ";" and depth == 0:
                semis.append(m.end())
            elif v.upper().startswith("GO"):
                batches.extend((m.start(), m.end()))
                depth = 0
        while next_event is not None:
            if depth == 0:
                regions.append(next_event)
            next_event = next(cursor, None)
        bounds = sorted(set([0, len(txt), *regions, *semis, *batches]))
        statements = 0
        for b, e in zip(bounds, bounds[1:]):
            frag = txt[b:e]
            if not re.search(r"\b(?:FROM|JOIN|REFERENCES|INSERT|UPDATE|DELETE|MERGE|EXEC(?:UTE)?|SELECT)\b", frag, re.I):
                continue
            l1 = bodyline + line(txt, b) - 1
            statements += 1
            if frag.lstrip().startswith("(") and re.search(r"\bREFERENCES\b", frag, re.I):
                for m in re.finditer(rf"\bREFERENCES\s+({FQN})", frag, re.I):
                    name = parts(m[1])
                    to = resolve(A[id_]["system"], name, {"table"})
                    loc = location(path, l1 + line(frag, m.start()) - 1)
                    if to and to != id_:
                        add(id_, to, "depends_on", "parsed", loc)
                    elif not to:
                        unknown(id_, "depends_on", loc, ".".join(name))
            else:
                source_dependency(id_, A[id_]["system"], frag, location(path, l1, bodyline + line(txt, e)-1))
        stats["size"] += statements
        if A[id_]["metrics"]["parse_status"] != "partial":
            A[id_]["metrics"]["parse_status"] = "partial" if stats["unparsed"] else "parsed"
        if statements:
            A[id_]["metrics"]["statements"] = stats["size"]

def collect_packages(rows, memberships):
    projectmap = {v["member"]: v["manifest"] for v in memberships if v["exists_in_pin"] and v["member"].endswith(".dtsx")}
    project_aliases = defaultdict(dict)
    packageids = defaultdict(list)
    for _, r in rows:
        path = r["path"]
        if not path.endswith(".conmgr"):
            continue
        x = xm(path)
        text = etree.tostring(x, encoding="unicode")
        cat = re.search(r"(?i)Initial Catalog\s*=\s*([\w$()]+)", text)
        if cat and cat[1].casefold() in SQLSYS:
            sys = SQLSYS[cat[1].casefold()]
            at0 = at(x)
            for key in (at0.get("DTSID"), at0.get("ObjectName"), Path(path).stem):
                if key:
                    project_aliases[Path(path).parent][key.casefold()] = sys
    for path, proj in sorted(projectmap.items()):
        projname = Path(proj).stem
        root = xm(path)
        package = at(root).get("ObjectName", Path(path).stem)
        src = new("wwi-ssis", "package", [projname, package], path, root.sourceline, "DTSX package")
        packageids[Path(path).stem.casefold()].append(src)
        sqls = []
        calls = []
        aliases = project_aliases[Path(path).parent].copy()
        for tag_, at_, el in ((tag(x.tag), at(x), x) for x in root.iter() if isinstance(x.tag, str)):
            if tag_ == "ConnectionManager" and "ObjectName" in at_:
                mat = re.search(r"(?i)Initial Catalog\s*=\s*([\w$()]+)", etree.tostring(el, encoding="unicode"))
                if mat and mat[1].casefold() in SQLSYS:
                    for key in (at_.get("DTSID"), at_.get("ObjectName"), at_.get("refId")):
                        if key:
                            aliases[key.casefold()] = SQLSYS[mat[1].casefold()]
            if tag_ == "pipeline":
                parent = next((p for p in el.iterancestors() if tag(p.tag) == "Executable"), root)
                pat = at(parent)
                name = pat.get("ObjectName", "Pipeline")
                scope_name = pat.get("refId", "")
                names = [projname, package, *(scope_name.split("\\")[1:] or [name])]
                pid = new("wwi-ssis", "etl_step", names, path, el.sourceline, "DTSX declared pipeline", {"task_name": name})
                A[pid]["parent"] = src
                add(src, pid, "contains", "declared", location(path, el.sourceline))
                A[pid]["metrics"]["parse_status"] = "parsed"
            if tag_ == "SqlTaskData":
                sqls.append((at_.get("Connection", ""), at_.get("SqlStatementSource", ""), el.sourceline, at_.get("IsStoredProc") in {"True","true","1"}))
            if tag_ in {"PackageName", "PackageNameFromProjectReference", "PackageNameFromFile"} and el.text:
                calls.append((el.sourceline, Path(el.text).stem))
            if tag_ == "ExecutePackageTask":
                for k, v in at_.items():
                    if k in {"PackageName", "PackageNameFromProjectReference"} and v:
                        calls.append((el.sourceline, Path(v).stem))
            if tag_ == "property" and at_.get("name","").casefold() in {"sqlcommand","openrowset","sqlcommandvariable","openrowsetvariable"}:
                component = next((p for p in el.iterancestors() if tag(p.tag) == "component"), None)
                con = next((at(c) for c in component.iter() if tag(c.tag) == "connection"), {}) if component is not None else {}
                ref = con.get("connectionManagerRefId", con.get("connectionManagerID", ""))
                mode = at_["name"].casefold()
                if mode.endswith("variable"):
                    unknown(src, "depends_on", location(path, el.sourceline), "variable data flow target")
                    COMPLEX[src]["dynamic"] += 1
                elif el.text and mode == "openrowset":
                    comp = "" if component is None else str(at(component).get("componentClassID","")).casefold()
                    sqls.append((ref, ("INSERT INTO " if "destination" in comp else "SELECT * FROM ") + el.text, el.sourceline, False))
                elif el.text:
                    sqls.append((ref, el.text, el.sourceline, False))
        count = sum(1 for el in root.iter() if isinstance(el.tag,str) and tag(el.tag) == "Executable")-1
        COMPLEX[src]["size"] = count
        COMPLEX[src]["orchestration"] = min(5, sum(1 for el in root.iter() if isinstance(el.tag,str) and tag(el.tag) == "PrecedenceConstraint"))
        A[src]["metrics"]["statements"] = count
        for ref, text, ln, isproc in sqls:
            key = ref.casefold()
            s = aliases.get(key)
            if not s:
                key = re.sub(r"(?:\.connectionmanager)?\]$", "", key).rsplit("[",1)[-1]
                s = aliases.get(key)
            source_dependency(src, s, text, location(path, ln), isproc)
        for ln, callee in calls:
            if safe_struct(callee):
                pending.append((src, path, ln, callee))
            else:
                unknown(src, "calls", location(path, ln), "dynamic package target")
        A[src]["metrics"]["parse_status"] = "partial" if COMPLEX[src]["unparsed"] else "parsed"
    return packageids

def agent(path, packageids):
    raw = (SRC/path).read_text(encoding="utf-8-sig",errors="replace")
    p = re.search(r"(?im)^\s*DECLARE\s+@JobName\s+[^=\r\n]*=\s*N?'([^'\r\n]+)'", raw)
    if not p:
        p = re.search(r"@job_name\s*=\s*N?'([^'\r\n]+)'", raw, re.I)
    name = safe_struct(p[1]) if p else Path(path).stem.split("_job_",1)[-1]
    if not name:
        return
    job = new("wwi-agent","etl_job",[name],path,line(raw,p.start()) if p else 1,"SQL Agent job")
    steps = list(re.finditer(r"(?<!\w)@step_name\s*=\s*N?'((?:''|[^'])+)'",raw,re.I))
    runs = set()
    for i, m in enumerate(steps):
        nm = safe_struct(m[1]) or "step-" +str(i+1)
        ln = line(raw,m.start())
        step = new("wwi-agent","task",[name,nm],path,ln,"SQL Agent job step")
        A[step]["parent"]=job
        add(job,step,"contains","declared",location(path,ln))
        steptext = raw[m.end():steps[i+1].start() if i+1<len(steps) else len(raw)]
        matches={p.casefold() for p in re.findall(r"(?i)([\w-]+)\.dtsx",steptext)}
        for p in sorted(matches):
            opts=packageids.get(p,[])
            if len(opts)==1:
                add(job,opts[0],"schedules","declared",location(path,ln))
                runs.add(opts[0])
            else:
                unknown(job,"schedules",location(path,ln),p,"declared")
        mat = re.search(r"@database_name\s*=\s*N?'([\w]+)'",steptext,re.I)
        s = SQLSYS.get(mat[1].casefold()) if mat else None
        for em in re.finditer(rf'(?i)\bEXEC(?:UTE)?\s+({FQN})',steptext):
            ns=parts(em[1])
            to=resolve(s,ns,{"procedure","function"})
            if to:
                add(step,to,"calls","declared",location(path,ln+line(steptext,em.start())-1))
                runs.add(to)
    schedules = list(re.finditer(r"@schedule_name\s*=\s*N?'([^'\r\n]+)'",raw,re.I))
    expr = []
    for nm in sorted({x[1] for x in schedules if safe_struct(x[1])}):
        m = next(x for x in schedules if x[1]==nm)
        attrs = dict(re.findall(r"@(freq_type|freq_interval|freq_subday_type|freq_subday_interval|freq_relative_interval|freq_recurrence_factor|active_start_time)\s*=\s*(\d+)",raw,re.I))
        expr.append(nm+(" ("+", ".join(f"{k}={v}" for k,v in attrs.items())+")" if attrs else ""))
        sid = new("wwi-agent","schedule",[nm],path,line(raw,m.start()),"SQL Agent schedule")
        add(sid,job,"schedules","declared",location(path,line(raw,m.start())))
    cal = any(w in name.lower() for w in ("month","finance","quarter","year"))
    J.append(dict(asset=job,scheduler="SQL Server Agent",schedule="; ".join(expr) or None,
        trigger="time" if expr else "unknown",runs=sorted(runs),sla=None,calendar_sensitive=cal,
        proposed_target="undecided",notes="Pinned declarations only; scheduler history and effective calendar/timezone not provided."))
    COMPLEX[job]["size"]=len(steps)
    COMPLEX[job]["orchestration"]=len(expr)
    A[job]["metrics"]["statements"]=len(steps)
    A[job]["metrics"]["parse_status"]="partial"

def finish():
    catalog_files=[]
    for s in ("wwi-oltp","wwi-dw","wwi-staging"):
        rel=f"exports/sqlserver/{s}.jsonl"
        digest_ = digest(rel)
        for n,x in readj(rel):
            typ=x.get("type","schema").strip()
            names=[x["schema_name"],x["name"]] if "schema_name" in x else [x["name"]]
            id_=a(s,TYPES[typ],names,ev(rel,n,digest_),typ,True)
            if "partition_row_estimate" in x:
                A[id_]["metrics"]["row_count"]=x["partition_row_estimate"]
            catalog_files.append((s, n,x,id_))
    indexed="exports/source/pinned-files.jsonl"
    rows=readj(indexed)
    for _, r in rows:
        path=r["path"]
        if (r["classification"] in {"manifest_member","stage_definition"}
            and path.endswith(".sql") and not path.startswith("sqlserver/agent/")):
            assert hashlib.sha256((SRC/path).read_bytes()).hexdigest() == r["sha256"],path
            sql_inventory(path)
    packageids=collect_packages(rows,[v for _,v in readj("exports/source/project-members.jsonl")])
    for src,path,ln,callee in pending:
        opts=packageids.get(callee.casefold(),[])
        if len(opts)==1:
            add(src,opts[0],"calls","declared",location(path,ln))
        else:
            unknown(src,"calls",location(path,ln),callee,"declared")
    planpath="ssis/orchestration-plan.json"
    plan=(SRC/planpath).read_text()
    for row in json.loads(plan)["roots"]:
        opts=packageids.get(row["root"].casefold(),[])
        if len(opts)!=1:
            continue
        src=opts[0]
        for node in row["nodes"]:
            nm=node.get("package")
            if not isinstance(nm,str) or not safe_struct(nm):
                continue
            pkg=Path(nm).stem
            matches=packageids.get(pkg.casefold(),[])
            ln=line(plan,plan.find(json.dumps(nm)))
            if len(matches)==1:
                add(src,matches[0],"calls","declared",location(planpath,ln))
            else:
                unknown(src,"calls",location(planpath,ln),pkg,"declared")
    models=[]
    for _, r in rows:
        path=r["path"]
        if re.fullmatch(r"sqlserver/agent/(?:1\d|2[01])_job_.*\.sql",path):
            agent(path,packageids)
        if r["classification"]=="manifest_member" and path.endswith((".cube",".dim",".dsv",".ds",".partitions")):
            t=Path(path).suffix
            id_=new("wwi-ssas","semantic_model" if t==".cube" else "other",
                    [t[1:],Path(path).stem],path,xm(path).sourceline,"SSAS "+t[1:])
            if t==".cube":
                models.append(id_)
            if t==".dsv":
                for _, attr, el in attrs(path):
                    if "DbSchemaName" in attr and "DbTableName" in attr:
                        ns=[attr["DbSchemaName"],attr["DbTableName"]]
                        to=resolve("wwi-dw",ns,{"table","view"})
                        if to:
                            add(id_,to,"reads","declared",location(path,el.sourceline))
                        else:
                            unknown(id_,"reads",location(path,el.sourceline),".".join(ns),"declared")
                for model in models:
                    add(model,id_,"depends_on","declared",location(path,xm(path).sourceline))
        if path.endswith(".pbix"):
            report=new("wwi-pbi","report",[Path(path).stem],path,1,"PBIX report layout metadata",
                       {"sections":r["report_sections"],"embedded_DataModel":r["has_embedded_model"]})
            if r["has_embedded_model"]:
                model=new("wwi-pbi","semantic_model",[Path(path).stem,"embedded"],path,1,"PBIX model member; metadata only")
                add(report,model,"depends_on","declared",location(path,1))
                unknown(model,"depends_on",location(path,1),"embedded model definition unavailable","declared")
                A[model]["metrics"]["parse_status"]="failed"
    ssas_dsv=[k for k,v in A.items() if v["system"]=="wwi-ssas" and v["name"].startswith("dsv.")]
    for m in models:
        for id_ in ssas_dsv:
            add(m,id_,"depends_on","declared",location("wwi-ssasmd/wwi-ssasmd/Wide World Importers.cube",1))
    for s,n,x,id_ in catalog_files:
        for fk in x.get("foreign_keys",[]):
            if "ref_schema" in fk and "ref_table" in fk:
                loc = location(f"exports/sqlserver/{s}.jsonl",n)
                ns=[fk["ref_schema"],fk["ref_table"]]
                to=resolve(s,ns,{"table"})
                if to and to!=id_:
                    add(id_,to,"depends_on","declared",loc)
                elif not to:
                    unknown(id_,"depends_on",loc,".".join(ns),"declared")
    sql_fragments()
    edge_rows=[]
    edge_evidence=[]
    missing=[]
    ins,outs,unresolved=defaultdict(set),defaultdict(set),Counter()
    for (origin,target,typ,method), locs in sorted(E.items()):
        is_unresolved=target not in A
        if is_unresolved:
            unresolved[origin]+=1
        if not is_unresolved and method!="inferred":
            ins[target].add(origin)
            outs[origin].add(target)
        refs=[]
        label=None
        for (path,start,end),what in sorted(locs,key=str):
            label=what or label
            edge_evidence.append(dict(origin=origin,target=target,relation=typ,method=method,
                                      path=path,source_revision=PIN if not path.startswith("exports/") else None,
                                      start_line=start,end_line=end,unresolved=what))
            refs.append(ev("exports/source/lineage-evidence.jsonl",len(edge_evidence)))
        row={"from":origin,"to":target,"type":typ,"method":method,"evidence":refs,
             "confidence":"medium" if is_unresolved or method=="inferred" else "high"}
        if is_unresolved:
            row["unresolved_target"]=label or "unresolved reference"
            loc,what=locs[0]
            missing.append(dict(source=origin,target=target,reference=row["unresolved_target"],source_path=loc[0],
                     line=loc[1],resolution_attempt="pinned identity and supported grammar sweep",owner="technical owner / system custodian",
                     evidence=refs[0]["ref"]))
        elif A[target]["system"]!=A[origin]["system"]:
            row["cross_system"]=True
        edge_rows.append(row)
    for id_,v in A.items():
        if v["presence"]["nonprod"]:
            v["rationale"]="Reader-visible in the approved local fixture; production presence unknown."
        else:
            v["rationale"]="Confirmed in pinned file metadata only; not observed live under the agreed non-prod route. Production status unknown."
            v["sources"].append(ev("exports/manifest.json",1))
        if v["metrics"]["parse_status"]=="not_applicable" and v["kind"] in {"procedure","function","view"}:
            v["metrics"]["parse_status"]="partial"
        v["metrics"].update(fan_in=len(ins[id_]),fan_out=len(outs[id_]),unresolved_refs=unresolved[id_])
        if v["metrics"]["parse_status"]=="parsed":
            v["assessed_depth"]="parsed"
    dump_lines("exports/source/declarations.jsonl",facts)
    dump_lines("exports/source/lineage-evidence.jsonl",edge_evidence)
    dump_lines("exports/source/unresolved.jsonl",missing)
    dump("inventory/assets.json",dict(**ENV,assets=[A[k] for k in sorted(A)],
        value_provenance={k:{"":"FACT","/rationale":"INFERRED","/confidence":"INFERRED"} for k in sorted(A)},
        coverage=dict(prod_objects=None,assessed=[],shared_utility=[],unreachable=[],unresolved=[])))
    dump("inventory/lineage.json",dict(**ENV,edges=edge_rows))
    dump("inventory/orchestration-map.json",dict(**ENV,jobs=sorted(J,key=lambda x:x["asset"])))
    dump("inventory/_state/structural-factors.json",{k:dict(v) for k,v in sorted(COMPLEX.items())})
    assert all(x["from"] in A and (x["to"] in A or "unresolved_target" in x) for x in edge_rows)
    print("ASSETS",len(A),dict(sorted(Counter(x["system"] for x in A.values()).items())))
    print("SSIS",dict(Counter(x["kind"] for x in A.values() if x["system"]=="wwi-ssis")))
    print("EDGES",len(edge_rows),"UNRESOLVED",len(missing),"JOBS",len(J))

if __name__=="__main__":
    finish()
