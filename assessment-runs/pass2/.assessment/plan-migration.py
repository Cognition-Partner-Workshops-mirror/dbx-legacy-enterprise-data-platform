"""Publish a conservative proposal and dependency waves from reconciled E1 evidence."""
from collections import Counter, defaultdict
from datetime import datetime, timezone
import heapq
import json
from pathlib import Path
import re

R = Path(__file__).resolve().parents[1]
now = datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00","Z")
load = lambda p: json.loads((R / "inventory" / p).read_text())
def save(p, doc):
    (R/"inventory"/p).write_text(json.dumps(doc,indent=2,sort_keys=True)+"\n")

a,l,o,q,s = (load(n+".json") for n in ("assets","lineage","orchestration-map","open-questions","verification-spec"))
assets = {row["id"]:row for row in a["assets"]}
scores = {row["asset"]:row for row in load("_state/gate2-first-pass-scores.json")["assets"]}
samples = {row["asset"]:row for row in s["specs"]}
previous_notes = {row["asset"]:row["notes"] for row in load("target-map.json")["mappings"]}
review = "reports/priority-lineage-review.md"
proof = lambda n: {"kind":"file","ref":f"{review}#L{n}","extractor":"manual priority lineage@1"}
deep_ids = {
    "wwi-oltp:procedure:website.changepassword":7,
    "wwi-oltp:procedure:website.activatewebsitelogon":8,
    "wwi-oltp:table:application.people":9,
}
expanded_report = "reports/audit-priority-lineage-review.md"
expanded = {
    review_row.split(" | ")[0]: {"kind":"file","ref":f"{expanded_report}#L{n}","extractor":"manual priority lineage@2"}
    for n, line in enumerate((R/expanded_report).read_text().splitlines(), 1)
    if (review_row := line.removeprefix("| ")).startswith("wwi-")
}
l["edges"] = [e for e in l["edges"] if not (e["from"] in deep_ids and e.get("unresolved_target") == "AS")]
for target in ("wwi-oltp:table:application.people_archive","wwi-oltp:sequence:sequences.personid"):
    assert target in assets, target
    source = "wwi-oltp:table:application.people"
    if not any(e["from"]==source and e["to"]==target and e["type"]=="depends_on" for e in l["edges"]):
        l["edges"].append({"from":source,"to":target,"type":"depends_on","method":"declared","evidence":[proof(9)],"confidence":"high"})
source = "wwi-oltp:table:application.countries"
for target in ("wwi-oltp:table:application.countries_archive","wwi-oltp:sequence:sequences.countryid"):
    assert target in assets
    if not any(e["from"]==source and e["to"]==target and e["type"]=="depends_on" for e in l["edges"]):
        l["edges"].append({"from":source,"to":target,"type":"depends_on","method":"declared",
                           "evidence":[expanded[source]],"confidence":"high"})

ins,outs,unres = defaultdict(set),defaultdict(set),Counter()
forward,reverse,reach_graph = defaultdict(set),defaultdict(set),defaultdict(set)
for edge in l["edges"]:
    fr,to=edge["from"],edge["to"]
    assert fr in assets
    if "unresolved_target" in edge:
        unres[fr]+=1
        continue
    assert to in assets
    if edge["method"]!="inferred":
        ins[to].add(fr)
        outs[fr].add(to)
    if edge["type"]=="contains" or fr==to:
        continue
    if edge["type"] in {"reads","calls","depends_on"}:
        fr,to=to,fr
    forward[fr].add(to)
    reverse[to].add(fr)
    if edge["method"]!="inferred":
        reach_graph[fr].add(to)

def downstream_reach(asset):
    seen={asset}
    queue=[asset]
    for node in queue:
        unseen=reach_graph[node]-seen
        seen.update(unseen)
        queue.extend(unseen)
    return len(seen)-1

def components():
    visited=set()
    order=[]
    def visit(i):
        visited.add(i)
        for nxt in sorted(forward[i]):
            if nxt not in visited:
                visit(nxt)
        order.append(i)
    for i in sorted(assets):
        if i not in visited:
            visit(i)
    groups=[]
    visited.clear()
    for i in reversed(order):
        if i in visited:
            continue
        curr=[]
        todo=[i]
        visited.add(i)
        for node in todo:
            curr.append(node)
            for nxt in sorted(reverse[node]-visited):
                visited.add(nxt)
                todo.append(nxt)
        groups.append(sorted(curr))
    return groups

kinds = {"table":"uc_table","view":"uc_view","external_table":"uc_table","function":"uc_function",
         "procedure":"sql_query","package":"declarative_pipeline","etl_step":"job_task"}
zones={"wwi-oltp":"oltp","wwi-staging":"staging","wwi-dw":"warehouse"}
def safe(s):
    return re.sub(r"[^a-z0-9]+","_",s.lower()).strip("_")

mappings=[]
for id_,row in assets.items():
    p=a["value_provenance"][id_]
    row["metrics"].update(fan_in=len(ins[id_]),fan_out=len(outs[id_]),unresolved_refs=unres[id_])
    if id_ in deep_ids or id_ in expanded:
        row["assessed_depth"]="deep"
        ref=expanded[id_] if id_ in expanded else proof(deep_ids[id_])
        if ref not in row["sources"]:
            row["sources"].append(ref)
    base=scores.get(id_)
    if base:
        points=base["factor_points"].copy()
        links=len(ins[id_])+len(outs[id_])
        points["fan"]=0 if links<5 else 3 if links<=20 else 5
        value=min(100,sum(n for n in points.values() if n is not None))
        tier="LOW" if value<20 else "MEDIUM" if value<45 else "HIGH" if value<70 else "VERY_HIGH"
        row["complexity"]=dict(tier=tier,score=value,issues=base["issues"],
                               drivers=[f"{k}: {v if v is not None else 'unknown'}" for k,v in points.items()] +
                               ["nesting and uninspected implementation risks unknown"])
        p["/complexity"]="INFERRED"
    else:
        tier=None
    kind=row["kind"]
    system=row["system"]
    target=kinds.get(kind,"none")
    target_name=None
    if id_ in deep_ids and kind=="procedure":
        decision,rule,why="Undecided","owner-application-boundary","Owner must confirm where the application authentication workflow will remain; do not port it as analytics SQL."
        target="none"
    elif id_ in deep_ids and kind=="table":
        decision,rule,why="Refactor","agent-sensitive-projection","Design a separately governed analytics projection without authentication fields; temporal behavior and owner review are required."
    elif system in {"wwi-pbi","wwi-ssas"}:
        decision,rule,why="Repoint","R4-consumer","Initial recommendation only if the tool is retained; obtain detached definitions, confirm ownership and reconcile metrics first."
        target="repoint_only"
    elif system=="wwi-agent":
        decision,rule,why="Undecided","owner-scheduler","Confirm scheduler retention and deployment owner; fixture metadata does not establish any job is unused."
        target="none"
    elif target=="none":
        decision,rule,why="Undecided","owner-equivalence","No reviewed standalone target or scope decision; owner must resolve governance, source semantics, or owning asset."
    elif base is None:
        decision,rule,why="Undecided","pack-body-unavailable","Safe fixture presence found but no definition is available for complexity and target design."
        target="none"
    elif tier=="VERY_HIGH" or (tier=="HIGH" and any(x["category"]=="blocker" for x in base["issues"])):
        decision,rule,why="Refactor","R5-refactor","High-risk behavior or blocker found; inspect the original and verify the target pattern before a cutover."
    else:
        decision,rule,why="Migrate","R6-default","Provisional pattern only; establish prerequisites and operation on the deployed definition before migration."
    row["owner"] = row["owner"] or {"wwi-agent":"DBA / orchestration owner","wwi-pbi":"BI custodian","wwi-ssas":"SSAS custodian",
                                      "wwi-ssis":"ETL custodian"}.get(system,"technical owner / SQL custodian")
    rationale=row["rationale"]
    if previous_notes.get(id_):
        suffix=" "+previous_notes[id_]
        while rationale.endswith(suffix):
            rationale=rationale.removesuffix(suffix)
    row.update(disposition=decision,disposition_rule=rule,decided_by="rule" if rule.startswith("R") else "agent",
               rationale=rationale+" "+why,confidence="low" if decision=="Undecided" else "medium")
    p.update({"/disposition":"INFERRED","/disposition_rule":"INFERRED","/decided_by":"FACT",
              "/owner":"INFERRED","/confidence":"INFERRED","/rationale":"INFERRED"})
    if target in ("uc_table","uc_view","uc_function","sql_query"):
        target_name=f"mig_sqlserver_ssis.{zones[system]}_{safe(row['name'].split('.')[0])}.{safe(row['name'].split('.')[-1])}"
    mappings.append(dict(asset=id_,disposition=decision,target_kind=target,target_name=target_name,
                         target_path=None,pattern=target if target!="none" else None,notes=why,confidence=row["confidence"]))

groups = components()
where = {asset:i for i,g in enumerate(groups) for asset in g}
deps = {i:{where[x] for asset in g for x in reverse[asset] if where[x]!=i} for i,g in enumerate(groups)}
consumers = defaultdict(set)
for i,sources in deps.items():
    for j in sources:
        consumers[j].add(i)
in_deg={i:len(s) for i,s in deps.items()}
ready=[(groups[i][0],i) for i,n in in_deg.items() if not n]
heapq.heapify(ready)
waves={}
while ready:
    _,i=heapq.heappop(ready)
    waves[i]=1+max((waves[j] for j in deps[i]),default=0)
    for j in sorted(consumers[i]):
        in_deg[j]-=1
        if not in_deg[j]:
            heapq.heappush(ready,(groups[j][0],j))
assert len(waves)==len(groups)
assert all(where[fr]==where[to] or waves[where[fr]]<waves[where[to]]
           for fr, targets in forward.items() for to in targets)
mapping_by={x["asset"]:x for x in mappings}
domain=lambda id_:assets[id_]["system"]
tagged=[]
singletons=defaultdict(list)
for i,items in enumerate(groups):
    if len(items)==1 and not set(items)&samples.keys():
        singletons[waves[i],domain(items[0])].extend(items)
    else:
        for at in range(0,len(items),20):
            tagged.append((waves[i],items[at:at+20],i if len(items)>1 else None))
for (wave,_),items in sorted(singletons.items()):
    ordered=sorted(items)
    for at in range(0,len(ordered),20):
        tagged.append((wave,ordered[at:at+20],None))
tagged.sort(key=lambda t:(t[0],t[1][0]))
assert len(tagged)<1000
pkg_by={asset:f"WP-{n:03}" for n,(_,items,_) in enumerate(tagged,1) for asset in items}
declarations=[json.loads(line) for line in (R/"exports/source/declarations.jsonl").read_text().splitlines()]
packages=[]
for n,(wave,items,cycle) in enumerate(tagged,1):
    pid=f"WP-{n:03}"
    local_dependencies={pkg_by[x] for asset in items for x in reverse[asset] if where[x]!=where[asset]}
    owner_roles=sorted({assets[x]["owner"] for x in items})
    sample_assets=sorted(set(items)&samples.keys())
    inputs=set()
    for ident in items:
        asset=assets[ident]
        asset["wave"]=wave
        asset["work_package"]=pid
        a["value_provenance"][ident].update({"/wave":"INFERRED","/work_package":"INFERRED"})
        for evidence in asset["sources"]:
            ref=evidence["ref"]
            if ref.startswith("exports/source/declarations.jsonl#L"):
                inputs.add(declarations[int(ref.split("#L")[1])-1]["path"])
            else:
                inputs.add(ref.split("#")[0])
    risks=["Uncalibrated effort: zero P50/P90 and the tier_defaults basis are schema placeholders. No tier defaults or estimates were applied.",
           "Proposal only. Gate 2 does not authorize work outside its sample scope. Owner: "+", ".join(owner_roles)+"."]
    if len(items)<5:
        risks.append("Small package preserves structural prerequisites or the bounded sample scope.")
    if cycle is not None:
        risks.append(f"Shared cutover C-{cycle:03}: {len(groups[cycle])} linked assets require a joint readiness decision; provisional cycle, not a runnable order.")
    if any(unres[x] for x in items):
        risks.append("Unresolved dependencies require owner confirmation; see published lineage and Q-005.")
    if any(assets[x]["disposition"]=="Undecided" for x in items):
        risks.append("Hold unresolved dispositions until the accountable owner confirms scope, equivalence or missing evidence.")
    packages.append(dict(id=pid,wave=wave,title=f"Wave {wave}: {', '.join(sorted({domain(x) for x in items}))}",
                         domain=domain(items[0]),assets=items,inputs=sorted(inputs),
                         target_paths=sorted({mapping_by[x]["target_name"] for x in items if mapping_by[x]["target_name"]}),
                         depends_on=sorted(local_dependencies),
                         acceptance_criteria=["Verify upstream readiness and source lineage; review unresolved references.",
                                              "Obtain owner sign-off; validate scope, data safety and business results before cutover."],
                         verification_refs=["inventory/verification-spec.json#"+x for x in sample_assets],
                         effort=dict(acu_p50=0,acu_p90=0,basis="tier_defaults"),risks=risks,is_sample=bool(sample_assets)))
by_pkg={p["id"]:p for p in packages}
assert all(by_pkg[p]["wave"]<x["wave"] for x in packages for p in x["depends_on"])

scc=[{"cutover":f"C-{i:03}","members":items,"packages":sorted({pkg_by[x] for x in items})}
     for i,items in enumerate(groups) if len(items)>1]
audit={"scope":"draft planning only","cycles":scc,"resolved_inferred_edges_ordered":sum(
           e["method"]=="inferred" and "unresolved_target" not in e and e["type"]!="contains" for e in l["edges"]),
       "deeper_review":[{"asset":i,"evidence":ref} for i,ref in
                        {**{i:proof(n) for i,n in deep_ids.items()},**expanded}.items()],
       "downstream_reach":[{"asset":i,"reach":n} for i,n in
                           sorted(((i,downstream_reach(i)) for i in assets),key=lambda x:(-x[1],x[0]))],
       "needs_owner_review":True,"review_pending":{"high_very_high":sum(x.get("complexity",{}).get("tier") in ("HIGH","VERY_HIGH") for x in assets.values()),
                                                   "default_sampling":"Partial; no deep review on the full default-migration spot-check requirement."}}
for job in o["jobs"]:
    suffix=" Target scheduler remains undecided pending owner confirmation."
    while job["notes"].endswith(suffix):
        job["notes"]=job["notes"].removesuffix(suffix)
    job["notes"]+=suffix
for question in q["questions"]:
    if question["id"]=="Q-005":
        question["assumption"]=(f"Prioritize {sum(unres.values()):,} remaining unresolved records. "
                                "Local references, parser tokens and engine utilities are classified separately; no external access.")
for doc in a,l,o,q:
    doc["generated_at"]=now
env=dict(schema_version="0.1",run_id=a["run_id"],generated_at=now,generator=a["generator"],provisional=True)
for name,doc in (("assets",a),("lineage",l),("orchestration-map",o),("open-questions",q),
                 ("target-map",{**env,"naming_convention":"Design only: mig_sqlserver_ssis.<system_zone>_<legacy_schema>.<safe_object>. No write authorization.",
                                "mappings":mappings}),
                 ("work-packages",{**env,"packages":packages}),("_state/planning-evidence",audit)):
    save(name+".json",doc)
print(f"Draft: {len(mappings)} dispositions; {len(packages)} packages in {max(waves.values())} waves; "
      f"{len(scc)} shared cutovers; {len(samples)} sample picks linked. No retirement proposed.")
