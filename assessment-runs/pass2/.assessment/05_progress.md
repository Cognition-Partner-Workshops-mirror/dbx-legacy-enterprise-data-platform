# Progress
Purpose: resume the assessment and account for wall time, active time and ACUs. Owner: assessment operator. Updates: append status changes with input/output refs and checksums.

Customer-side setup (not an assessment phase): 2026-12-07T05:08:43Z to 2026-12-07T05:10:45Z; included public backup checksum verification, three local database restores/creation, stock SQL deploy and documented warehouse-tail recovery, and reader permission probe. See [runbook](07_runbook.md).

Customer-side retry (not an assessment phase): 2026-12-07T05:13:07Z to 2026-12-07T05:15:16Z (reader ready by first confirmed connection); supplemental fresh-fixture permission receipt at 05:15:25Z. Reused verified backups; no production connection or relaxed grants.

Run budget: 60 ACUs estimated when no meter is exposed. Phase caps: Gate 1 (setup/access) 3, discover 9, first analysis pass 9, plan 3, deeper review 15, decide 6, samples 12, readout/audit 3. The Gate 2 two-week clock has not started. Wait time is not active assessment time.

| Unit | Status | UTC start/end | Input/checksum | Output/checksum | ACU start/end and meter | Exceptions |
| --- | --- | --- | --- | --- | --- | --- |
| setup/intake | running | 2026-12-07T05:10:50Z / — | Git pins and trees in [context](00_context.md) | [intake manifest](../estate.yaml), [resume state](../inventory/_state/run.json) | 0 / — (estimate) | — |
| setup/intake | done | 2026-12-07T05:10:50Z / 2026-12-07T05:12:34Z | Git pins and trees in [context](00_context.md) | [intake manifest](../estate.yaml), SHA-256 `0dc9220f848a06472cce789daea44f21c23f9cb857433edce358ac5f33b41294`; [resume state](../inventory/_state/run.json) | 0 / 1 (estimate) | Organization cap value and Slack/Teams connectivity not available; no measured ACU meter. |
| access/grants | running | 2026-12-07T05:12:34Z / — | [intake manifest](../estate.yaml), SHA-256 `0dc9220f848a06472cce789daea44f21c23f9cb857433edce358ac5f33b41294` | [Gate 1 access matrix](../reports/gate1-matrix.md) | 1 / — (estimate) | Early identity ping at 05:11:05Z; SQL fixture retry excluded from phase active time. |
| access/grants | done | 2026-12-07T05:12:34Z / 2026-12-07T05:16:14Z | [intake manifest](../estate.yaml), SHA-256 `0dc9220f848a06472cce789daea44f21c23f9cb857433edce358ac5f33b41294` | [Matrix](../reports/gate1-matrix.md), SHA-256 `f87f6b22eb99d741fbacc94518ed175e43a871155552ced9cd49e05047c9e065`; [approval request](../reports/gate1-access.md), SHA-256 `440f2e5ee9f8e82453f720aa9186acf097920fafe107ab410b20f12727f24505` | 1 / 2.5 (estimate) | Required probes passed. Optional routes are limited as recorded in the matrix. |

Gate 1 active work: 2026-12-07T05:10:50Z through 2026-12-07T05:16:14Z, excluding customer fixture work listed above. Gate 1 remains open pending technical-owner approval; exclude the approval wait from active time. Discovery and later phases have not started.
