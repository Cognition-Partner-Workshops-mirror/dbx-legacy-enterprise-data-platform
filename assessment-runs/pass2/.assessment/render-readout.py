"""Render E1 human reports from published inventory and the checked run ledgers."""
from collections import Counter
import json
from pathlib import Path

R=Path(__file__).resolve().parents[1]
P=R/"reports"
def read(path):
    return json.loads((R/path).read_text())
A,L,T,W,V,O,Q=(read(f"inventory/{n}.json") for n in (
    "assets","lineage","target-map","work-packages","verification-spec","orchestration-map","open-questions"))
state=read("inventory/_state/run.json")
recheck=state["gate2_handoff"]["audit_recheck"]
open_findings=", ".join(recheck["open_findings"])
recon=read("inventory/_state/prod-pack-reconciliation.json")
planning=read("inventory/_state/planning-evidence.json")
desk=read("inventory/_state/disposition-desk-check.json")
evidence=read("reports/sample-evidence.json")
classification=read("inventory/_state/lineage-classifications.json")["counts"]
assets=A["assets"]
questions=Q["questions"]
packages=W["packages"]
by_map={r["asset"]:r for r in T["mappings"]}
by_sample={r["asset"]:r for r in V["specs"]}
revisions=state["input_revisions"]
header=f"Run: {A['run_id']} · "+" · ".join(f"{label}: {revisions[k]['commit']}"
    for label,k in (("Legacy","legacy"),("Target context","target"),("Plugin","plugin")))
systems=dict(sorted(Counter(x["system"] for x in assets).items()))
total=len(assets)
edges=L["edges"]
unknown=sum("unresolved_target" in e for e in edges)
coverage=A["coverage"]
known=sum(len(v) for k,v in coverage.items() if k!="prod_objects")
result=Counter(x["result"] for x in evidence["samples"])
dispositions=Counter(x["disposition"] for x in assets)

def write(path, title, body):
    (P/path).write_text(f"# {title}\n\n{header}\n\n{body.strip()}\n")
def table(headers, rows):
    esc=lambda x:str(x if x is not None else "—").replace("|","\\|").replace("\n"," ")
    return "\n".join("| "+" | ".join(map(esc,row))+" |" for row in [headers,["---"]*len(headers),*rows])

overview=f"""
## Decision summary

Inventory covers WideWorldImporters SQL Server (operational, staging and warehouse), SQL Agent scheduling, SSIS data integration, an SSAS multidimensional model, and Power BI reports. No Oracle assessment was performed. {total:,} assets and {len(edges):,} lineage records are published; {unknown:,} references remain unresolved. The [classification register](../inventory/_state/lineage-classifications.json) records {classification['system_or_utility']:,} system or utility references, {classification['local_relation_or_cursor']:,} local relations or cursors and {classification['parser_token_or_builtin']:,} parser tokens or built-ins separately from migration dependencies.

The DBA-designated **production fixture** confirmed {known:,} asset identities under the recipe's metadata scope. Real estate-wide production totals and use are **unknown**. No asset is proposed for retirement. The calendar-close job is present in the fixture, but its header-only history cannot show whether it was unused. The DBA confirmed the staging fixture alias; detached BI models, service histories and observed normalized workload remain missing.

**Recommended first step:** validate the source-to-report dependencies and select a supported slice before setting a cutover date. The existing target design identifies Daily Sales, but current workload evidence cannot rank it by use. Keep application authentication in its existing trust boundary pending an owner decision, and require DBA and BI owners to confirm release conditions. [Draft waves](migration-plan.md) reflect structural dependencies, not an approved production migration.

**Sample verification:** {result['pass']} of {len(evidence['samples'])} bounded fixture checks passed. They compare two inline implementations, not the deployed legacy objects. The deployed string function returned a permission error; the deployed daily view cannot accept the identical VALUES input. S-04 failed the exact rolling-average comparison. No real-data comparison, performance test or live workload run was performed. See [sample results](sample-results.md).

**Independent audit:** The [original audit](audit-findings.md) did not pass; the [bounded recheck](audit-recheck.md) of `{recheck['candidate'][:7]}` returned **PASS (conditional)**. Open findings: {open_findings}.

## Inventory details

{table(["System","Inventory assets"],list(systems.items()))}

{table(["Coverage group","Count"],[(k,len(v)) for k,v in coverage.items() if k!="prod_objects"]+[("Estate-wide denominator",coverage["prod_objects"])])}

[Coverage criteria](coverage-criteria.md) explain why catalog-only objects can meet the agreed first-pass checks without a deep definition review.

The pack includes {sum(v['accepted_catalog_objects'] for v in recon['catalog'].values())} SQL catalog objects, of which {sum(v['local_catalog_matches'] for v in recon['catalog'].values())} match local catalog identities. Schema and Agent metadata is counted separately. The manifest's aggregate identity-match claim was not used; the comparison is derived from the rows. Of comparable stored module hashes, {recon['drift_counts'].get('none',0)} agree and {recon['drift_counts'].get('definition_differs',0)} differs; null or incomparable digests are unresolved, not matches. [Comparison](../inventory/_state/prod-pack-reconciliation.json).

Published evidence: [assets](../inventory/assets.json), [edges](../inventory/lineage.json), [jobs](../inventory/orchestration-map.json), [open questions](open-questions.md), and [DBA manifest](../exports/prod-pack/manifest.json). The export under `exports/source/unresolved.jsonl` is the historical first-pass record; the updated migration unresolved scope is in the current lineage.
"""
write("estate-overview.md","Estate overview",overview)

waves=Counter(w["wave"] for w in packages)
plan=f"""
## Recommendation

The published proposals are defaults for owner review, not approved implementations. Present no retirement: the pack has {recon['gaps']} declared gaps, no observed usage, and incomplete dependency evidence. Prioritize the [open questions](open-questions.md) on deployed coverage, dynamic paths, and workload capture. The application identity boundary and calendar-sensitive scheduling must be confirmed separately.

{table(["Disposition","Assets"],sorted(dispositions.items()))}

The [target map](../inventory/target-map.json) uses proposed paths in the read-only migration catalog as design names. All Databricks sample queries used the approved sandbox route and created no persistent objects. No migration write is authorized. Prefer review of the bounded Daily Sales slice after structural prerequisites are confirmed; its usage and release order are not proven.

## Dependency waves and packages

{table(["Wave","Packages","Readiness"],[(w,n,"Confirm prerequisites before implementation") for w,n in sorted(waves.items())])}

Use the [full work package list](../inventory/work-packages.json) for asset membership, target names, prerequisite packages, check references and acceptance criteria. The graph includes {planning['resolved_inferred_edges_ordered']} resolved inferred ordering edges, excluded from measured fan and reach per the lineage skill. Shared cutovers ({len(planning['cycles'])}) are grouped in the [cycle register](../inventory/_state/planning-evidence.json). Cycles too large for the 20-asset schema limit share one wave and cutover identifier across multiple packages. Their order is not a runnable schedule. Unresolved links and undecided dispositions are holds, not implicit waivers. Less than five assets is intentional for samples, cutover groups and small dependency layers.

P50/P90 values are **uncalibrated schema placeholders**, not zero-effort estimates. The required enum `tier_defaults` is also a placeholder; no tier defaults were applied. Synthetic samples do not measure full conversions, production data movement, warehouse sizing, customer testing, or owner coordination. Do not aggregate placeholders. Re-estimate from separately measured conversions after owners approve scope and input coverage.
"""
write("migration-plan.md","Migration plan (provisional)",plan)

rows=[]
for q in questions:
    rows.append((q["id"],q["question"],q["status"],q["assumption"],q["owner"],q["blocking"],", ".join(q["affects"]),
                 q.get("answer"),q.get("answered_at"),q.get("answered_by")))
write("open-questions.md","Open questions",table(
    ["ID","Question","Status","Current assumption","Owner","Blocks","Affected records","Answer","UTC","Answered by"],rows))

for system in systems:
    members=[a for a in assets if a["system"]==system]
    ids={a["id"] for a in members}
    outbound=[e for e in edges if e["from"] in ids]
    body=f"""
{len(members)} published assets; {sum(a['presence']['prod'] is True for a in members)} confirmed in DBA fixture scope;
{len(outbound)} outgoing lineage records, including {sum('unresolved_target' in e for e in outbound)} unresolved.
Links: [lineage](../../inventory/lineage.json), [open questions](../open-questions.md) and [work packages](../../inventory/work-packages.json).

"""+table(["Asset ID","Depth","First evidence","Disposition","Package","Verification","Owner"],
    [(a["id"],a["assessed_depth"],a["sources"][0]["ref"],by_map[a["id"]]["disposition"],a["work_package"],
      by_sample[a["id"]]["result"]["status"] if a["id"] in by_sample else "—",a["owner"]) for a in members])
    write("domains/"+system+".md",system+" inventory appendix",body)

sample_rows=[]
for sample in evidence["samples"]:
    note={"S-01":"NUL diagnostic is not asserted as portable; comparable whitespace, sentinel and case cases are separate.",
          "S-02":"Projection only; no identity generation, FK enforcement or customer fields.",
          "S-03":"A tie is detected and excluded; no winner on tied versions is asserted.",
          "S-04":"Exact six-decimal window check exposes a decimal difference; not the full report/business metric."}[sample["id"]]
    status=sample["result"]
    if sample.get("errors"):
        note += " Execution limits: "+", ".join(f"{k}: {v}" for k,v in sample["errors"].items())+"."
    elif status=="fail":
        note += " Differing checks: "+", ".join(k for k,v in sample["checks"].items() if not v)+"."
    sample_rows.append((sample["id"],sample["asset"],status,note))
write("sample-results.md","Synthetic fixture sample results",
      table(["Sample","Source asset","Result","Boundary"],sample_rows)+
      "\n\nProof: [aggregate-only receipts](sample-evidence.json), [SQL templates](sample-sql/), and [verification spec](../inventory/verification-spec.json). "
      "No production queries or real rows were compared. No persistent sample objects were created. These outcomes do not establish migration readiness. "
      "[Execution history and deployed-object limits](sample-execution-history.md).")

depth=Counter(x["assessed_depth"] for x in assets)
write("run-summary.md","Run and evaluation summary",f"""
- Assessment budget: {state['budget']['used_acu']:.2f} of {state['budget']['run_acu']} ACUs metered through Devin session API snapshots. The assessment snapshot timestamp is stale; the child snapshot includes both audit rounds and is counted once. See [timings, source snapshots and exceptions](../.assessment/05_progress.md).
- Gates: [Gate 1](../.assessment/gate1-approval.md) and [Gate 2](../.assessment/gate2-approval.md). Evidence: [manifest](../exports/prod-pack/manifest.json), [production reconciliation](../inventory/_state/prod-pack-reconciliation.json), and [priority review](priority-lineage-review.md).
- Validation: [pinned validator receipt](validator-receipt.md). The legacy static check is a [known issue](dba-pack-intake.md), unchanged by owner direction.
- Depth counts: {dict(sorted(depth.items()))}. The operator's [decision desk check](../inventory/_state/disposition-desk-check.json) screened {len(desk['highest_tiers'])} HIGH/VERY_HIGH rows, {len(desk['reviewed_non_rule_or_refactor'])} non-rule/refactor rows and {len(desk['default_spot_checked'])}/{desk['default_pool']} deterministic default proposals for evidence, owner and ordering. It did not reread all of their original sources end to end; do not promote the draft to a cutover plan.
- Benchmark recall and precision are **not run**: the independent reference set was not supplied to the assessment operator. The priority review is an evidence trace on a small source slice, not an estate-wide lineage accuracy estimate.
- Independent audit: the [original audit](audit-findings.md) **did not pass** on `9a5d5ae`. After [remediation](audit-remediation.md), the same independent reviewer returned **PASS (conditional)** on the [bounded recheck](audit-recheck.md) of `{recheck['candidate'][:7]}`. All High and Medium findings were verified fixed or, for F-06, disclosed with a blocker. No regressions were found. Open findings: {open_findings}.
""")
print(f"Rendered overview, plan, questions, {len(systems)} domain appendices, sample results and run summary.")
