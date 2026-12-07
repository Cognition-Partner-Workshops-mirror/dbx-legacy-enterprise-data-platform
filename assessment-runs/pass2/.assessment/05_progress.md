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

Gate 1 released at 2026-12-07T05:17Z; [owner approval](gate1-approval.md) covers revision `8c9584df4e4a073c35ae566f31430a13caa25cd3`. The gap after evidence close is not active time.

| Unit | Status | Start / end (UTC) | Input/checksum | Output/checksum | ACU start/end and meter | Exceptions |
| --- | --- | --- | --- | --- | --- | --- |
| discover/exports | running | 2026-12-07T05:17:56Z / — | [approved intake](../estate.yaml), SHA-256 `0dc9220f848a06472cce789daea44f21c23f9cb857433edce358ac5f33b41294` | Pending | 2.5 / — (estimate) | No production, repo-only downstream artifacts. |
| discover/exports | done | 2026-12-07T05:17:56Z / 2026-12-07T05:19:54Z | [corrected intake](../estate.yaml), SHA-256 `2da6bc7d819c4b5181a1ca353fdc250b356a1485af920fc38ce099f899ab1633` | [System manifests](../exports/manifest.json), [checksums](../inventory/_state/units/discover-exports.json) | 2.5 / 7.5 (estimate) | 1,206 pinned files, not asset count; 270 OLTP, 328 DW, 266 staging reader-visible catalog records. No deployed completeness claim. |
| first_pass/inventory + first_pass/lineage | running | 2026-12-07T05:19:54Z / — | [System manifests](../exports/manifest.json) | Pending | 7.5 / — (estimate) | Mechanical breadth only. |
| first_pass/inventory + first_pass/lineage | done | 2026-12-07T05:19:54Z / 2026-12-07T05:23:48Z | [System manifests](../exports/manifest.json) | [Checkpoint](../reports/first-pass-checkpoint.md), [checksums](../inventory/_state/units/first-pass.json) | 7.5 / 15.5 (estimate) | Notify-only: 1,542 assets, 8,082 edge records (2,705 unresolved), 12 declared jobs. No deployed-completeness claim. |
| plan/scoring + plan/production-pack + plan/samples | running | 2026-12-07T05:23:48Z / — | [First-pass inventory](../inventory/assets.json) and [checkpoint](../reports/first-pass-checkpoint.md) | Pending | 15.5 / — (estimate) | Plan only; no deeper review, pack request or sample execution. |
| plan/scoring + plan/production-pack + plan/samples | done | 2026-12-07T05:23:48Z / 2026-12-07T05:29:59Z | [First-pass inventory](../inventory/assets.json) and [checkpoint](../reports/first-pass-checkpoint.md) | [Gate 2 proposal](../reports/gate2-plan.md), [checksums](../inventory/_state/units/gate2-plan.json) | 15.5 / 18.5 (estimate) | 1,542 provisional scores, four unrun sample proposals. Awaiting current Gate 2 approval; two-week clock not started. |

Gate 2 released at 2026-12-07T05:31Z; [owner approval](gate2-approval.md) covers `88aaaa76945e48f16af571809b5d8b1af1bfe127`. The two-week clock starts at approval. The production-pack wait is not active work.

| Unit | Status | Start / end (UTC) | Input | Output | ACU start/end and meter | Exceptions |
| --- | --- | --- | --- | --- | --- | --- |
| pack_intake/preparation | done | 2026-12-07T05:31:39Z / 2026-12-07T05:32:05Z | [Approved plan](../reports/gate2-plan.md) | [DBA intake checkpoint](../reports/dba-pack-intake.md), [checksums](../inventory/_state/units/pack-preparation.json) | 18.5 / 19.0 (estimate) | Owner will send attachments; no eligibility checks started. |

DBA attachments received 2026-12-07T05:33Z, event `event-01a24efe54147cf6a69423889505dbd1`. The approval-to-receipt pause is not assessment effort. [Post-Gate-2 unit receipts](../inventory/_state/units/post-gate2.json) carry input and output digests. Earlier approved outputs retain their historical digests against the Gate 1/Gate 2 revision, not against superseding inventory.

| Unit | Status | UTC start / end | Cumulative estimated ACUs | Exception |
| --- | --- | --- | --- | --- |
| pack_intake/eligibility + reconciliation | done | 2026-12-07T05:33:56Z / 2026-12-07T05:35:25Z | 19 / 21.5 (estimate) | 24 original attachments; 14 manifest gaps; observed usage unavailable. A manifest summary and canonical identity comparison disagree (829 rows vs 827 local identity matches). Pack normalization and connection exceptions are fixture-only. |
| deeper_review/lineage | done | 2026-12-07T05:35:25Z / 2026-12-07T05:35:55Z | 21.5 / 25.5 (estimate) | Top three by graph reach reviewed to source. Remaining rows retain first-pass depth. |
| deeper_review/remaining_definition_expansion | skipped_budget | — / — | 25.5 / 25.5 (estimate) | Limited deeper work to a bounded priority tranche to preserve planning, sample and audit budget. This is not full definition coverage. |
| dispositions/waves | done | 2026-12-07T05:35:55Z / 2026-12-07T05:36:56Z | 25.5 / 29.5 (estimate) | Draft only; no retirement. Structural cycle groups do not establish runnable cutover order. |
| samples/verification | done | 2026-12-07T05:37:50Z / 2026-12-07T05:39:30Z | 29.5 / 34.5 (estimate) | Four passes on bounded synthetic cases only. No real-data parity, observed queries, workload execution or materialized objects. One intermediate aggregate formatting attempt failed and was corrected; per-engine elapsed time is not conversion ACU. |
| dispositions/effort_feedback_and_desk_check | done | 2026-12-07T05:39:30Z / 2026-12-07T05:40:15Z | 34.5 / 35 (estimate) | Sample engine timing recorded. P50/P90 remain uncalibrated because no full conversions or measured ACUs were available. |
| readout/report | done | 2026-12-07T05:40:15Z / 2026-12-07T05:41:03Z | 35 / 37 (estimate) | Published draft generated from the verified inventory. Independent audit not started. |

Independent audit: pending fresh-session handoff. [Audit brief](../reports/audit-brief.md). No final delivery or independent audit pass is claimed.

## Independent audit and reconciliation

The 37.0 ACU cumulative estimate above is historical and **superseded**, not blended with the meter. The previous budget-skip decision is withdrawn: the corrected budget allowed a five-definition expansion selected by non-inferred downstream reach. Eight definitions in total are now deep; remaining definitions retain first-pass depth by scope, not an exhausted budget.

| Devin v3 session API snapshot (`acus_consumed`) | Session updated_at (UTC) | Metered ACUs |
| --- | --- | ---: |
| Assessment `devin-783dc56390b942d7be930b3d367d2d3f` | 2026-12-07T05:42:15Z (stale) | 15.51 |
| Independent audit and recheck `devin-42fe12c5634146e9af526076f6aeed66` | 2026-12-07T06:05:32Z | 12.09 |
| **Metered snapshot total (audit child counted once)** | Owner-supplied snapshots | **27.60 / 60** |

No per-phase meter deltas are available. These snapshots leave 32.40 ACUs against the cap; the assessment snapshot's `updated_at` is stale, so the total is not a final session tally. Historical phase estimates are not added to the current snapshots.

| Closure phase | Status | UTC start / end (2026-12-07) | ACUs |
| --- | --- | --- | --- |
| Independent audit of `9a5d5ae` | failed | 05:42:19 / 05:51:39 | Included in the metered child total |
| Lineage, disposition ordering and deeper-review remediation | done | 05:54:14 / 05:56:55 | 2.0 estimated after snapshot |
| Sample follow-up (overlaps lineage) | done; S-04 failed comparison | 05:56:08 / 05:56:22 | 0.5 estimated after snapshot |
| Operator audit closure reporting and validation | done | 05:56:55 / 05:59:26 | 1.0 historical estimate |
| Independent recheck of `badc3c3` | PASS (conditional) | 06:03:04 / 06:05:08 | Included in the metered child total; no separate phase delta |
| Recheck publication and validator rerun | done | 06:06:06 / 06:06:59 | No separate metered delta |

[Verbatim original audit](../reports/audit-findings.md), [independent recheck](../reports/audit-recheck.md) and [finding closure register](../reports/audit-remediation.md). The original failed verdict is preserved. The same independent reviewer conditionally passed the bounded recheck; the open findings are F-05, F-09 and F-13–F-15.
