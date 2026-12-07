# E1 Gate 2: exact-plan approval required

Run: `e1-wwi-pass1`. Execution session: `devin-574bc7b8c9954d4698b995f9de1d8536`. Approval session: `d3493c2d48894a47900ad71a8131acc3`.
Plugin `v0.1.0` (`af020b3f58f860a77f46f3ec0086622de522b82f`); legacy source `137c0c044ae9f19e3e29f16dabe02a7a863d2fce`.
Use the pushed commit containing this report as the exact plan revision. The run PR is review evidence only.

## Breadth from inventory

1392 canonical IDs, 831 independently observed in the non-prod catalog, 9022 edge records (6212 unresolved) and 12 static SQL Agent jobs.
The production denominator, drift and 90-day usage are unknown; empty production coverage buckets mean no confirmed production IDs, not no production objects.

- agent-wwi: 24 canonical records
- pbi-wwi: 2 canonical records
- sql-wwi-dw: 330 canonical records
- sql-wwi-oltp: 415 canonical records
- sql-wwi-staging: 265 canonical records
- ssas-wwi: 16 canonical records
- ssis-wwi-custom: 339 canonical records
- ssis-wwi-stock: 1 canonical records

Metadata sources: pinned SQL definitions and local read-only SQL catalogs, SSIS projects/XML and orchestration plan, Agent definitions, SSAS project declarations, and Power BI report layouts. No Oracle, assumptions of runtime operation, BI models, PBIX caches, row values or production access. Target repo is read-only context.
SQL fragment accounting: 1341 failed, 3436 opaque, 5749 parsed. Parser opaque/failed fragments stay unresolved. Dynamic targets, runtime SQL/SSIS, cross-system/BI joins and limited catalog visibility leave breadth incomplete. AST boundaries are heuristic.
Breadth scores: 109 HIGH, 1074 LOW, 192 MEDIUM, 17 VERY_HIGH. Provisional rule matching does not recommend retirement; full package dependency ordering, owner review, rate calibration and depth come after Gate 2.

## Customer DBA plan

Review the [draft collector contract](../exports/prod-pack/README.md), [catalog SQL](../exports/prod-pack/sqlserver-catalog.sql), [Agent SQL](../exports/prod-pack/sqlserver-agent.sql) and [manifest template](../exports/prod-pack/manifest-template.json). These are not a production request. The customer runs only after the separate request and sends sanitized, reviewed metadata attachments; missing 90-day coverage stays unknown.

## Samples for approval — no execution

| Candidate | Source asset / tier | Target pattern | ACU ceiling proposal | Branches and limitations |
|---|---|---|---:|---|
| WP-001 | `sql-wwi-oltp:table:sales.orders` / LOW | delta-table-and-constraint-checks | 2 | Date boundary, boolean mapping, declared key; projected columns only. |
| WP-002 | `sql-wwi-dw:table:fact.sale` / MEDIUM | delta-fact-decimal-reconciliation | 3 | Null delivery dates, exact decimal totals and date filtering; include both SSDT key columns because deployed key shape differs. |
| WP-003 | `sql-wwi-oltp:procedure:integration.getcustomerupdates` / HIGH | temporal-changes-to-set-joins | 3 | Current/archive, tied change times, optional buying group and initial-load exclusion; no end-to-end SSIS run. Use synthetic fixture only unless owner approves a separately reviewed source projection. |
| WP-004 | `sql-wwi-dw:procedure:integration.usp_loadfactstockholding` / VERY_HIGH | stage-validate-atomic-delta-replace | 4 | Synthetic staging-to-fact slice: unknown lookup, replacement vs fallback, failure rollback and repeat-run behavior; no SQL Server DDL or stored procedure call in the restored estate. |

Selection uses structural coverage, not usage: base table, downstream fact, temporal CDC-like extraction, and stateful staging-to-fact replacement. The latter two are not proof of a complete SQL→SSIS→BI path. See [verification spec](../inventory/verification-spec.json).

### Non-Federation parity route

Databricks cannot reach loopback SQL Server. For WP-001/002, propose one direct in-memory read-only export of projected keys and compared columns from the local SQL reader, into the named run-isolated devin_dev schemas over the approved Databricks client using the already approved CLI identity and TLS. No intermediary file, raw-row logs, notebooks receiving row literals, prompts, third parties or reusable network ingress. Confirm a supported parameterized/direct data-plane method that does not log values; otherwise do not copy. Use the same owner-approved frozen non-prod snapshot and fixed nonempty half-open date interval on each side; one interval of at most seven days and 5,000 rows per table, abort above cap, no truncation. Confirm metadata, row/null/duplicate counts and keys under the approved local reader before keyed checks; no out-of-window fallback. Only owner-approved allowlisted non-personal columns may move.

Grant only local bounded SELECT and temporary CREATE/USE/SELECT/MODIFY/DROP in devin_dev.e1_wwi_pass1_s01 through s04 to the approved operator, with no inherited production access or broader writes. Proposed TTL: delete immediately after sanitized results, at most 24h after first write; customer DE owns cleanup, assessor reports deletion or escalates any privilege failure. Use exact numeric scales, explicit date boundaries and null encoding, check schema then counts, aggregates and keyed hash mismatch counts (do not export per-key hashes). Suppress sensitive/small-cell statistics; no raw rows leave the approved services.

WP-003/004 use reviewed synthetic fixtures only for targeted branch comparisons: generate inside dedicated scratch contexts or replay approved aggregate-only comparisons on both sides. No stored procedure execution, writes or DDL on the restored source estate; actual end-to-end non-prod parity remains not_run if no owner-approved isolated source reference can run. For any blocked copy, aggregate-only fallback compares the same independently available pinned data; if equivalent target inputs cannot be proven, report not_run, not pass. Aim for top 5 actual templates ordered by execution count then stable template hash if a normalized pack arrives; none available now. No forecast from schema-placeholder effort numbers.

Proposed sample ceilings sum to 12 ACUs inside the 60-ACU total. Actual spend unknown; dispatch requires an authorized meter or owner-supplied remaining balance and enforceable stop signal.

## Owner response requested in the parent session

- **Q-001 (DE and technical owner):** Approve this exact Gate 2 plan revision as both DE and technical owner, including in-scope systems and the production-pack contract?
- **Q-002 (DE and technical owner):** Approve the bounded non-Federation copy and fixture route, its sandbox grants, proposed TTL, cleanup owner and the per-sample caps?
- **Q-003 (DBA):** Confirm the production database and scheduler scope, and which of the human-owned sanitized usage exports can be supplied?
- **Q-004 (technical owner):** Provide an authorized ACU meter or designate a cap monitor and budget stop signal before sample dispatch?
- **Q-005 (technical owner):** Who owns production retention, BI repointing and authorization of downstream target paths by domain?

For signoff, include approver name, both DE and technical owner roles (or separate approvers), run ID, parent session ID, pushed exact plan commit and UTC timestamp. Explicitly accept or revise the sample routes and constraints. No two-week clock, request, sample dispatch or Databricks write has begun.
