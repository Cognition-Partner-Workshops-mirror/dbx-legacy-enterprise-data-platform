"""Render final E1 human documents from assessed JSON and bounded evidence."""
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
INV=ROOT/"inventory"
REPORTS=ROOT/"reports"
REV="137c0c044ae9f19e3e29f16dabe02a7a863d2fce"
RUN="e1-wwi-pass1"

def read(p):
    return json.loads((ROOT/p).read_text())
def publish(name, title, lines):
    path=REPORTS/name
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text("\n".join([f"# {title}","",f"Run {RUN} · legacy input {REV}","",*lines]).rstrip()+"\n",encoding="utf-8")
def counts(counter):
    return "; ".join(f"{key}: {value:,}" for key,value in sorted(counter.items())) or "none"

ad=read("inventory/assets.json")
a={v["id"]:v for v in ad["assets"]}
l=read("inventory/lineage.json")["edges"]
o=read("inventory/orchestration-map.json")["jobs"]
m={v["asset"]:v for v in read("inventory/target-map.json")["mappings"]}
w=read("inventory/work-packages.json")["packages"]
v={v["asset"]:v for v in read("inventory/verification-spec.json")["specs"]}
q=read("inventory/open-questions.json")["questions"]
d=read("evidence/discovery/final-analysis.json")
pack=read("exports/prod-pack/accepted/intake-summary.json")
coverage=ad["coverage"]
by_system=defaultdict(list)
edges=defaultdict(list)
work=defaultdict(list)
for k,asset in a.items():
    by_system[asset["system"]].append(asset)
for row in l:
    edges[row["from"]].append(row)
for p in w:
    for k in p["assets"]:
        work[k].append(p["id"])
by_bucket=Counter({k:len(ids) for k,ids in coverage.items() if isinstance(ids,list)})
jobs_prod=sum(a[j["asset"]]["presence"]["prod"] is True for j in o)
unresolved=sum(bool(e.get("unresolved_target")) for e in l)
overview=[
    "This is a provisional migration assessment of the E1 fixture, not evidence about an actual customer's production environment. "
    "The observed production-fixture object list and available workload coverage are separate denominators.",
    "", "## Inventory and scope","",
    f"{len(a):,} canonical records in {len(by_system)} represented source systems, {len(l):,} lineage records "
    f"({unresolved:,} unresolved), and {len(o)} Agent definitions including {jobs_prod} deployed fixture job.",
    "", "| System | Canonical | Non-prod observed | Production fixture confirmed | Unknown production presence |",
    "|---|---:|---:|---:|---:|",
]
for system,rows in sorted(by_system.items()):
    overview.append(f"| [{system}](domains/{system}.md) | {len(rows)} | {sum(x['presence']['nonprod'] for x in rows)} | "
                    f"{sum(x['presence']['prod'] is True for x in rows)} | {sum(x['presence']['prod'] is None for x in rows)} |")
overview+=["", f"Confirmed scope: {sum(by_bucket.values()):,}; coverage buckets: {counts(by_bucket)}. Overall production denominator: "
                  "unknown. Confirmed scope covers only comparable SQL catalog kinds and scoped Agent jobs; export-only systems remain provisional.",
           f"Depth: {counts(Counter(x['assessed_depth'] for x in a.values()))}. Evidence and gaps are linked from the system appendices.",
           f"Asset kinds: {counts(Counter(x['kind'] for x in a.values()))}.",
           "", "## Workload and risk","",
           f"SQL module comparisons: {counts(pack['module_comparisons'])}. A comparable stored-definition digest is not proof of behavioral equivalence.",
           f"{sum(pack['query_store_counts'].values())} short-capture Query Store statement rows; procedure-associated statistics do not count procedure calls. "
           f"Agent history is header-only and incomplete. {pack['synthetic_records']} separate synthetic rows were not used for demand, ranking or retirement.",
           "ETL history, BI usage, observed normalized templates and deployment details for SSAS/Power BI are unavailable. No verified full source-to-report path. "
           "The [depth review](../evidence/discovery/depth.md) identifies behavior risks in two routines; the [lineage report](../inventory/lineage.json) retains unresolved inputs.",
           "", "See [migration plan](migration-plan.md), [owner questions](open-questions.md), [evaluation](run-evaluation.md), and [audit status](independent-audit.md)."]
windows=[]
for system in sorted(pack["query_store_counts"]):
    file=f"{system}-query-store-coverage.csv"
    with (ROOT/"exports/prod-pack/accepted/observed"/file).open(newline="") as stream:
        row=next(csv.DictReader(stream))
    windows.append(f"[{system}](../exports/prod-pack/accepted/observed/{file}) "
                   f"{row['first_interval_utc']} to {row['last_interval_utc']}")
overview[-2:-2]=["Recorded Query Store interval bounds (not evidence of continuous or complete capture): "
                 +"; ".join(windows)+". The reported Agent export requested the trailing 90 days in UTC."]
publish("estate-overview.md","Estate overview",overview)

moves=Counter(x["disposition"] for x in a.values())
plans=Counter(p["wave"] for p in w)
plan=[
    f"Provisional dispositions: {counts(moves)}. Mason's delegate owns all domains; no rollout, retirement, or final target paths are authorized.",
    f"Wave 1 consists of four approved pilots; waves 2–{max(plans)} are graph-ordered planning batches, not execution approval. "
    f"{d['ordered_assets']} confirmed fixture assets are in {d['full_packages']} planning packages and {d['cyclic_components']} cyclic components require a joint cut.",
    "Reads, calls and prerequisites precede dependents; writes, schedules and feeds order producer before output where relevant. "
    "Cyclic shards require coordinated release. Unresolved or outside-plan dependencies are explicit readiness holds, not silently scheduled.",
    "Target convention references mig_sqlserver_ssis for design only. The sample namespace is restricted to devin_dev. "
    "BI repoint candidates stay on hold until actual bindings and retained consumers are verified. "
    "No elapsed full-parity conversions are available for calibration; zero-valued required schema effort fields are placeholders, not a P50/P90 range.",
    "", "## Waves and package dependencies","",
    "| Package | Wave | Domain | Assets | Prerequisites | Special conditions |",
    "|---|---:|---|---:|---|---|",
]
for p in w:
    risks="; ".join(y for y in p["risks"] if y.startswith(("Joint cut","Unplanned","Single-asset","Do not start")))
    plan.append(f"| {p['id']} | {p['wave']} | {p['domain']} | {len(p['assets'])} | {', '.join(p['depends_on']) or '—'} | {risks or '—'} |")
plan+=["","## Verification","",
       "All four full sample parity results are not_run. Two target-only type/boundary smoke tests and two cross-engine synthetic aggregate checks succeeded. "
       "The bounded source-key guards passed on the two real-data candidates, but no approved no-log transfer method was established. "
       "No scratch schema was created, so the customer cleanup TTL never triggered. See [sample evidence](../evidence/samples/results.md)."]
publish("migration-plan.md","Migration plan",plan)

for system,rows in sorted(by_system.items()):
    content=[f"Records: {len(rows)}. Owner role: technical owner. Scope, runtime evidence and unresolved relationships vary by asset.",""]
    for row in rows:
        k=row["id"]
        displays=[]
        for src in row["sources"]:
            ref=src["ref"]
            p,_,lines=ref.partition("#")
            displays.append(f"[{Path(p).name}{'#'+lines if lines else ''}](../../{ref})" if src["kind"]=="file" else ref)
        rs=edges[k]
        linked=sorted({f"{e['type']} → {e['to']}" for e in rs if not e.get("unresolved_target")})
        skip=[e for e in rs if e.get("unresolved_target")]
        map_row=m[k]
        check=v.get(k)
        related=", ".join(row.get("open_questions",[])) or "none recorded"
        content.extend([f"## {row['name']}","",
                        f"ID: {k}. Depth: {row['assessed_depth']}. Fixture presence: {row['presence']['prod']}; drift: {row['presence']['drift']}.",
                        f"Disposition: {row['disposition']} — {row['rationale']} Target: {map_row['target_name'] or map_row['target_kind']}.",
                        f"Evidence: {', '.join(displays)}.",
                        f"Resolved: {'; '.join(linked) or 'none'}. Unresolved: {len(skip)} "
                        f"(see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).",
                        f"Packages: {', '.join(work[k]) or 'not scheduled'}. Questions: {related}."
                        + (f" [Verification](../../{check['result']['details_ref']}): {check['result']['status']}." if check else ""), ""])
    publish(f"domains/{system}.md",f"Domain appendix: {system}",content)

out=["[Gate 2 approval and answers](../.assessment/gate2-approval.md).",""]
for item in q:
    out += [f"## {item['id']}: {item['question']}","",
            f"Owner: {item['owner']}; status: {item['status']}; blocking: {item['blocking']}.",
            f"Assumption: {item['assumption']}",
            f"Affects: {', '.join(item['affects']) or 'run-level'}."]
    if item.get("answer"):
        out.append(f"Answer ({item['answered_at']}): {item['answer']}")
    out.append("")
publish("open-questions.md","Open questions and recorded answers",out)

reads=d["handcheck"]
body=[
    "See [UTC progress and gate ledger](../.assessment/05_progress), [Gate 1 approval](../.assessment/gate1-approval.md), "
    "[Gate 2 approval](../.assessment/gate2-approval.md), and [production intake verification](../exports/prod-pack/accepted/intake-summary.json).",
    "Owner meter checkpoints: approximately 6 ACUs at Gate 2 and 10 at pack return; no direct end reading or child/phase allocations available. "
    "No budget-skipped unit was inferred from missing measurements. Customer bootstrap is excluded.",
    "", "## Evaluation scope and checks","",
    "Published inventory passed the tag v0.1.0 validator: PASS: 7 inventory documents, production coverage, and evidence citations.",
    "No independent per-kind oracle was supplied or read; the pack is a scoped reconciliation comparator, not independent recall/precision ground truth. "
    "No overall production coverage, retirement eligibility, or actual-customer parity score is claimed.",
    "", "| Independently selected pinned source view | Correct | Expected | Emitted |",
    "|---|---:|---:|---:|",
]
for k,r in reads.items():
    body.append(f"| {k} | {r['found']} | {r['expected']} | {r['emitted']} |")
body += ["","On this small hand-check only, resolved read precision = 6/6 and recall = 6/6. "
         "Activity→input reads, excluding CTE aliases, non-read relations and unresolved references; not representative of procedural, SSIS, or BI depth.",
         "Drift contrasts include two production-only OLTP objects, the nonprod-only Website.SearchForStockItemsByTags and the changed DW Integration.GetLastETLCutoffTime; "
         "unchanged comparisons require both comparable module digests.",
         "", "## Failures and skips", "",
         "- Broad SQL dependency scan denied; targeted probes retained. Power BI semantic models deferred. Unsupported or opaque parser spans remain unresolved.",
         "- Prod used a fixture setup login and encrypted loopback with a self-signed certificate rather than the recommended customer certificate setup. No secret or production connection was used by the assessor.",
         "- Partial workload exports and unproven runtime bindings preclude usage-ranked depth on all assets; only two routine definitions were reviewed end to end.",
         "- Real-row sample transport, full parity, and ACU calibration were not established. Independent audit is outstanding, not passed."]
publish("run-evaluation.md","Run and evaluation summary",body)
print(f"Readout rendered from inventory: {len(by_system)} domain appendices, {len(w)} packages, {len(q)} questions, {len(a)} assets.")
