# Gate 1 access review — blocked; no approval

Run `e1-wwi-pass1`; execution session `devin-574bc7b8c9954d4698b995f9de1d8536`. Technical owner: customer in the parent session. The single run PR is review evidence; only a parent-session message can approve.

- [Workspace manifest](../.assessment/00_context)
- [Access matrix](gate1-access-matrix.csv), SHA-256 `c2915674b89fa00ec25201de1e6b45867c8eef2d0bcaa0a02983cafc54214793`
- Sanitized evidence: [SQL](../evidence/gate1/sql-results.md), [Git](../evidence/gate1/git-results.md) and [Databricks](../evidence/gate1/databricks-results.md)
- 39 probe attempts; latest required failures: `dbx-principal`, `dbx-constant`, `pbi-model`.

## Findings and limits

The read-only SQL Server identity passed narrow probes on OLTP, DW and staging. A wrong deployed anchor and a denied bulk dependency view are preserved in the matrix. Corrected anchor and same-reader targeted dependency probes passed, but bulk dependency coverage is not established.

The pinned Git definitions passed anchor probes for SSDT, stock and custom SSIS, SQL Agent, SSAS and Power BI report layouts. Live definitions/history, BI usage and refresh are excluded from Gate 1 under the approved export-only mode, not passed or inferred. Power BI semantic-model metadata is a separate unverified export capability. DBA attachments are the authorized file-based production contract; no request made. Federation is not applicable to this loopback setup; Gate 2 must authorize an alternative or mark parity not run.

Databricks catalog/schema visibility and grants apply to the observed CLI identity. The active identity is reported as SCIM User despite the environment's service-principal expectation. The only visible SQL warehouse is stopped, so constant-query execution was not verified.

## Questions for the customer technical owner

1. Is the active Databricks CLI identity whose SCIM ID has SHA-256 fingerprint `39e51d024dd016373a6803cd8ca3ead6c0095cbe924bac5c4ddda03b85c34e3d` the approved Gate 1 and sample test identity, despite being reported as `User`, or should we re-probe as a specified approved service principal?
2. May we use the one visible stopped serverless SQL warehouse for a single read-only `SELECT 1` in `devin_dev`, including its automatic start if required, or can you identify an already-running approved SQL warehouse?
3. Can you supply metadata-only Power BI semantic-model definitions for the two reports, without cached rows, or do you formally approve deferring semantic-model access verification from Gate 1 while retaining Power BI report definitions in scope and recording the model gap?

## Signoff record (pending)

No Gate 1 signoff received. After required probes pass or the owner formally removes blockers by rescoping, the technical owner must approve the final matrix and scope in a parent-session message, identifying the approver, role, run, session, exact evidence revision or digest, and timestamp. Append retests and preserve failures. Do not infer signoff from review activity, silence or successful login.
