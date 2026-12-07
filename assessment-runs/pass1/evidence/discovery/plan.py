import json
from pathlib import Path

root = Path(__file__).resolve().parents[2]
inv = root / "inventory"

def read(name):
    return json.loads((inv / (name + ".json")).read_text())

a = read("assets")
meta = {key: a[key] for key in ("schema_version", "run_id", "generated_at", "generator", "provisional")}
assets = {row["id"]: row for row in a["assets"]}

def write(name, **data):
    (inv / (name + ".json")).write_text(json.dumps(dict(meta, **data), indent=2) + "\n")

samples = [
    ("sql-wwi-oltp:table:sales.orders", "orders", "uc_table", "delta-table-and-constraint-checks", ["OrderID"], "constraint",
     ["OrderDate", "ExpectedDeliveryDate", "IsUndersupplyBackordered"], ["Comments", "DeliveryInstructions", "InternalComments", "CustomerPurchaseOrderNumber", "ContactPersonID", "SalespersonPersonID", "PickedByPersonID", "LastEditedBy", "CustomerID", "BackorderOrderID", "LastEditedWhen", "PickingCompletedWhen"],
     "OrderDate >= :start_date AND OrderDate < :end_date", 2,
     "Date boundary, boolean mapping, declared key; projected columns only."),
    ("sql-wwi-dw:table:fact.sale", "sale", "uc_table", "delta-fact-decimal-reconciliation", ["Sale Key", "Invoice Date Key"], "constraint",
     ["Quantity", "Unit Price", "Tax Rate", "Total Excluding Tax", "Total Including Tax", "Delivery Date Key"],
     ["Description", "Package", "City Key", "Customer Key", "Bill To Customer Key", "Stock Item Key", "Salesperson Key", "WWI Invoice ID", "Tax Amount", "Profit", "Total Dry Items", "Total Chiller Items"],
     "invoice date >= :start_date and invoice date < :end_date (use quoted physical column on each engine)", 3,
     "Null delivery dates, exact decimal totals and date filtering; include both SSDT key columns because deployed key shape differs."),
    ("sql-wwi-oltp:procedure:integration.getcustomerupdates", "customer_updates", "declarative_pipeline", "temporal-changes-to-set-joins", [], None,
     ["Valid From", "Valid To"], ["WWI Customer ID", "Customer", "Bill To Customer", "Category", "Buying Group", "Primary Contact", "Postal Code"],
     "Valid From > :last_cutoff and Valid From <= :new_cutoff; exact 100ns boundary test on fixtures", 3,
     "Current/archive, tied change times, optional buying group and initial-load exclusion; no end-to-end SSIS run. Use synthetic fixture only unless owner approves a separately reviewed source projection."),
    ("sql-wwi-dw:procedure:integration.usp_loadfactstockholding", "stock_holding_fixture", "declarative_pipeline", "stage-validate-atomic-delta-replace", [], None,
     ["Quantity On Hand"], ["non-allowlisted fields and audit IDs"],
     "fixed reviewed synthetic fixture only; no real stage or live source procedure execution", 4,
     "Synthetic staging-to-fact slice: unknown lookup, replacement vs fallback, failure rollback and repeat-run behavior; no SQL Server DDL or stored procedure call in the restored estate."),
]

questions_data = [
    ("Approve this exact Gate 2 plan revision as both DE and technical owner, including in-scope systems and the production-pack contract?", "No approval until explicit role- and revision-bound parent-session response.", "DE and technical owner", "gate", []),
    ("Approve the bounded non-Federation copy and fixture route, its sandbox grants, proposed TTL, cleanup owner and the per-sample caps?", "No data access for samples, transfer or sandbox writes before approval and prerequisites.", "DE and technical owner", "gate", [x[0] for x in samples]),
    ("Confirm the production database and scheduler scope, and which of the human-owned sanitized usage exports can be supplied?", "Unknown production presence and usage; no collection requested yet.", "DBA", "none", []),
    ("Provide an authorized ACU meter or designate a cap monitor and budget stop signal before sample dispatch?", "Actual spend unknown; planned ceilings are not measured spend; hold dispatch until confirmed remaining allowance.", "technical owner", "none", [x[0] for x in samples]),
    ("Who owns production retention, BI repointing and authorization of downstream target paths by domain?", "No retirement or final publish path proposed; provisional pattern mapping only.", "technical owner", "disposition", []),
]
questions = [dict(id=f"Q-{i:03}", question=q, assumption=assumption, owner=owner, status="open",
                  blocking=blocking, affects=affects, raised_at=meta["generated_at"])
             for i,(q,assumption,owner,blocking,affects) in enumerate(questions_data, 1)]

mapping, specs, packages = [], [], []
sample_ids = {s[0] for s in samples}
shapes = {"table":"uc_table","view":"uc_view","external_table":"uc_table","function":"uc_function",
          "procedure":"declarative_pipeline","package":"job","etl_step":"job_task","etl_job":"job",
          "report":"repoint_only","semantic_model":"repoint_only","role":"none","policy":"none"}
for key, row in assets.items():
    tier = row["complexity"]["tier"]
    blocker = any(item["category"] == "blocker" for item in row["complexity"]["issues"])
    kind = row["kind"]
    disposition, rule = (
        ("Repoint", "R4-consumer") if kind in {"report","semantic_model"} else
        ("Refactor", "R5-refactor") if tier == "VERY_HIGH" or tier == "HIGH" and blocker else
        ("Migrate", "R6-default")
    )
    row.update(disposition=disposition, disposition_rule=rule, decided_by="rule", confidence="medium",
               open_questions=["Q-005"])
    row["rationale"] = row["rationale"].split(" Provisional ", 1)[0] + " Provisional " + rule + "; workload and owner disposition still unverified."
    a["value_provenance"][key].update({"/disposition": "INFERRED", "/disposition_rule": "INFERRED",
                                      "/decided_by": "FACT", "/open_questions": "FACT"})
    mapping.append(dict(asset=key, disposition=disposition, target_kind=shapes.get(kind, "none"),
                        target_name=None, target_path=None, confidence="medium",
                        notes="Pattern only. Q-005 for ownership and namespace; no workload or deployment assertion."))
orchestration = read("orchestration-map")
for job in orchestration["jobs"]:
    job["proposed_target"] = "databricks_job"

for i,(key,name,kind,pattern,keys,key_source,compare,exclude,window,cap,branches) in enumerate(samples,1):
    target = "devin_dev.e1_wwi_pass1_" + f"s{i:02}." + name
    package = f"WP-{i:03}"
    row = assets[key]
    row.update(work_package=package, open_questions=["Q-002", "Q-004", "Q-005"])
    a["value_provenance"][key]["/work_package"] = "FACT"
    m = next(r for r in mapping if r["asset"] == key)
    m.update(target_kind=kind,target_name=target,pattern=pattern)
    m["notes"] = f"Sample proposal only; {branches} Planning ceiling {cap} ACU, not measured."
    columns = {name: {"abs": 0, "rel": 0} for name in compare if name in ("Quantity", "Unit Price", "Tax Rate", "Total Excluding Tax", "Total Including Tax", "Quantity On Hand")}
    if i in (1, 2):
        system = row["system"]
        records = (json.loads(line) for line in (root / f"exports/discovery/{system}-columns.jsonl").open())
        source_columns = [r["column_name"] for r in records if r["schema_name"] + "." + r["name"] == row["name"]]
        if not set(keys + compare) <= set(source_columns):
            raise ValueError(f"Proposed sample projection does not exist in deployed metadata: {key}")
        exclude = [col for col in source_columns if col not in keys and col not in compare]
    spec = dict(asset=key,target=target,legacy_ref=row["name"]+" (local non-prod; no federated name)",keys=keys,
                compare_columns=compare,exclude_columns=exclude,filter=window,tolerances=columns,
                checks=["schema","row_count","column_aggregates"] + (["keyed_hash_diff"] if keys else []),
                row_values_allowed=False,parity_queries=[],
                result=dict(status="not_run",details_ref="reports/gate2-plan.md"))
    if key_source:
        spec.update(keys_source=key_source)
    specs.append(spec)
    packages.append(dict(id=package,wave=1,title=f"Gate 2 pilot {i}: {row['name']}",domain=row["system"],assets=[key],
                         inputs=[s["ref"].split("#")[0] for s in row["sources"][:2]],target_paths=[],depends_on=[],
                         acceptance_criteria=[branches, "Approve frozen inputs and verify supported checks without row disclosure.",
                                              "Return sanitized evidence or record not_run; remove the sandbox."],
                         verification_refs=[f"inventory/verification-spec.json#/specs/{i-1}"],
                         effort=dict(acu_p50=0,acu_p90=0,basis="tier_defaults"),
                         risks=[f"Uncalibrated: schema zero is not a forecast. Per-sample ceiling proposal {cap} ACU.",
                                "Single-asset pilot by design; conversion wave and prerequisite graph not authorized.",
                                "Do not start until access, transfer/fixture and remaining allowance are confirmed."],is_sample=True))

write("assets", assets=a["assets"], value_provenance=a["value_provenance"], coverage=a["coverage"])
write("orchestration-map", jobs=orchestration["jobs"])
write("target-map", naming_convention="Reference: mig_sqlserver_ssis.<slice>_<layer>.<object>; samples only in devin_dev.e1_wwi_pass1_sNN.",
      type_mappings=[dict(source="datetime2(7)",target="TIMESTAMP or separate 100ns boundary representation",note="Do not silently round temporal change boundaries."),
                     dict(source="decimal(p,s)",target="DECIMAL(p,s)",note="Match exact scale and numeric comparison.")],
      function_mappings=[dict(source="FOR SYSTEM_TIME AS OF",target="explicit valid interval joins",note="Test one-sided boundaries and UTC interpretation.")],
      mappings=mapping)
write("work-packages",packages=packages)
write("verification-spec",specs=specs)
write("open-questions",questions=questions)

summary = read("_staging/breadth/summary")
report = root / "reports"
lines = [
    "# E1 Gate 2: exact-plan approval required",
    "",
    "Run: `e1-wwi-pass1`. Execution session: `devin-574bc7b8c9954d4698b995f9de1d8536`. Approval session: `d3493c2d48894a47900ad71a8131acc3`.",
    "Plugin `v0.1.0` (`af020b3f58f860a77f46f3ec0086622de522b82f`); legacy source `137c0c044ae9f19e3e29f16dabe02a7a863d2fce`.",
    "Use the pushed commit containing this report as the exact plan revision. The run PR is review evidence only.",
    "",
    "## Breadth from inventory",
    "",
    f"{len(assets)} canonical IDs, {summary['nonprod_visible']} independently observed in the non-prod catalog, "
    f"{summary['edges']} edge records ({summary['unresolved']} unresolved) and {summary['jobs']} static SQL Agent jobs.",
    "The production denominator, drift and 90-day usage are unknown; empty production coverage buckets mean no confirmed production IDs, not no production objects.",
    "",
] + [f"- {system}: {n} canonical records" for system,n in summary["by_system"].items()]
lines += [
    "",
    "Metadata sources: pinned SQL definitions and local read-only SQL catalogs, SSIS projects/XML and orchestration plan, Agent definitions, SSAS project declarations, and Power BI report layouts. No Oracle, assumptions of runtime operation, BI models, PBIX caches, row values or production access. Target repo is read-only context.",
    "SQL fragment accounting: " + ", ".join(f"{count} {kind}" for kind,count in sorted(summary["fragments"].items())) +
    ". Parser opaque/failed fragments stay unresolved. Dynamic targets, runtime SQL/SSIS, cross-system/BI joins and limited catalog visibility leave breadth incomplete. AST boundaries are heuristic.",
    "Breadth scores: " + ", ".join(f"{n} {tier}" for tier,n in sorted(summary["tiers"].items())) +
    ". Provisional rule matching does not recommend retirement; full package dependency ordering, owner review, rate calibration and depth come after Gate 2.",
    "",
    "## Customer DBA plan",
    "",
    "Review the [draft collector contract](../exports/prod-pack/README.md), [catalog SQL](../exports/prod-pack/sqlserver-catalog.sql), "
    "[Agent SQL](../exports/prod-pack/sqlserver-agent.sql) and [manifest template](../exports/prod-pack/manifest-template.json). "
    "These are not a production request. The customer runs only after the separate request and sends sanitized, reviewed metadata attachments; missing 90-day coverage stays unknown.",
    "",
    "## Samples for approval — no execution",
    "",
    "| Candidate | Source asset / tier | Target pattern | ACU ceiling proposal | Branches and limitations |",
    "|---|---|---|---:|---|",
]
for i,(key,name,kind,pattern,keys,source,compare,exclude,window,cap,branches) in enumerate(samples,1):
    lines.append(f"| WP-{i:03} | `{key}` / {assets[key]['complexity']['tier']} | {pattern} | {cap} | {branches} |")
lines += [
    "",
    "Selection uses structural coverage, not usage: base table, downstream fact, temporal CDC-like extraction, and stateful staging-to-fact replacement. "
    "The latter two are not proof of a complete SQL→SSIS→BI path. See [verification spec](../inventory/verification-spec.json).",
    "",
    "### Non-Federation parity route",
    "",
    "Databricks cannot reach loopback SQL Server. For WP-001/002, propose one direct in-memory read-only export of projected keys and compared columns from the local SQL reader, "
    "into the named run-isolated devin_dev schemas over the approved Databricks client using the already approved CLI identity and TLS. "
    "No intermediary file, raw-row logs, notebooks receiving row literals, prompts, third parties or reusable network ingress. Confirm a supported parameterized/direct data-plane method that does not log values; otherwise do not copy. "
    "Use the same owner-approved frozen non-prod snapshot and fixed nonempty half-open date interval on each side; one interval of at most seven days and 5,000 rows per table, abort above cap, no truncation. "
    "Confirm metadata, row/null/duplicate counts and keys under the approved local reader before keyed checks; no out-of-window fallback. Only owner-approved allowlisted non-personal columns may move.",
    "",
    "Grant only local bounded SELECT and temporary CREATE/USE/SELECT/MODIFY/DROP in devin_dev.e1_wwi_pass1_s01 through s04 to the approved operator, with no inherited production access or broader writes. "
    "Proposed TTL: delete immediately after sanitized results, at most 24h after first write; customer DE owns cleanup, assessor reports deletion or escalates any privilege failure. "
    "Use exact numeric scales, explicit date boundaries and null encoding, check schema then counts, aggregates and keyed hash mismatch counts (do not export per-key hashes). "
    "Suppress sensitive/small-cell statistics; no raw rows leave the approved services.",
    "",
    "WP-003/004 use reviewed synthetic fixtures only for targeted branch comparisons: generate inside dedicated scratch contexts or replay approved aggregate-only comparisons on both sides. "
    "No stored procedure execution, writes or DDL on the restored source estate; actual end-to-end non-prod parity remains not_run if no owner-approved isolated source reference can run. "
    "For any blocked copy, aggregate-only fallback compares the same independently available pinned data; if equivalent target inputs cannot be proven, report not_run, not pass. "
    "Aim for top 5 actual templates ordered by execution count then stable template hash if a normalized pack arrives; none available now. No forecast from schema-placeholder effort numbers.",
    "",
    f"Proposed sample ceilings sum to {sum(s[-2] for s in samples)} ACUs inside the 60-ACU total. Actual spend unknown; dispatch requires an authorized meter or owner-supplied remaining balance and enforceable stop signal.",
    "",
    "## Owner response requested in the parent session",
    "",
] + [f"- **{q['id']} ({q['owner']}):** {q['question']}" for q in questions] + [
    "",
    "For signoff, include approver name, both DE and technical owner roles (or separate approvers), run ID, parent session ID, pushed exact plan commit and UTC timestamp. "
    "Explicitly accept or revise the sample routes and constraints. No two-week clock, request, sample dispatch or Databricks write has begun.",
]
(report / "gate2-plan.md").write_text("\n".join(lines)+"\n")
(report / "open-questions.md").write_text("# E1 open questions (from inventory)\n\n" + "\n\n".join(
    f"## {q['id']}: {q['question']}\n\nOwner: {q['owner']}; status: {q['status']}; blocking: {q['blocking']}.\n\n"
    f"Assumption: {q['assumption']}\n\nAffected: {', '.join(q['affects']) or 'run-level'}." for q in questions
) + "\n")
print(f"Gate 2 plan rendered from inventory: {len(mapping)} mappings, {len(packages)} sample packages, {len(questions)} questions.")
