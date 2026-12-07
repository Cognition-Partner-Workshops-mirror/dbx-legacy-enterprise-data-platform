"""Apply the audit SQL lineage correction to the reconciled inventory."""
from collections import Counter, defaultdict
from functools import lru_cache
from importlib import import_module
import json
import re
import subprocess

sql = import_module("first-pass")
R, PIN = sql.R, sql.PIN
read = lambda p: json.loads((R / p).read_text())
lines = lambda p: [json.loads(x) for x in (R / p).read_text().splitlines()]
lineage = read("inventory/lineage.json")
assets = read("inventory/assets.json")["assets"]
for a in assets:
    sql.A[a["id"]] = a
    if a["kind"] == "function":
        sql.L[a["system"], tuple(a["name"].casefold().split("."))].add(a["id"])

@lru_cache(None)
def raw(path):
    return subprocess.check_output(["git", "show", f"{PIN}:{path}"], cwd=R)

@lru_cache(None)
def source(path):
    return sql.fscan(raw(path).decode("utf-8-sig", errors="replace"))

@lru_cache(None)
def definitions(path):
    return [m for m in sql.DECL.finditer(source(path)) if not sql.parts(m["name"])[-1].startswith(("#","@"))]

def body(path, start):
    text = source(path)
    for i, match in enumerate(definitions(path)):
        if sql.line(text, match.start()) == start:
            end = definitions(path)[i + 1].start() if i + 1 < len(definitions(path)) else len(text)
            return match.end(), text[match.end():end]
    raise ValueError((path, start))

functions = re.compile(rf"(?<![\w.#@])(?P<name>(?:{sql.IDS})(?:[ \t]*\.[ \t]*(?:{sql.IDS})){{1,2}})[ \t]*\(", re.I)
calls = defaultdict(set)
local = defaultdict(set)
cte = re.compile(rf"(?:\bWITH\b|,)\s+({sql.IDS})(?:\s*\([^;()]*\))?\s+AS\s*\(", re.I)
cursor = re.compile(rf"\bDECLARE\s+({sql.IDS})\s+(?:\w+\s+)*?CURSOR\b", re.I)
for d in lines("exports/source/declarations.jsonl"):
    if not d["path"].endswith(".sql") or d["kind"] not in {"procedure","view","function","table","other","policy"}:
        continue
    ident = sql.qid(d["system"], d["kind"], d["name"].split("."))
    if ident not in sql.A:
        continue
    path = d["path"]
    offset, text = body(path, d["line"])
    local[ident].update(sql.parts(m[1])[0].casefold() for pattern in (cte, cursor) for m in pattern.finditer(text))
    for m in functions.finditer(text):
        target = sql.resolve(d["system"], sql.parts(m["name"]), {"function"})
        if target and target != ident:
            calls[ident, target].add((path, sql.line(source(path), offset + m.start())))

@lru_cache(None)
def package_sql_locals(path):
    root = sql.etree.fromstring(raw(path), sql.etree.XMLParser(no_network=True, resolve_entities=False))
    out = []
    for elem in root.iter():
        if not isinstance(elem.tag, str):
            continue
        attrs = sql.at(elem)
        command = attrs.get("SqlStatementSource") if sql.tag(elem.tag) == "SqlTaskData" else None
        if sql.tag(elem.tag) == "property" and attrs.get("name", "").casefold() == "sqlcommand":
            command = elem.text
        if command:
            text = sql.fscan(command)
            names = {sql.parts(m[1])[0].casefold() for pattern in (cte, cursor) for m in pattern.finditer(text)}
            out.append((elem.sourceline, elem.sourceline + text.count("\n"), names))
    return out

origins = {i: x for i, x in enumerate(lines("exports/source/lineage-evidence.jsonl"), 1)}
def embedded_local(edge, label):
    for ev in edge["evidence"]:
        path, _, anchor = ev["ref"].partition("#L")
        if path == "exports/source/lineage-evidence.jsonl":
            orig = origins[int(anchor)]
            if orig["path"].endswith(".dtsx") and any(start <= orig["start_line"] <= end and label in names
                    for start, end, names in package_sql_locals(orig["path"])):
                return True
    return False

classified = []
tokens = {"as","count","date","on","string_split","set","select","values","output","inserted","deleted"}
system_utility = {"sp_addextendedproperty","sp_updateextendedproperty","sp_dropextendedproperty","sp_executesql"}
for edge in lineage["edges"]:
    label = edge.get("unresolved_target","").casefold()
    if not label:
        continue
    category = None
    if label.startswith(("sys.","information_schema.","msdb.dbo.sys")) or label.split(".")[-1] in system_utility:
        category = "system_or_utility"
    elif label.startswith(("#","@")) or label in local[edge["from"]] or embedded_local(edge, label):
        category = "local_relation_or_cursor"
    elif label in tokens:
        category = "parser_token_or_builtin"
    if category:
        classified.append(dict(category=category, **edge))
excluded = {e["to"] for e in classified}
lineage["edges"] = [e for e in lineage["edges"] if e["to"] not in excluded
                    and e.get("evidence", [{}])[0].get("extractor") != "pinned SQL function call@1"]
anchors = []
receipt = "exports/source/function-call-evidence.jsonl"
for (origin, target), refs in sorted(calls.items()):
    evidence = []
    for path, line in sorted(refs):
        anchors.append(dict(origin=origin, target=target, path=path, source_revision=PIN, line=line))
        evidence.append(dict(kind="file", ref=f"{receipt}#L{len(anchors)}", extractor="pinned SQL function call@1"))
    lineage["edges"].append({"from": origin, "to": target, "type": "calls", "method": "parsed", "confidence": "high",
                             "evidence": evidence})
(R / receipt).write_text("".join(json.dumps(x, sort_keys=True) + "\n" for x in anchors))
prior_path = R / "inventory/_state/lineage-classifications.json"
if prior_path.exists():
    classified = list({e["to"]: e for e in [*read("inventory/_state/lineage-classifications.json")["excluded"], *classified]}.values())
for path, value in (
    ("inventory/lineage.json", lineage),
    ("inventory/_state/lineage-classifications.json", {
        "source_revision": PIN, "counts": Counter(e["category"] for e in classified),
        "excluded": classified, "function_call_pairs": len(calls),
    }),
):
    (R / path).write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")
print(f"{len(calls)} resolved function call pairs; classified {dict(Counter(e['category'] for e in classified))}; "
      f"{sum('unresolved_target' in e for e in lineage['edges'])} unresolved")
