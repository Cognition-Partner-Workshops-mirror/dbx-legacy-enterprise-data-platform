# Run and evaluation summary

Run: e1-wwi-pass2 · Legacy revision: 137c0c044ae9f19e3e29f16dabe02a7a863d2fce

- Assessment budget: 37.0 of 60 estimated ACUs recorded; no actual ACU meter. See [timings and phase exceptions](../.assessment/05_progress.md). Gate and DBA waits are not active effort.
- Gates: [Gate 1](../.assessment/gate1-approval.md) and [Gate 2](../.assessment/gate2-approval.md). Evidence: [manifest](../exports/prod-pack/manifest.json), [production reconciliation](../inventory/_state/prod-pack-reconciliation.json), and [priority review](priority-lineage-review.md).
- Validation: [pinned validator receipt](validator-receipt.md). The legacy static check is a [known issue](dba-pack-intake.md), unchanged by owner direction.
- Depth counts: {'deep': 3, 'inventory': 503, 'parsed': 1041}. The operator's [decision desk check](../inventory/_state/disposition-desk-check.json) screened 72 HIGH/VERY_HIGH rows, 237 non-rule/refactor rows and 130/1292 deterministic default proposals for evidence, owner and ordering. It did not reread all of their original sources end to end; do not promote the draft to a cutover plan.
- Benchmark recall and precision are **not run**: the independent reference set was not supplied to the assessment operator. The priority review is an evidence trace on a small source slice, not an estate-wide lineage accuracy estimate.
- Independent audit: **outstanding**, see [audit handoff](audit-brief.md). This is an audit candidate, not final delivery.
