"""Run-scoped static discovery, pinned to the E1 Git revision."""
import hashlib
import io
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
import zipfile
from collections import defaultdict
from pathlib import Path, PurePosixPath

REV = "137c0c044ae9f19e3e29f16dabe02a7a863d2fce"
BASES = ("wwi-ssdt", "wwi-dw-ssdt", "sqlserver", "wwi-ssis", "ssis", "wwi-ssasmd", "power-bi-dashboards")
PART = r'(?:\[[^\]\r\n]+\]|"[^"\r\n]+"|[A-Za-z_#][\w$#@-]*)'
FQN = PART + r'(?:[ \t]*\.[ \t]*' + PART + r'){0,3}'
DECL = re.compile(r"(?im)^[ \t]*CREATE\s+(?:OR\s+ALTER\s+)?(EXTERNAL\s+TABLE|TABLE|VIEW|PROC(?:EDURE)?|FUNCTION|SEQUENCE|SYNONYM|TRIGGER|SCHEMA|TYPE|ROLE|SECURITY\s+POLICY|PARTITION\s+(?:FUNCTION|SCHEME))\s+(" + FQN + ")")
KINDS = dict(table="table", view="view", proc="procedure", procedure="procedure", function="function",
             sequence="sequence", schema="schema", role="role", **{"external table": "external_table", "security policy": "policy"})
TOKENS = re.compile(r"(?is)--[^\n]*|/\*.*?\*/|N?'(?:''|[^'])*'")
REFERENCES = re.compile(r"(?i)\b(REFERENCES|MERGE(?:\s+INTO)?|INSERT(?:\s+INTO)?|DELETE\s+FROM|UPDATE|FROM|JOIN|EXEC(?:UTE)?)\s+(" + FQN + ")")
FEATURES = {
    "cursor": r"\bCURSOR\b", "loop": r"\bWHILE\b", "exception": r"\bBEGIN\s+CATCH\b",
    "dynamic": r"\bsp_executesql\b|\bEXEC(?:UTE)?\s*\(", "temporary": r"(?:^|\s)#[A-Za-z_]",
    "merge": r"\bMERGE\b", "pivot": r"\bUNPIVOT\b|\bPIVOT\b", "xml_json": r"\b(?:XML|JSON_VALUE|OPENJSON)\b",
    "external": r"\b(?:OPENQUERY|OPENROWSET)\b", "temporal": r"\bSYSTEM_VERSIONING\b|\bSYSTEM_TIME\b",
    "partitioned": r"\bPS_Date\b", "recursive_candidate": r"\bWITH\s+\w+\s+AS\s*\(",
}
STRUCTURE = re.compile(r"(?im)^[ \t]*(SELECT|INSERT|UPDATE|DELETE|MERGE|EXEC(?:UTE)?|IF|WHILE|CREATE|ALTER|SET|DECLARE|RETURN|THROW|RAISERROR|WITH|TRUNCATE)\b")
GIT = subprocess.check_output(["git", "ls-tree", "-r", "--name-only", REV, "--", *BASES], text=True).splitlines()
GIT_SET = set(GIT)
records = defaultdict(list)
gaps = []
visited = set()


def blob(path):
    if path not in GIT_SET:
        raise ValueError("path not in pinned allowlist")
    visited.add(path)
    return subprocess.check_output(["git", "show", f"{REV}:{path}"])


def xml(path):
    return ET.fromstring(blob(path))


def tag(value):
    return value.rsplit("}", 1)[-1]


def line(path_text, offset):
    return path_text.count("\n", 0, offset) + 1


def clean_name(value):
    return ".".join(p.strip().strip('[]"') for p in value.split("."))


def safe_label(value):
    return isinstance(value, str) and re.fullmatch(r"[\w .:/()#$\[\]\\@-]{1,150}", value) is not None


def record(system, path, kind, name, start=1, end=None, **extra):
    if not safe_label(name):
        gaps.append({"path": path, "reason": "unsupported identifier shape; not exported"})
        return
    records[system].append(dict(path=path, source_line=start, source_end_line=end or start, kind=kind, name=name, **extra))


def without_values(text):
    return TOKENS.sub(lambda m: re.sub(r"[^\n]", " ", m[0]), text)


def sql_systems(path):
    if path.startswith(("wwi-ssdt/", "sqlserver/oltp/")):
        return ["sql-wwi-oltp"]
    if path.startswith(("wwi-dw-ssdt/", "sqlserver/warehouse/", "sqlserver/procedures/", "sqlserver/views/")):
        return ["sql-wwi-dw"]
    if path.startswith(("sqlserver/staging/", "sqlserver/reference/")):
        return ["sql-wwi-staging"]
    if path.startswith("sqlserver/control/"):
        return ["sql-wwi-dw", "sql-wwi-staging"]
    return []


ssdt_paths = set()
for manifest in [p for p in GIT if p.endswith(".sqlproj")]:
    root = xml(manifest)
    for item in root.iter():
        if tag(item.tag) != "Build" or not item.get("Include"):
            continue
        path = str(PurePosixPath(manifest).parent / item.get("Include").replace("\\", "/"))
        if path in GIT_SET:
            ssdt_paths.add(path)
        else:
            gaps.append({"path": manifest, "reason": "Build item absent from pinned tree", "candidate_path": path})

for path in GIT:
    if not path.endswith(".sql") or not sql_systems(path):
        continue
    if path.startswith(("wwi-ssdt/", "wwi-dw-ssdt/")) and path not in ssdt_paths:
        gaps.append({"path": path, "reason": "not a build item; contextual only"})
        continue
    data = blob(path)
    text = without_values(data.decode("utf-8-sig", errors="replace"))
    decls = [m for m in DECL.finditer(text) if not m[2].startswith(("#", "@"))]
    if not decls:
        gaps.append({"path": path, "reason": "no supported top-level declaration; deployment/seed/extension or syntax gap"})
    for idx, match in enumerate(decls):
        stop = decls[idx + 1].start() if idx + 1 < len(decls) else len(text)
        definition = text[match.start():stop]
        subspans = [line(text, match.start() + m.start()) for m in STRUCTURE.finditer(definition)]
        edges = []
        for dep in REFERENCES.finditer(definition):
            op = dep[1].upper()
            target = clean_name(dep[2])
            if safe_label(target) and not target.startswith(("#", "@")) and target.casefold() not in {"set", "select", "values", "from"}:
                edges.append([op, target, line(text, match.start() + dep.start())])
        features = {key: count for key, rx in FEATURES.items() if (count := len(re.findall(rx, definition, re.I)))}
        for system in sql_systems(path):
            record(system, path, KINDS.get(match[1].lower(), "other"), clean_name(match[2]),
                   line(text, match.start()), line(text, max(match.start(), stop - 1)),
                   deployment_basis="ssdt_build_item" if path in ssdt_paths else "custom_sql_path_definition",
                   dialect_kind=match[1].upper(), keyword_candidate_refs=edges,
                   statement_start_lines=sorted(set(subspans)), features=features)

for path in [p for p in GIT if p.startswith("sqlserver/security/") and p.endswith(".sql")]:
    data = without_values(blob(path).decode("utf-8-sig", errors="replace"))
    context = {"OltpDatabase": "sql-wwi-oltp", "StagingDatabase": "sql-wwi-staging", "DwDatabase": "sql-wwi-dw"}
    current = None
    for match in re.finditer(r"(?im)^[ \t]*(?:USE\s+\[\$\((\w+)\)\]|CREATE\s+ROLE\s+(" + PART + "))", data):
        if match[1]:
            current = context.get(match[1])
        elif current:
            record(current, path, "role", clean_name(match[2]), line(data, match.start()), deployment_basis="security_definition_sqlcmd_use_mapping")
    gaps.append({"path": path, "reason": "runtime grantee strings and security command bodies not exported"})

for path in [p for p in GIT if re.search(r"sqlserver/agent/\d+_job_.*\.sql$", p)]:
    data = blob(path).decode("utf-8-sig", errors="replace")
    job = re.search(r"DECLARE\s+@JobName\s+SYSNAME\s*=\s*N?'([\w .-]+)'", data, re.I)
    if not job:
        gaps.append({"path": path, "reason": "Agent job variable not recognized"})
        continue
    steps = list(re.finditer(r"\bsp_add_jobstep\b", data, re.I))
    schedule = re.search(r"\bsp_attach_schedule[^;]*@schedule_name\s*=\s*N?'([\w .-]+)'", data, re.I)
    package_refs = sorted(set(re.findall(r"(?i)\b((?:Master|DailyETL)[_\w]*\.dtsx)\b", data)))
    fields = {key: int(m[1]) for key in ("freq_type", "freq_interval", "freq_subday_type", "freq_subday_interval", "freq_relative_interval", "freq_recurrence_factor", "active_start_time") if (m := re.search(r"@" + key + r"\s*=\s*(\d+)", data, re.I))}
    record("agent-wwi", path, "etl_job", job[1], line(data, job.start()), len(data.splitlines()),
           step_count=len(steps), packages=package_refs, schedule=schedule[1] if schedule else None,
           schedule_fields=fields, calendar_sensitive=bool(re.search(r"month|close", job[1], re.I)))
    if schedule:
        record("agent-wwi", path, "schedule", schedule[1], line(data, schedule.start()), attaches_to=job[1])

declared_pkgs = set()
for path in [p for p in GIT if p.endswith(".dtproj")]:
    system = "ssis-wwi-stock" if path.startswith("wwi-ssis/") else "ssis-wwi-custom"
    project = PurePosixPath(path)
    try:
        project_root = xml(path)
    except ET.ParseError:
        gaps.append({"path": path, "reason": "SSIS project XML parse failed"})
        continue
    for item in project_root.iter():
        package = next((v for k, v in item.attrib.items() if tag(k) == "Name" and v.endswith(".dtsx")), None)
        if tag(item.tag) != "Package" or not package:
            continue
        file = str(project.parent / package)
        if file in declared_pkgs:
            continue
        declared_pkgs.add(file)
        if file not in GIT_SET:
            gaps.append({"path": path, "reason": "SSIS project references missing DTSX", "candidate_path": file})
            record(system, path, "package", f"{project.stem}.{Path(package).stem}", project=path, parse_error=True)
            continue
        try:
            raw = blob(file)
            root = ET.fromstring(raw)
        except ET.ParseError:
            gaps.append({"path": file, "reason": "DTSX XML parse failed"})
            record(system, file, "package", f"{project.stem}.{Path(package).stem}", project=path, parse_error=True)
            continue
        elem_count = defaultdict(int)
        component_ids, connection_aliases, parameter_names, calls = (set() for _ in range(4))
        for node in root.iter():
            node_type = tag(node.tag)
            elem_count[node_type] += 1
            attr = {tag(k): v for k, v in node.attrib.items()}
            if node_type == "component" and safe_label(v := attr.get("componentClassID")):
                component_ids.add(v)
            if node_type == "ConnectionManager" and safe_label(v := attr.get("ObjectName")):
                connection_aliases.add(v)
            if node_type in {"Parameter", "PackageParameter", "ParameterBinding"} and safe_label(v := attr.get("ObjectName") or attr.get("Name") or attr.get("ParameterName")):
                parameter_names.add(v)
            for key, value in attr.items():
                if key in {"PackageName", "PackageNameFromProjectReference", "Name"} and safe_label(value) and value.lower().endswith(".dtsx"):
                    calls.add(PurePosixPath(value.replace("\\", "/")).name)
            if node_type in {"PackageName", "PackageNameFromProjectReference"} and safe_label(node.text) and node.text.lower().endswith(".dtsx"):
                calls.add(PurePosixPath(node.text.replace("\\", "/")).name)
        calls.discard(package)
        package_text = raw.decode("utf-8-sig", errors="replace")
        record(system, file, "package", f"{project.stem}.{Path(package).stem}", 1, len(package_text.splitlines()),
               project=path, declared_calls=sorted(calls), task_count=max(0, elem_count["Executable"] - 1),
               control_links=elem_count["PrecedenceConstraint"], data_flow_links=elem_count["path"],
               component_classes=sorted(component_ids), connection_aliases=sorted(connection_aliases),
               parameter_names=sorted(parameter_names), expressions=elem_count["PropertyExpression"],
               embedded_sql_mentions=len(re.findall(r"SQLStatementSource|SqlCommand", package_text, re.I)),
               custom_component_risk=bool(re.search(r"ScriptTask|ScriptComponent", package_text, re.I)),
               oracle_boundary="01_oracle_extract" in file)
for path in sorted(p for p in GIT if p.endswith(".dtsx") and p not in declared_pkgs):
    gaps.append({"path": path, "reason": "DTSX not referenced by parsed project manifest"})

plan_path = "ssis/orchestration-plan.json"
plan_text = blob(plan_path).decode("utf-8-sig")
plan = json.loads(plan_text)
node_start = 0
for root in plan["roots"]:
    parent = f"{root['project']}.{root['root']}"
    for node in root["nodes"]:
        name = node["name"]
        occurrence = plan_text.find('"name": ' + json.dumps(name), node_start)
        if occurrence >= 0:
            node_start = occurrence + 1
        calls = set()
        for invocation in [node, *node.get("children", []), *node.get("in_package_children", [])]:
            if safe_label(invocation.get("project")) and safe_label(invocation.get("package")):
                calls.add(f"{invocation['project']}.{invocation['package']}")
        before = [[e["from"], e.get("value", "unknown"), bool(e.get("expression"))]
                  for e in root["edges"] if e["to"] == name and safe_label(e["from"])]
        record("ssis-wwi-custom", plan_path, "etl_step", f"{parent}.{name}",
               line(plan_text, max(0, occurrence)), parent_name=parent, step_name=name, step_type=node["kind"],
               planned_calls=sorted(calls), upstream_conditions=before, has_sql=bool(node.get("sql")),
               deployment_basis="source_plan_only_not_observed")

for path in [p for p in GIT if p.endswith(".dwproj") and p.startswith("wwi-ssasmd/")]:
    project = xml(path)
    record("ssas-wwi", path, "other", PurePosixPath(path).stem)
    for rel in sorted({n.text for n in project.iter() if tag(n.tag) == "FullPath" and n.text}):
        candidate = str(PurePosixPath(path).parent / rel.replace("\\", "/"))
        if candidate not in GIT_SET:
            gaps.append({"path": path, "reason": "SSAS declared member absent", "candidate_path": candidate})
            continue
        model = xml(candidate)
        suffix = PurePosixPath(rel).suffix.lower()
        counts = defaultdict(int)
        for n in model.iter():
            counts[tag(n.tag)] += 1
        record("ssas-wwi", candidate, "semantic_model" if suffix == ".cube" else "other",
               PurePosixPath(rel).stem + ("" if suffix == ".cube" else suffix), project=path,
               element=tag(model.tag), measures=counts["Measure"], dimensions=counts["Dimension"],
               partitions=counts["Partition"], calculated_scripts=counts["MdxScript"])
    for excluded in [p for p in GIT if p.startswith("wwi-ssasmd/") and ("DESKTOP" in p or "ThinkerPad" in p)]:
        gaps.append({"path": excluded, "reason": "machine-specific variant excluded by canonical project manifest"})

for path in sorted(p for p in GIT if p.startswith("power-bi-dashboards/") and p.endswith(".pbix")):
    with zipfile.ZipFile(io.BytesIO(blob(path))) as archive:
        layout = json.loads(archive.read("Report/Layout").decode("utf-16-le").lstrip("\ufeff"))
    record("pbi-wwi", path, "report", PurePosixPath(path).stem, sections=len(layout["sections"]),
           visuals=sum(len(s.get("visualContainers", [])) for s in layout["sections"]),
           declared_sql_system="sql-wwi-oltp" if "SalesOrders" in path else "sql-wwi-dw",
           declared_source_ref="power-bi-dashboards/README.md",
           semantic_model_gap=True, no_cache_read=True)

output = Path(sys.argv[1])
output.mkdir(parents=True, exist_ok=True)
for system, rows in sorted(records.items()):
    payload = "".join(json.dumps(r, sort_keys=True, ensure_ascii=False) + "\n" for r in sorted(rows, key=lambda r: (r["path"], r["source_line"], r["name"])))
    (output / f"{system}-git.jsonl").write_text(payload, encoding="utf-8")
    print(f"{system}: {len(rows)} definition records")
(output / "git-omissions.jsonl").write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in gaps), encoding="utf-8")
(output / "git-inputs.json").write_text(json.dumps({
    "revision": REV, "scoped_files": len(GIT), "inspected_files": len(visited), "sqlproj_build_paths": len(ssdt_paths),
    "dtproj_declared_packages": len(declared_pkgs), "roots": {root: sum(path.startswith(root + "/") for path in GIT) for root in BASES},
    "omissions_recorded": len(gaps),
}, indent=2) + "\n", encoding="utf-8")
