"""Finalize bounded lineage depth, disposition and dependency-ordered work packages."""
import hashlib
import json
from collections import Counter, defaultdict, deque
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
INV = ROOT / "inventory"
def read(name):
    return json.loads((INV / f"{name}.json").read_text())
def write(name, doc):
    (INV / f"{name}.json").write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")

doc, lineage, target, work, orch, questions = map(read, ("assets","lineage","target-map","work-packages","orchestration-map","open-questions"))
a={x["id"]:x for x in doc["assets"]}
prov=doc["value_provenance"]
rows={(e["from"],e["to"],e["type"],e["method"]):e for e in lineage["edges"]}
maps={x["asset"]:x for x in target["mappings"]}
utc=datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00","Z")
path="evidence/discovery/depth.md"
dhash=hashlib.sha256((ROOT/path).read_bytes()).hexdigest()
oltp="sql-wwi-oltp:"
dw="sql-wwi-dw:"
stg="sql-wwi-staging:"
customer=oltp+"procedure:integration.getcustomerupdates"
stock=dw+"procedure:integration.usp_loadfactstockholding"

truth={
    dw+"view:report.vw_dailysalestrend":{
        dw+"table:aggregate.daily%20sales%20summary",dw+"table:dimension.sales%20territory",dw+"table:dimension.sales%20channel"},
    stg+"view:stg.vw_orderlinereadyforfact":{
        stg+"table:work.orderlineenriched",stg+"table:stg.orderline",stg+"table:stg.order"},
}
observed={k:{e["to"] for e in rows.values() if e["from"]==k and e["type"]=="reads" and
             e["method"] in {"declared","parsed"} and not e.get("unresolved_target")} for k in truth}
handcheck={k:dict(found=len(observed[k]&v), expected=len(v), emitted=len(observed[k]),
                  missing=sorted(v-observed[k]), extras=sorted(observed[k]-v)) for k,v in truth.items()}

def note(line):
    return dict(kind="file",ref=f"{path}#L{line}",checksum=dhash,extractor="agent-authored:depth-review@1")
def edge(start,end,relation,line):
    assert start in a and end in a
    k=start,end,relation,"declared"
    row=rows.setdefault(k,dict(**{"from":start,"to":end},type=relation,method="declared",
                                evidence=[],confidence="medium",cross_system=a[start]["system"]!=a[end]["system"]))
    if note(line) not in row["evidence"]:
        row["evidence"].append(note(line))

for name in ("sales.buyinggroups","sales.buyinggroups_archive","sales.customers","sales.customers_archive",
             "sales.customercategories","sales.customercategories_archive","application.people"):
    edge(customer,oltp+"table:"+name,"reads",3)
for kind,names in [("reads",("dimension.stock%20item","dimension.warehouse%20site")),
                   ("writes",("fact.stock%20holding",)),
                   ("calls",("etl.usp_logpackagestart","etl.usp_logpackageend","etl.usp_logerror","etl.usp_logrowcount"))]:
    for name in names:
        edge(stock,dw+("procedure:" if kind=="calls" else "table:")+name,kind,4)
for name in ("stg.StockPosition binding in DW connection","Fact.Stock Holding Switch runtime lifecycle"):
    token=hashlib.sha256((stock+name).encode()).hexdigest()[:20]
    placeholder=dw+"other:unresolved."+token
    rows[stock,placeholder,"depends_on","inferred"]=dict(**{"from":stock,"to":placeholder},type="depends_on",
        method="inferred",evidence=[note(4)],confidence="low",unresolved_target=name)
for k,line in [(customer,3),(stock,4)]:
    a[k]["assessed_depth"]="deep"
    if note(line) not in a[k]["sources"]:
        a[k]["sources"].append(note(line))
    prov[k]["/assessed_depth"]="INFERRED"

unresolved=defaultdict(set)
prereqs=defaultdict(set)
fan_in,fan_out=defaultdict(set),defaultdict(set)
for r in rows.values():
    x,y=r["from"],r["to"]
    if r.get("unresolved_target"):
        unresolved[x].add(y)
    elif r["method"]!="inferred" and r["type"]!="contains":
        fan_in[y].add(x); fan_out[x].add(y)
        if r["type"] in {"writes","schedules","feeds"}:
            x,y=y,x
        if x!=y:
            prereqs[x].add(y)
for k in a:
    m=a[k]["metrics"]
    m.update(fan_in=len(fan_in[k]),fan_out=len(fan_out[k]),unresolved_refs=len(unresolved[k]))
    prov[k].update({"/metrics/fan_in":"FACT","/metrics/fan_out":"FACT","/metrics/unresolved_refs":"FACT"})
    comp=a[k].get("complexity")
    if comp:
        reach=m["fan_in"]+m["fan_out"]
        points=0 if reach<5 else 3 if reach<=20 else 5
        for i,driver in enumerate(comp["drivers"]):
            if driver.startswith("unique resolved fan in/out: "):
                comp["score"]=min(100,comp["score"]-int(driver.rsplit(" ",1)[1])+points)
                comp["drivers"][i]=f"unique resolved fan in/out: {points}"
                points=comp["score"]
                comp["tier"]="LOW" if points<20 else "MEDIUM" if points<45 else "HIGH" if points<70 else "VERY_HIGH"
                break

revisit={
 "Q-006":("Can the owner provide safe definition or bindings for the unresolved production-only objects and the StockPosition source?","Hold production-only work and unverified upstream readiness.",[stock,*doc["coverage"]["unreachable"]]),
 "Q-007":("Can the owner verify the report/model bindings and deployed Agent invocation targets before cutover?","Keep BI and deployed Agent cutover on hold.",[k for k in a if a[k]["kind"] in {"report","semantic_model"} or a[k]["kind"]=="etl_job" and a[k]["presence"]["prod"]]),
 "Q-008":("Can the owner supply complete observed workload coverage, calibrated effort rates and vetted sample transport before implementation?","No retirements, rates not calibrated, and no real-row parity claim.",[s["asset"] for s in read("verification-spec")["specs"]]),
}
questions["questions"]=[q for q in questions["questions"] if q["id"] not in revisit]
questions["questions"] += [dict(id=k,question=x,assumption=y,owner="technical owner",status="open",blocking="disposition",
                               affects=z,raised_at=utc) for k,(x,y,z) in revisit.items()]

held=set(doc["coverage"]["unreachable"])
ready=set()
for k,v in a.items():
    presence=v["presence"]["prod"]; kind=v["kind"]; c=v.get("complexity",{})
    tier=c.get("tier","LOW")
    reasons=[]
    if kind in {"report","semantic_model"}:
        disposition,rule="Repoint","R4-consumer"
        reasons.append("Candidate repoint in existing tool only; bindings and usage not established.")
    elif presence is not True or k in held:
        disposition,rule="Undecided","hold-evidence"
        reasons.append("Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement.")
    elif tier=="VERY_HIGH" or tier=="HIGH" and any(i["category"]=="blocker" for i in c["issues"]) or k==customer:
        disposition,rule="Refactor","R5-refactor"
        reasons.append("High risk or temporal row-by-row procedure; set-oriented refactor for owner review.")
    else:
        disposition,rule="Migrate","R6-default"
        reasons.append("Confirmed fixture deployment; provisional migration candidate, usage not known.")
    if kind=="etl_job" and presence:
        disposition,rule="Undecided","hold-invocation"
        reasons=["Deployed fixture job seen, but invocation target and retained operational history not verified."]
    v.update(disposition=disposition,disposition_rule=rule,decided_by="agent" if k==customer or rule.startswith("hold") else "rule",
             owner="technical owner",confidence="medium",rationale=" ".join(reasons))
    v["open_questions"]=sorted(set(v.get("open_questions",[]))|({"Q-006"} if k in held or k==stock else set())|
                               ({"Q-007"} if kind in {"report","semantic_model","etl_job"} else set())|{"Q-008"})
    prov[k].update({"/owner":"FACT","/disposition":"INFERRED","/disposition_rule":"INFERRED","/decided_by":"FACT",
                    "/confidence":"INFERRED","/rationale":"INFERRED","/open_questions":"FACT"})
    item=maps[k]
    item.update(disposition=disposition,confidence="medium")
    if not item.get("target_name"):
        item["notes"]=v["rationale"]+" Owner-confirmed role; target namespace/path not authorized for deployment."
    if disposition=="Undecided":
        item["target_kind"]="none"
    if presence is True and disposition in {"Migrate","Refactor"}:
        ready.add(k)
for j in orch["jobs"]:
    j["proposed_target"]="undecided"

# Condense SCCs before sorting. A component with multiple packages is a joint cut,
# not a claim that cyclic prerequisites can be satisfied by running one shard first.
forward={k:sorted(prereqs[k]&ready) for k in sorted(ready)}
back=defaultdict(list)
for x,ys in forward.items():
    for y in ys:
        back[y].append(x)
seen=set()
finished=[]
for root in forward:
    if root in seen:
        continue
    seen.add(root)
    stack=[(root,iter(forward[root]))]
    while stack:
        node,it=stack[-1]
        y=next(it,None)
        if y is None:
            finished.append(node)
            stack.pop()
        elif y not in seen:
            seen.add(y)
            stack.append((y,iter(forward[y])))
components=[]
component={}
for root in reversed(finished):
    if root in component:
        continue
    idx=len(components); stack=[root]; component[root]=idx; current=[]
    while stack:
        node=stack.pop(); current.append(node)
        for y in back[node]:
            if y not in component:
                component[y]=idx; stack.append(y)
    components.append(sorted(current))
deps={i:{component[y] for x in group for y in forward[x] if component[y]!=i} for i,group in enumerate(components)}
ordered=deque(sorted(i for i in deps if not deps[i]))
remaining={i:len(v) for i,v in deps.items()}
followers=defaultdict(list)
for i,ds in deps.items():
    for d in sorted(ds):
        followers[d].append(i)
rank={}
while ordered:
    i=ordered.popleft()
    rank[i]=max((rank[d]+1 for d in deps[i]),default=2)
    for j in followers[i]:
        remaining[j]-=1
        if not remaining[j]:
            ordered.append(j)
assert len(rank)==len(components)
batches=defaultdict(list)
for i,group in enumerate(components):
    domain=a[group[0]]["system"] if len({a[k]["system"] for k in group})==1 else "cross-system"
    batches[rank[i],domain,i if len(group)>1 else -1].extend(group)
packages=[p for p in work["packages"] if p["is_sample"]]
primary={}
groups={}
for (wave,domain,cycle),group in sorted(batches.items()):
    for offset in range(0,len(group),20):
        members=sorted(group[offset:offset+20])
        ident=f"WP-{len(packages)+1:03}"
        group_doc=dict(id=ident,wave=wave,title=f"Wave {wave} {domain} batch",domain=domain,assets=members,
            inputs=sorted({a[k]["sources"][0]["ref"].split("#")[0] for k in members}),
            target_paths=[],depends_on=[],acceptance_criteria=[
            "Technical owner confirms definition, canonical identities, completeness and unresolved prerequisites.",
            "Reverify dependent order, behavior, safe parity and approved deployment/rollback path before authorizing a cut."],
            effort=dict(acu_p50=0,acu_p90=0,basis="tier_defaults"),
            risks=["Schema zero only: no approved rate or calibrated full parity. This is planning, not a deployment approval."],is_sample=False)
        if cycle!=-1:
            group_doc["risks"].append(f"Joint cut SCC-{cycle+1}: {len(components[cycle])} mutually dependent assets; coordinate all shards, never deploy in shard order alone.")
        groups[ident]=group_doc
        packages.append(group_doc)
        for k in members:
            primary[k]=ident
for p in groups.values():
    own=p["id"]
    needs={primary[y] for x in p["assets"] for y in forward[x] if component[x]!=component[y] and primary[y]!=own}
    external={y for x in p["assets"] for y in prereqs[x] if y not in ready}
    p["depends_on"]=sorted(needs|external)
    if external or any(unresolved[x] for x in p["assets"]):
        p["risks"].append("Unplanned prerequisites and unresolved dependencies are readiness holds, not satisfied by this wave.")
    for k in p["assets"]:
        a[k]["wave"]=p["wave"]
        if not a[k].get("work_package") or a[k]["work_package"] in groups:
            a[k]["work_package"]=own
        prov[k].update({"/wave":"INFERRED","/work_package":"FACT"})
work["packages"]=packages
lineage["edges"]=[rows[k] for k in sorted(rows)]
for name,obj in [("assets",doc),("lineage",lineage),("target-map",target),("work-packages",work),("orchestration-map",orch),("open-questions",questions)]:
    obj["generated_at"]=utc
    write(name,obj)
info=dict(deep=[customer,stock],handcheck=handcheck,unresolved_edges=sum(bool(r.get("unresolved_target")) for r in rows.values()),
          edges=len(rows),ordered_assets=len(ready),full_packages=len(groups),cyclic_components=sum(len(x)>1 for x in components),
          waves=sorted(set(rank.values())),dispositions=Counter(x["disposition"] for x in a.values()),
          method="Dependency directions translated from supported edges; missing and inferred edges do not create readiness.")
(ROOT/"evidence/discovery/final-analysis.json").write_text(json.dumps(info,indent=2)+"\n")
print(f"Depth and waves: {len(rows)} edges; {info['unresolved_edges']} unresolved; "
      f"{len(ready)} ordered assets, {len(groups)} packages, {info['cyclic_components']} joint cut components.")
print("Hand-check comparable source read relations: " + ", ".join(f"{x['found']} matched / {x['expected']} expected / {x['emitted']} emitted" for x in handcheck.values()))
