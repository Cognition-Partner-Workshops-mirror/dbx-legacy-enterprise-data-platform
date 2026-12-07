"""Deterministic E1 closeout checks, not an independent-session audit."""
import hashlib
import json
import re
from collections import defaultdict
from pathlib import Path

root=Path(__file__).resolve().parents[2]
def read(name):
    return json.loads((root/name).read_text())
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

a,l,o,m,w,v,q=[read(f"inventory/{name}.json") for name in
    ("assets","lineage","orchestration-map","target-map","work-packages","verification-spec","open-questions")]
assets={x["id"]:x for x in a["assets"]}
edge_keys=set()
outgoing=defaultdict(set)
incoming=defaultdict(set)
unknown=defaultdict(set)
question_ids={x["id"] for x in q["questions"]}
assert len(assets)==len(a["assets"]) and assets.keys()==a["value_provenance"].keys()
for row in l["edges"]:
    x,y,rel,method=[row[k] for k in ("from","to","type","method")]
    assert (x,y,rel,method) not in edge_keys and x in assets
    edge_keys.add((x,y,rel,method))
    if row.get("unresolved_target"):
        assert y not in assets and ":other:unresolved." in y and row["confidence"]!="high"
        unknown[x].add(y)
    else:
        assert y in assets
        if method!="inferred" and rel!="contains":
            outgoing[x].add(y)
            incoming[y].add(x)
for key,r in assets.items():
    assert r["metrics"]["unresolved_refs"]==len(unknown[key])
    assert r["metrics"]["fan_in"]==len(incoming[key]) and r["metrics"]["fan_out"]==len(outgoing[key])
    assert set(r.get("open_questions",[]))<=question_ids
    assert r["usage"]["usage_tier"]=="unknown" and r["usage"]["executions"] is None
    assert r["disposition"]!="Retire"

mappings={x["asset"]:x for x in m["mappings"]}
assert len(mappings)==len(m["mappings"])==len(assets) and mappings.keys()==assets.keys()
assert all(r["disposition"]==mappings[k]["disposition"] for k,r in assets.items())
assert all(j["asset"] in assets and set(j["runs"])<=assets.keys() for j in o["jobs"])
packages={x["id"]:x for x in w["packages"]}
assert len(packages)==len(w["packages"])
assignment={}
for p in packages.values():
    assert 0<len(p["assets"])<=20 and p["effort"]["acu_p90"]>=p["effort"]["acu_p50"]
    assert set(p["assets"])<=assets.keys()
    for k in p["depends_on"]:
        assert k in assets or k in packages and packages[k]["wave"] < p["wave"]
    if not p["is_sample"]:
        for k in p["assets"]:
            assert k not in assignment
            assignment[k]=p
for x,y,rel,method in edge_keys:
    if method=="inferred" or rel=="contains" or y not in assets:
        continue
    if rel in {"writes","schedules","feeds"}:
        x,y=y,x
    if x not in assignment or x==y:
        continue
    p=assignment[x]
    if y not in assignment:
        assert y in p["depends_on"]
    else:
        other=assignment[y]
        joint={k.split(":")[0] for k in p["risks"] if k.startswith("Joint cut SCC-")}
        peer={k.split(":")[0] for k in other["risks"] if k.startswith("Joint cut SCC-")}
        assert p==other or joint&peer or other["id"] in p["depends_on"]
assert {row["asset"] for row in v["specs"]}=={x for p in packages.values() if p["is_sample"] for x in p["assets"]}
for row in v["specs"]:
    assert not row["row_values_allowed"] and row["result"]["status"]=="not_run"
    assert row["target"].startswith("devin_dev.") and (root/row["result"]["details_ref"].split("#")[0]).is_file()

packroot=root/"exports/prod-pack/accepted"
manifest=read("exports/prod-pack/accepted/manifest.json")
for f in manifest["files"]:
    if f["sha256"]:
        source=f["evidence_class"]=="synthetic_fixture"
        assert sha(packroot/("synthetic" if source else "observed")/f["file_name"])==f["sha256"]
bucketed={x for v in a["coverage"].values() if isinstance(v,list) for x in v}
assert bucketed=={k for k,r in assets.items() if r["presence"]["prod"] is True}
assert len(bucketed)==sum(len(v) for v in a["coverage"].values() if isinstance(v,list))
checked={}
for row in a["assets"]+l["edges"]:
    for ev in row.get("sources",row.get("evidence",[])):
        if ev.get("checksum") and ev["kind"]=="file":
            name=ev["ref"].split("#")[0]
            if name not in checked:
                checked[name]=sha(root/name)
            assert checked[name].casefold()==ev["checksum"].casefold(),name
scan=list((root/"inventory").glob("*.json"))+list(packroot.glob("*/*.csv"))
secret=re.compile(r"(?i)password\s*[:=]\S+|access[_ ]token\s*[:=]|-----BEGIN [A-Z ]*PRIVATE KEY|jdbc:")
assert all(not secret.search(f.read_text()) for f in scan)
print(f"Closeout cross-check: {len(assets)} assets; {len(edge_keys)} edges; {len(assignment)} ordered assets; "
      f"{len(bucketed)} confirmed fixture IDs; {len(checked)} evidence hashes; {len(scan)} inventory/pack files scanned; no retirement or full sample pass.")
