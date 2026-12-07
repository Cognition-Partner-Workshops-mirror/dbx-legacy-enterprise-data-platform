# Run and evaluation summary

Run: e1-wwi-pass2 · Legacy: 137c0c044ae9f19e3e29f16dabe02a7a863d2fce · Target context: 92f6e39d4fcefc6a6b02eaf8464949a89e1382c6 · Plugin: babdca18ab31bf23269073aa48ae9ce3f78fc1ce

- Assessment budget: 27.60 of 60 ACUs metered through Devin session API snapshots. The assessment snapshot timestamp is stale; the child snapshot includes both audit rounds and is counted once. See [timings, source snapshots and exceptions](../.assessment/05_progress.md).
- Gates: [Gate 1](../.assessment/gate1-approval.md) and [Gate 2](../.assessment/gate2-approval.md). Evidence: [manifest](../exports/prod-pack/manifest.json), [production reconciliation](../inventory/_state/prod-pack-reconciliation.json), and [priority review](priority-lineage-review.md).
- Validation: [pinned validator receipt](validator-receipt.md). The legacy static check is a [known issue](dba-pack-intake.md), unchanged by owner direction.
- Depth counts: {'deep': 8, 'inventory': 501, 'parsed': 1038}. The operator's [decision desk check](../inventory/_state/disposition-desk-check.json) screened 72 HIGH/VERY_HIGH rows, 237 non-rule/refactor rows and 130/1292 deterministic default proposals for evidence, owner and ordering. It did not reread all of their original sources end to end; do not promote the draft to a cutover plan.
- Benchmark recall and precision are **not run**: the independent reference set was not supplied to the assessment operator. The priority review is an evidence trace on a small source slice, not an estate-wide lineage accuracy estimate.
- Independent audit: the [original audit](audit-findings.md) **did not pass** on `9a5d5ae`. After [remediation](audit-remediation.md), the same independent reviewer returned **PASS (conditional)** on the [bounded recheck](audit-recheck.md) of `badc3c3`. All High and Medium findings were verified fixed or, for F-06, disclosed with a blocker. No regressions were found. Open findings: F-05, F-09, F-13, F-14, F-15.
