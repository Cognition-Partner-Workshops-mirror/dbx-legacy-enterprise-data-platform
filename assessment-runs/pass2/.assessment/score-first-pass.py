"""Apply the v0.2.0 first-pass factor bands without proposing dispositions."""
from collections import Counter
import json
from pathlib import Path

R = Path(__file__).resolve().parents[1]

def read(path):
    return json.loads((R / path).read_text())

A = read("inventory/assets.json")
facts = read("inventory/_state/structural-factors.json")
defs = {
    "cursor": ("tsql.cursor", "behavior_risk", "medium"),
    "loop": ("tsql.loop", "behavior_risk", "medium"),
    "temp": ("tsql.temporary_data", "parity", "low"),
    "merge": ("tsql.merge", "behavior_risk", "medium"),
    "pivot": ("tsql.pivot", "parity", "low"),
    "recursive": ("tsql.recursion", "parity", "medium"),
    "xmljson": ("tsql.xml_json", "parity", "medium"),
    "dynamic": ("dynamic_sql", "behavior_risk", "medium"),
    "external": ("external_code", "blocker", "high"),
    "unparsed": ("parse_gap", "unknown", "low"),
}
sev = {"info": 0, "low": 5, "medium": 15, "high": 25, "critical": 35}

def score(a):
    f = facts.get(a["id"], {})
    m = a["metrics"]
    ps = m["parse_status"]
    issues = [{"code": code, "category": cat, "severity": severity, "count": f[k],
               "evidence": a["sources"][:1]} for k, (code, cat, severity) in defs.items() if f.get(k)]
    if ps == "failed" and not f.get("unparsed"):
        issues.append(dict(code="parse_gap", category="unknown", severity="low", count=1, evidence=a["sources"][:1]))
    size = f.get("size")
    size_p = None if size is None else 0 if size<=10 else 5 if size<=30 else 10 if size<=50 else 15
    flow = 5 * (bool(f.get("loop") or f.get("cursor")) + bool(f.get("try"))) if f else None
    links = m["fan_in"]+m["fan_out"]
    points = {
        "size": size_p,
        "control": flow,
        "highest_issue": max((sev[i["severity"]] for i in issues), default=0) if f or issues else None,
        "issue_variety": min(10,3*len(issues)) if f or issues else None,
        "dynamic": 10 if f.get("dynamic") else None,
        "behavior_risks": min(10,5*sum(i["category"]=="behavior_risk" for i in issues)) if issues else None,
        "external_or_custom": 10 if f.get("external") else None,
        "fan": 0 if links<5 else 3 if links<=20 else 5,
        "orchestration": min(5,f["orchestration"]) if "orchestration" in f else None,
        "parse": 15 if ps=="failed" else 5 if ps=="partial" else 0,
    }
    value = min(100,sum(v for v in points.values() if v is not None))
    tier = "LOW" if value<20 else "MEDIUM" if value<45 else "HIGH" if value<70 else "VERY_HIGH"
    return dict(asset=a["id"], score=value, tier=tier, factor_points=points, issues=issues,
                unmeasured=["nesting_depth","unsupported construct checks","production usage and workload behavior"] +
                           [k for k,v in points.items() if v is None],
                completeness="provisional observed factors only")

rows=[score(a) for a in A["assets"]]
out={"run_id":A["run_id"],"status":"provisional","assets":rows,"tier_counts":dict(Counter(x["tier"] for x in rows))}
(R/"inventory/_state/gate2-first-pass-scores.json").write_text(json.dumps(out,indent=2,sort_keys=True)+"\n")
print("Scored",len(rows),"assets;",out["tier_counts"])
for r in rows:
    if r["asset"] in {"wwi-oltp:table:sales.orders","wwi-dw:table:fact.sale","wwi-staging:function:stg.ufn_cleanstring",
                      "wwi-dw:view:report.vw_dailysalestrend","wwi-dw:procedure:integration.usp_loadfactsale",
                      "wwi-ssis:package:daily%20etl.dailyetlmain","wwi-ssis:package:wwi_orchestration.master_daily_etl"} or r["tier"]=="VERY_HIGH":
        print(r["asset"],r["tier"],r["score"])
