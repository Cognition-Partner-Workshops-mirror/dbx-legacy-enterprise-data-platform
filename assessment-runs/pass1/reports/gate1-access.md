# Gate 1 access review — approved and released

Run `e1-wwi-pass1`; execution session `devin-574bc7b8c9954d4698b995f9de1d8536`. Technical owner: customer in the parent session. The single run PR is review evidence; only a parent-session message can approve.

- [Workspace manifest](../.assessment/00_context)
- [Access matrix](gate1-access-matrix.csv), SHA-256 `46de96ca787a41ecc14938a80ef504bdeb984fa603afc62175ec3d1000c8e05e` including the optional OLTP addendum. The approvals-only matrix prefix (header plus 43 attempts) hashes to `d35ea0859339f4d827216d4c5f6e7d9aba208037bd6b67ee5dbfbe4eb6b54fbd`.
- Sanitized evidence: [SQL](../evidence/gate1/sql-results.md), [Git](../evidence/gate1/git-results.md) and [Databricks](../evidence/gate1/databricks-results.md)
- 45 probe attempts including two optional addendum rows; no current required failures.

## Approval and resolution

[Owner message record](../.assessment/gate1-approval.md): the observed Databricks identity is approved (no re-probe); one supported SQL warehouse call returned constant 1; the model-metadata probe was formally removed from Gate 1 and is an ongoing gap. The optional post-approval OLTP dependency probe recorded an additional bulk denial and 29 targeted metadata rows, without changing approval scope.

## Findings and limits from the initial review

The read-only SQL Server identity passed narrow probes on OLTP, DW and staging. A wrong deployed anchor and a denied bulk dependency view are preserved in the matrix. Corrected anchor and same-reader targeted dependency probes passed, but bulk dependency coverage is not established.

The pinned Git definitions passed anchor probes for SSDT, stock and custom SSIS, SQL Agent, SSAS and Power BI report layouts. Live definitions/history, BI usage and refresh are excluded from Gate 1 under the approved export-only mode, not passed or inferred. Power BI semantic-model metadata is a separate unverified export capability. DBA attachments are the authorized file-based production contract; no request made. Federation is not applicable to this loopback setup; Gate 2 must authorize an alternative or mark parity not run.

Databricks catalog/schema visibility and grants apply to the observed CLI identity. The active identity is reported as SCIM User despite the environment's service-principal expectation. The only visible SQL warehouse is stopped, so constant-query execution was not verified.

## Original questions for the customer technical owner (answered)

1. Is the active Databricks CLI identity whose SCIM ID has SHA-256 fingerprint `39e51d024dd016373a6803cd8ca3ead6c0095cbe924bac5c4ddda03b85c34e3d` the approved Gate 1 and sample test identity, despite being reported as `User`, or should we re-probe as a specified approved service principal?
2. May we use the one visible stopped serverless SQL warehouse for a single read-only `SELECT 1` in `devin_dev`, including its automatic start if required, or can you identify an already-running approved SQL warehouse?
3. Can you supply metadata-only Power BI semantic-model definitions for the two reports, without cached rows, or do you formally approve deferring semantic-model access verification from Gate 1 while retaining Power BI report definitions in scope and recording the model gap?

## Original signoff requirements

The technical owner approved the base and the exact answer 1–3 updates in the parent session. Retests and past failures remain in the append-only matrix. PR review, silence and successful login did not confer approval.
