# E1 sample execution — aggregate-only evidence

Run e1-wwi-pass1; approved plan 66318ec915930d783e763eb8e517a9857958b1e5.
Execution host: 2026-12-07 04:54:42Z–04:54:59Z. Per-query target latency below; no phase-specific ACU meter. The approved operator used the already approved DEFAULT profile and explicit serverless warehouse. Work was limited to an aggregate source bound/key preflight and four CTE-based target smoke/fixture checks. No SQL Server or Databricks persisted changes.

Owner-approved devin_dev.e1_wwi_pass1_s01 through s04 were not created. No data copy or retry with live row values; the tooling did not establish that an in-memory transport would keep SQL bound parameter values out of all service logs. The 24-hour TTL and cleanup by Mason's delegate therefore never triggered. Neither reusable data, raw rows, query IDs nor personal data are included here.

Initial attempt: multi-file Databricks CLI required explicit --output json; SQL Server required return to the original DB before REVERT after the DW check. The corrected invocations executed all checks. The source harness used the bootstrap custodian to enter the existing read-only login context; no role or grant changes.

## WP-001

Sales.Orders — **full parity: not_run**. Source window, unique/non-null OrderID; target synthetic boundary and BOOLEAN checks met expected aggregates (2, 1, 2).
SQL: [01-02-source](01-02-source.sql) and [01-target](01-target.sql); target state SUCCEEDED, elapsed 4346 ms.
No certified no-log transport; target fixture was not the actual source snapshot. No table/schema comparator, keyed hash diff or full parity.

## WP-002

Fact.Sale — **full parity: not_run**. Source window and composite key guards passed; target synthetic delivery null and exact-decimal checks met expected aggregates (2, 1, 13.25, 10.250).
SQL: [01-02-source](01-02-source.sql) and [02-target](02-target.sql); target state SUCCEEDED, elapsed 1422 ms.
No certified no-log transport or shared source snapshot. No table/schema comparator, keyed hash diff or full parity.

## WP-003

Integration.GetCustomerUpdates — **full parity: not_run**. Synthetic aggregate parity: source and target (3, 1, 1, 2) for retained changes, optional group, temporal boundary and tied changes.
SQL: [03-source](03-source.sql) and [03-target](03-target.sql); target state SUCCEEDED, elapsed 1406 ms.
Only fixture slice; no real customer records or source procedure execution. Current/archive union, category propagation and next-valid-to behavior are unverified.

## WP-004

Integration.usp_LoadFactStockHolding — **full parity: not_run**. Synthetic aggregate parity: source and target (3, 21, 1, 1) for staged rows, total quantity, unknown item and unknown site.
SQL: [04-source](04-source.sql) and [04-target](04-target.sql); target state SUCCEEDED, elapsed 1352 ms.
Only fixture projection; no persisted transaction, partition fallback, rollback, repeat-run, procedure invocation or full parity.

No approved observed top query templates were available. Synthetic fixture successes do not calibrate full conversion or verification ACU. All four end-to-end samples are not_run; do not extrapolate these component checks.
