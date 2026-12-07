# Run and evaluation summary

Run e1-wwi-pass1 · legacy input 137c0c044ae9f19e3e29f16dabe02a7a863d2fce

See [UTC progress and gate ledger](../.assessment/05_progress), [Gate 1 approval](../.assessment/gate1-approval.md), [Gate 2 approval](../.assessment/gate2-approval.md), and [production intake verification](../exports/prod-pack/accepted/intake-summary.json).
Owner meter checkpoints: approximately 6 ACUs at Gate 2 and 10 at pack return; no direct end reading or child/phase allocations available. No budget-skipped unit was inferred from missing measurements. Customer bootstrap is excluded.

## Evaluation scope and checks

Published inventory passed the tag v0.1.0 validator: PASS: 7 inventory documents, production coverage, and evidence citations.
No independent per-kind oracle was supplied or read; the pack is a scoped reconciliation comparator, not independent recall/precision ground truth. No overall production coverage, retirement eligibility, or actual-customer parity score is claimed.

| Independently selected pinned source view | Correct | Expected | Emitted |
|---|---:|---:|---:|
| sql-wwi-dw:view:report.vw_dailysalestrend | 3 | 3 | 3 |
| sql-wwi-staging:view:stg.vw_orderlinereadyforfact | 3 | 3 | 3 |

On this small hand-check only, resolved read precision = 6/6 and recall = 6/6. Activity→input reads, excluding CTE aliases, non-read relations and unresolved references; not representative of procedural, SSIS, or BI depth.
Drift contrasts include two production-only OLTP objects, the nonprod-only Website.SearchForStockItemsByTags and the changed DW Integration.GetLastETLCutoffTime; unchanged comparisons require both comparable module digests.

## Failures and skips

- Broad SQL dependency scan denied; targeted probes retained. Power BI semantic models deferred. Unsupported or opaque parser spans remain unresolved.
- Prod used a fixture setup login and encrypted loopback with a self-signed certificate rather than the recommended customer certificate setup. No secret or production connection was used by the assessor.
- Partial workload exports and unproven runtime bindings preclude usage-ranked depth on all assets; only two routine definitions were reviewed end to end.
- Real-row sample transport, full parity, and ACU calibration were not established. Independent audit is outstanding, not passed.
