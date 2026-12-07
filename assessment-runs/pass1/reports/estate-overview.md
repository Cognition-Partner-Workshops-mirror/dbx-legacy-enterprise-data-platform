# Estate overview

Run e1-wwi-pass1 · legacy input 137c0c044ae9f19e3e29f16dabe02a7a863d2fce

This is a provisional migration assessment of the E1 fixture, not evidence about an actual customer's production environment. The observed production-fixture object list and available workload coverage are separate denominators.

## Inventory and scope

1,395 canonical records in 8 represented source systems, 9,038 lineage records (6,214 unresolved), and 13 Agent definitions including 1 deployed fixture job.

| System | Canonical | Non-prod observed | Production fixture confirmed | Unknown production presence |
|---|---:|---:|---:|---:|
| [agent-wwi](domains/agent-wwi.md) | 25 | 0 | 1 | 12 |
| [pbi-wwi](domains/pbi-wwi.md) | 2 | 0 | 0 | 2 |
| [sql-wwi-dw](domains/sql-wwi-dw.md) | 330 | 313 | 312 | 18 |
| [sql-wwi-oltp](domains/sql-wwi-oltp.md) | 417 | 257 | 257 | 159 |
| [sql-wwi-staging](domains/sql-wwi-staging.md) | 265 | 261 | 260 | 5 |
| [ssas-wwi](domains/ssas-wwi.md) | 16 | 0 | 0 | 16 |
| [ssis-wwi-custom](domains/ssis-wwi-custom.md) | 339 | 0 | 0 | 339 |
| [ssis-wwi-stock](domains/ssis-wwi-stock.md) | 1 | 0 | 0 | 1 |

Confirmed scope: 830; coverage buckets: assessed: 566; shared_utility: 0; unreachable: 3; unresolved: 261. Overall production denominator: unknown. Confirmed scope covers only comparable SQL catalog kinds and scoped Agent jobs; export-only systems remain provisional.
Depth: deep: 2; inventory: 145; parsed: 1,248. Evidence and gaps are linked from the system appendices.
Asset kinds: etl_job: 13; etl_step: 134; function: 27; other: 39; package: 206; policy: 1; procedure: 340; report: 2; role: 24; schedule: 12; schema: 19; semantic_model: 1; sequence: 67; table: 417; view: 93.

## Workload and risk

SQL module comparisons: definition_differs: 1; none: 343; nonprod_only: 1; prod_only: 2; unknown: 483. A comparable stored-definition digest is not proof of behavioral equivalence.
236 short-capture Query Store statement rows; procedure-associated statistics do not count procedure calls. Agent history is header-only and incomplete. 810 separate synthetic rows were not used for demand, ranking or retirement.
ETL history, BI usage, observed normalized templates and deployment details for SSAS/Power BI are unavailable. No verified full source-to-report path. The [depth review](../evidence/discovery/depth.md) identifies behavior risks in two routines; the [lineage report](../inventory/lineage.json) retains unresolved inputs.
Recorded Query Store interval bounds (not evidence of continuous or complete capture): [sql-wwi-dw](../exports/prod-pack/accepted/observed/sql-wwi-dw-query-store-coverage.csv) 2026-12-07T03:45:00Z to 2026-12-07T05:00:00Z; [sql-wwi-oltp](../exports/prod-pack/accepted/observed/sql-wwi-oltp-query-store-coverage.csv) 2026-12-07T03:45:00Z to 2026-12-07T05:00:00Z; [sql-wwi-staging](../exports/prod-pack/accepted/observed/sql-wwi-staging-query-store-coverage.csv) 2026-12-07T03:00:00Z to 2026-12-07T05:00:00Z. The reported Agent export requested the trailing 90 days in UTC.

See [migration plan](migration-plan.md), [owner questions](open-questions.md), [evaluation](run-evaluation.md), and [audit status](independent-audit.md).
