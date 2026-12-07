"""Record the decision desk check without treating it as an independent audit."""
from collections import Counter
from datetime import datetime, timezone
import hashlib
import json
import math
from pathlib import Path

R = Path(__file__).resolve().parents[1]
def read(path):
    return json.loads((R/path).read_text())
def write(path,value):
    (R/path).write_text(json.dumps(value,indent=2,sort_keys=True)+"\n")

A,L,T,W,V,Q=(read("inventory/"+x+".json") for x in (
    "assets","lineage","target-map","work-packages","verification-spec","open-questions"))
assets={x["id"]:x for x in A["assets"]}
maps={x["asset"]:x for x in T["mappings"]}
packages={x["id"]:x for x in W["packages"]}
samples={x["asset"]:x for x in V["specs"]}
unresolved={e["from"] for e in L["edges"] if "unresolved_target" in e}
default=[x["id"] for x in assets.values() if x["disposition_rule"]=="R6-default"]
spot=sorted(default,key=lambda x:hashlib.sha256(x.encode()).hexdigest())[:math.ceil(len(default)*.10)]
high=[x["id"] for x in assets.values() if x.get("complexity",{}).get("tier") in ("HIGH","VERY_HIGH")]
exceptions=[x["id"] for x in assets.values() if x["decided_by"]!="rule" or x["disposition"]=="Refactor"]
checked=sorted(set(spot)|set(high)|set(exceptions))
assert set(assets)==set(maps)
assert not any(x["disposition"]=="Retire" for x in assets.values())
for i in checked:
    row=assets[i]
    refs=row["sources"]
    assert refs and all((R/x["ref"].split("#")[0]).is_file() for x in refs)
    assert row["owner"] and row["rationale"] and maps[i]["disposition"]==row["disposition"]
    assert i in packages[row["work_package"]]["assets"]
for s in samples:
    assert packages[assets[s]["work_package"]]["is_sample"]
sample_receipt=read("reports/sample-evidence.json")
for test in sample_receipt["samples"]:
    p=packages[assets[test["asset"]]["work_package"]]
    assert test["result"]==samples[test["asset"]]["result"]["status"]
    if test["result"]=="pass":
        local=test["sqlserver"]["elapsed_seconds"]
        remote=test["databricks"]["elapsed_seconds"]
        p["risks"].append(f"{test['id']} synthetic check ran in {local}s SQL Server / {remote}s Databricks including SQL description; elapsed time is not conversion ACU calibration.")
    if test["result"]=="fail":
        p["risks"].append(f"{test['id']} synthetic comparison failed; resolve the discrepancy before accepting the converted pattern.")
for p in packages.values():
    assert p["effort"]["acu_p50"] <= p["effort"]["acu_p90"]
    assert all(packages[x]["wave"]<p["wave"] for x in p["depends_on"])
catalog_ids={
    "wwi-oltp:view:sales.vw_orderactivitysummary",
    "wwi-oltp:procedure:sales.usp_getorderactivitycount",
    "wwi-dw:procedure:integration.getlastetlcutofftime",
}
calendar={x for x in assets if x.startswith("wwi-agent:") and "calendar%20" in x}
identity={
    "wwi-oltp:procedure:website.changepassword",
    "wwi-oltp:procedure:website.activatewebsitelogon",
    "wwi-oltp:table:application.people",
}
questions=[
 ("Q-007","Where should SQL application identity workflows remain, and which People fields may be projected for analytics?",
  "Do not port credential or login writes; require a separately governed projection and temporal behavior review.","Technical owner / application custodian",identity),
 ("Q-008","What executes at Calendar Close and who owns its schedule, dependencies and verified run history?",
  "The DBA saw the fixture job and a disabled schedule, but the step body and complete run history are unknown.","DBA / orchestration owner",calendar),
 ("Q-009","Can the DBA confirm the fixture comparison delta and provide sanitized matching definitions or catalog attestations?",
  "Use the line-level inventory: 827 local matches in 829 DBA SQL object rows; two have no local match and one comparable module changed.","DBA",catalog_ids),
 ("Q-010","Is SSIS scheduled for retirement or shutdown, and if so on what approved path and dates?",
  "No owner decision exists. Retain R6 as the provisional default; do not infer a shutdown from the target design.",
  "Technical owner / SSIS custodian",{x for x,a in assets.items() if a["system"]=="wwi-ssis"})]
known={x["id"] for x in Q["questions"]}
for q, question, assumption, owner, affected in questions:
    assert affected <= assets.keys()
    if q not in known:
        Q["questions"].append(dict(id=q,question=question,assumption=assumption,owner=owner,status="open",
                                   blocking="disposition",affects=sorted(affected),
                                   raised_at=datetime.now(timezone.utc).isoformat(timespec="seconds")))
    for x in affected:
        row=assets[x]
        row["open_questions"]=sorted(set(row.get("open_questions",[]))|{q})
        A["value_provenance"][x]["/open_questions"]="INFERRED"
review=dict(reviewed_by="assessment operator; rules and evidence-path desk check, not independent",
            highest_tiers=high,reviewed_non_rule_or_refactor=exceptions,default_pool=len(default),
            default_spot_checked=spot,distinct_reviewed=len(checked),
            holds=dict(unresolved_reviewed=sum(i in unresolved for i in checked),
                       implementation_review="Required before cutover; this check did not read all source logic end to end."))
write("inventory/_state/disposition-desk-check.json",review)
for p,doc in (("assets",A),("open-questions",Q),("work-packages",W)):
    doc["generated_at"]=datetime.now(timezone.utc).isoformat(timespec="seconds")
    write(f"inventory/{p}.json",doc)
print(f"Desk check: {len(high)} HIGH/VERY_HIGH, {len(exceptions)} non-rule/refactor, "
      f"{len(spot)}/{len(default)} defaults, {len(checked)} distinct rows; no Retire; "
      f"{len(packages)} packages have ordered prerequisites.")
