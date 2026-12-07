# Independent audit findings — E1 pass 2 (`e1-wwi-pass2`)

- **Reviewer:** Devin, fresh session `devin-42fe12c5634146e9af526076f6aeed66` (did not produce the run; read-only; no reasoning transcript from the assessor used except to confirm gate/pack messages).
- **Commissioned by / audited session:** `devin-783dc56390b942d7be930b3d367d2d3f`.
- **Audit candidate:** `Cognition-Partner-Workshops-mirror/dbx-legacy-enterprise-data-platform` @ **`9a5d5ae656a5903d9257ebf1b1868d3f15c2edb5`** (branch `run/e1-wwi-pass2`, PR #2), checked out detached at that SHA for the whole audit.
- **Procedure source:** `dbx-migration-assessment-plugin` tag `v0.2.0` → commit `babdca18ab31bf23269073aa48ae9ce3f78fc1ce`, `plugin/` tree `f7cd3dd4cb99b97ce28dcaa3d80cd22e8065f86d` (verified). Only `plugin/` was used; the session-loaded `estate-assess` plugin was ignored.
- **UTC start / end:** 2026-12-07T05:42:19Z / 2026-12-07T05:51:39Z
- **Result:** **Independent audit NOT passed — 2 High, 4 Medium, 6 Low, 3 Info findings, all open.** The structural validator passes and most counts reproduce exactly; the High findings are in lineage completeness and wave ordering.

## Checks run

| # | Check (brief item / skill procedure) | Result |
| --- | --- | --- |
| 1 | Plugin validator in fresh venv (`jsonschema 4.26.0`, `referencing 0.37.0`), readout P1 | `PASS: 7 inventory documents, production coverage, and evidence citations` |
| 1 | SHA-256 of the 7 inventory JSONs vs `reports/validator-receipt.md` | 7/7 match |
| 1 | Pinned SHAs/trees: legacy `137c0c0…` tree `37c2879…`; target `92f6e39…` tree `6af6140…`; plugin tree `f7cd3dd…` | All resolve and match `run.json`; receipt/brief plugin SHA is malformed (F-04) |
| 1 | Asset / system / kind / depth / disposition / coverage recount (inventory P3–5) | All reproduce (below) |
| 1 | Citation sample: 120 random assets, every `#L` file source | Asset name on cited line 279/279; source checksum = SHA-256 of whole file 132/132 |
| 1 | Benchmark recall/precision on comparable IDs | **Not run** — no independent truth set supplied to the auditor |
| 2 | Gate receipts vs original session messages (access-verify P6, dbx-assess P4–6) | `Gate 1 approved` event `event-01a24eef5eaa7f299d3a4d7039ffb568`; `Gate 2 approved` event `event-01a24efc484677e2a6b4749e1800ee7b`; pack event `event-01a24efe54147cf6a69423889505dbd1` — all confirmed. Reviewed commits `8c9584d` (05:16:31Z) and `88aaaa7` (05:30:13Z) precede approvals (05:17Z, 05:31Z). Gate-2 reviewed files (`dba-pack/`, `gate2-plan.md`, `gate2-samples.md`, `estate.yaml`) unchanged from `88aaaa7` to candidate. Post-Gate-1 intake change: F-05 |
| 2 | Phase order / waits | discover → first pass → plan → Gate 2 → pack prep → pack intake → deeper review → dispositions → samples → readout, per `05_progress.md` and commit times. Pack `input_pin` = `88aaaa7`. No production connection seen |
| 2 | Budget | Phase estimates within caps, but metered ACUs contradict the estimates (F-03) |
| 3 | Prod pack: 23 files' SHA-256 and row counts vs manifest (prod-pack P2–6) | 23/23 SHA match, 23/23 row counts match; CRLF kept in every CSV (`exports/.gitattributes`: `prod-pack/*.csv -text whitespace=cr-at-eol`); manifest SHA `975fc2f1…` matches reconciliation; 14 `missing_exports` |
| 3 | Identity match recomputed from rows | Pack 829 SQL object rows (oltp 257, dw 312, staging 260); local 828; matched 827; pack-only 2 (`sales.usp_GetOrderActivityCount`, `sales.vw_OrderActivitySummary`); local-only 1 (`website.SearchForStockItemsByTags`). Manifest `catalog_snapshot_review.matched_identities: 829` is overstated; the run correctly ignored it |
| 3 | Module hash comparison | Same 343 (oltp 100, dw 146, staging 97), differ 1. **Match example:** `Application.AddRoleMemberIfNonexistent` local `5CB2F53A…4504` = pack `5CB2F53A…4504`. **Differ example:** `Integration.GetLastETLCutoffTime` local `6698E3B4…1CE6` (`exports/sqlserver/wwi-dw.jsonl#L180`) vs pack `DB22D4AC…68B6` (`exports/prod-pack/wwi-dw_deployed_objects.csv#L165`) |
| 3 | Alias, redaction, usage classes, Agent | Aliases msdb/WideWorldImporters/WideWorldImportersDW/WideWorldImportersStaging fit the owner message. Synthetic usage (450 + 360 rows) labelled `synthetic_fixture`; all 1,547 assets `usage_tier: unknown`, `source: none`, so they are excluded. `agent_history.csv` is header-only and `complete: false`, giving `drift: unknown` and no zero use. One deployed job (`WWI - Calendar Close Verification`, schedule disabled, `active_start_date 20261207`) is flagged `calendar_sensitive`. 12 pinned jobs have `prod: false` from the owner-confirmed `WWI - %` listing. No literals, bodies, commands or identities found in the CSVs I sampled |
| 4 | Lineage slice from 3 independently chosen pinned sources plus every caller of one function (lineage P2–5) | Numbers below; F-01, F-02 |
| 4 | Lineage integrity | All 8,085 `from` are asset IDs; non-placeholder `to` all in inventory; 2,704 unresolved placeholders unique, none in coverage; 0 duplicate (from,to,type,method); `contains` (270) excluded from wave ordering; `fan_in/fan_out` reproduce exactly with the run's rule (non-inferred, includes `contains`); `unresolved_refs` reproduce exactly |
| 4 | Top-reach rechecks (`priority-lineage-review.md`) | 3 assets `deep`; findings plausible against pinned sources; the "AS" false call is noted but those rows were left in (F-02) |
| 5 | Dispositions / waves (disposition-waves P3–6) | Retire = 0 (correct: no complete usage window). 72 HIGH (gate-2 tier counts LOW 1265 / MEDIUM 205 / HIGH 72 / VERY_HIGH 0): every highest issue is medium (15 pts), so no R5 blocker floor applies and Migrate is consistent. Every asset is in exactly 1 of 140 packages; asset↔package↔wave agree; 0 package deps unresolved or in the same/later wave; 0 order violations across non-inferred resolved edges; **89 violations across inferred resolved edges (F-07)**. 4 sample packages `is_sample: true` (WP-036/062/072/107). All 140 packages have P50 = P90 = 0 and an "Uncalibrated effort" risk, and no report sums them (F-11 on the `basis` label). Desk check: 130/1292 = 10.1% default spot-check and 72 HIGH reviewed, labelled "not independent" |
| 6 | Sample templates, receipts, Databricks history (sample-verify P2–6) | All 8 template SHA-256s match `sample-evidence.json`. Final-round Databricks statements re-read (GET, read-only): S-01 `[11,…,'1,11,66','24cd29dc…']` and S-04 `[9,…,'6937fc1b…']` match the receipts. Query history for 05:10–05:42Z: 25 statements on warehouse `6dc4b80538621b7b`, all `SELECT` (13) or `DESCRIBE` (12), all FINISHED. No DDL/DML. `devin_dev.assess_e1_wwi_pass2` does not exist, so no persistent writes. F-06, F-08, F-12 |
| 7 | Reports vs machine documents | estate-overview, migration-plan, run-summary, open-questions and domain headers checked. Every number reproduces: 1,547; 8,085; 2,704; system table; 863/0/0/5; 829/827; 343/1; dispositions 1292/1/18/236; wave/package table (20 waves, 140 packages); 38 cycles; 14 gaps; depth 3/503/1041; Q-001…Q-009 all rendered with owner, status, blocks and affected IDs. Every report has the run ID and revision |
| 7 | Legacy `validation/static/run_all_checks.py` | 17 failures, all `[forbidden-content]` in `assessment-runs/pass2/*` (owner-accepted known issue D-011; test not changed). The Gate 2 message said 10; the count grew as run files were added |

## Independent calculations

| Quantity | Recomputed | Published |
| --- | --- | --- |
| Assets total / by system | 1,547; agent 82, dw 337, oltp 420, pbi 4, ssas 14, ssis 420, staging 270 | same |
| Depth | deep 3, parsed 1,041, inventory 503 | same |
| Dispositions | Migrate 1,292 (R6), Undecided 236, Repoint 18 (R4: 14 SSAS, 4 PBI), Refactor 1 (`application.people`, agent rule) | same |
| Production-confirmed IDs | 868 = 829 SQL objects + 36 schemas (oltp 14, dw 16, staging 6) + 3 Agent (job, schedule, step) | 868 |
| Coverage | assessed 863 + unresolved 5 = 868; disjoint; equals the `presence.prod == true` set exactly; `prod_objects: null`, `provisional: true` | same |
| Presence/drift | none 343, definition_differs 1, nonprod_only 1, unknown 1,202 (prod null 666, prod true 524, prod false 12) | consistent with reconciliation |
| Assessed group by depth | parsed 614, inventory 246, deep 3 | not stated (see F-10) |
| Lineage | 8,085 edges: calls 2,621, reads 2,371, depends_on 1,617, writes 1,169, contains 270, schedules 37; parsed 4,332, inferred 3,045, declared 708; unresolved 2,704 | same |
| Unresolved composition | system objects 849 (`sp_addextendedproperty` 715, `sys.*` ≈130); failed/partial fragment markers 621; multi-part names 462; dynamic/variable 237; keyword tokens 203 (`AS` 110, `Count` 60, `Date` 33); cursor names 150; other single-part names 130 (e.g. `ON`, `STRING_SPLIT`, CTE names); temp tables 51; withheld Agent step 1 | not broken down |
| Pack identity | 829 rows / 827 matched / 2 pack-only / 1 local-only | same (manifest summary 829 is wrong) |
| Hashes | 343 same / 1 differ | same |
| Metered ACUs, audited session | **11.17** (`acus_consumed` from the Devin session API at 2026-12-07T05:42:15Z; session still running; includes customer-side setup) | **37.0 estimated**, "no actual ACU meter" |

**Lineage slice.** I picked these sources myself, not from the emitted edges: `sqlserver/procedures/facts/Integration.usp_LoadFactSale.sql`, `sqlserver/views/Report.vw_DailySalesTrend.sql`, and `sqlserver/staging/functions/stg.ufn_CleanString.sql` with all 17 pinned files that call it. True relation keys come from reading the sources. Local relations (temp tables, CTEs, cursors) are not counted.

| Source | True keys | Emitted resolved, correct | Missed | Notes |
| --- | ---: | ---: | ---: | --- |
| usp_LoadFactSale | 18 (7 calls L67–575; 8 reads: Dimension Customer/Stock Item/Salesperson/City/Sales Channel/Promotion, Fact Load Hold L362, Fact.Sale L457; 3 writes: Dimension.Customer L308, Fact Load Hold L337, Fact.Sale L439) | 18 (all parsed/high) | 0 | Right direction. 3 cross-database synonym reads (`stg.SalesInvoiceLine/Header`, `stg.ExchangeRateDaily`) correctly unresolved. 6 local relations wrongly emitted as unresolved (`#SaleWork` ×3, `ranked`, `reject_cursor` ×2) |
| vw_DailySalesTrend | 3 reads (L49, L101, L103) | 3 (L49 is `inferred/medium`) | 0 | CTE `rolled` emitted as an unresolved read (L100) |
| Callers → stg.ufn_CleanString | 17 calls | 0 | 17 | No edges into any function in the estate (F-01) |
| **Total** | **38** | **21** | **17** | **Recall 21/38 = 55.3%** (20/38 = 52.6% with the inferred edge excluded per lineage P4); **precision of emitted resolved edges 21/21 = 100%**; 7 local-relation false unresolved rows in the slice |

## Findings

All findings are **open**. Owning unit in brackets.

### F-01 — High — Function calls are missing from lineage [assess-lineage]
- **Evidence:** 0 edges in `inventory/lineage.json` point to any of the 27 `function` assets, and all 27 have `metrics.fan_in = 0` in `inventory/assets.json`. `stg.ufn_CleanString` is called in 17 pinned procedures at `137c0c0`. Examples: `sqlserver/reference/ref.usp_LoadCountry.sql` L67/L69, `sqlserver/staging/procedures/stg.usp_AppendIncremental_Payment.sql` L67/L80/L81, `stg.usp_ConformCityForDimension.sql` L134–L208, `stg.usp_TruncateAndReload_Customer.sql` L119–L144, `stg.usp_NormalizeAddress.sql` L104–L105. Its own header (L5–6) names its callers.
- **Impact:** Recall on my slice drops to 55%. Fan-in, the complexity "links" factor, the downstream-reach priority ranking and package grouping undercount every function. Gate 2 scored S-01 as "LOW (0)" with structural impact (`reports/gate2-samples.md` L5), yet 17 procedures use it. This breaks lineage P1 (sweep SQL dependencies) and the inventory requirement that fan metrics count resolved links.
- **Fix:** Find scalar and table-valued function calls in expressions, emit `calls` edges, then recompute metrics, scores, reach and waves.

### F-02 — Medium — Unresolved count is inflated by local relations and parser tokens [assess-lineage]
- **Evidence:** Of 2,704 unresolved edges: 203 are SQL keyword or function tokens (`AS` 110, `Count` 60, `Date` 33), 150 are cursor names (`reject_cur` 54, `dq_cur` 20, …), 51 are temp tables (`#SaleWork`, …), and some are CTE names (`rolled`, lineage-evidence for `Report.vw_DailySalesTrend.sql` L100; `ranked`, `Integration.usp_LoadFactSale.sql` L259). Another 849 are system objects, 715 of them `sp_addextendedproperty`. `reports/priority-lineage-review.md` L7–9 calls "AS" a parser false positive, but the rows remain.
- **Impact:** `reports/estate-overview.md` L7 says "2,704 references remain unresolved", and Q-005 prioritization uses that figure. At least 404 rows (keywords + cursors + temp tables), and up to 1,253 including system catalogs, are not migration dependencies. This breaks lineage P3: "Treat CTE aliases and temporary relations as local".
- **Fix:** Classify or remove local relations and tokens. Report system and utility references as a separate class. Re-render the count.

### F-03 — Medium — Spend is reported as a 37 ACU estimate; the meter shows 11.17 [dbx-assess / assess-readout P5]
- **Evidence:** `reports/run-summary.md` L5 says "37.0 of 60 estimated ACUs recorded; no actual ACU meter". `inventory/_state/run.json` L25–26 has `"meter": "estimate", "used_acu": 37.0`. The Devin session API reports `acus_consumed: 11.17` for `devin-783dc563…` at 05:42:15Z, including setup. dbx-assess Specifications: "Use Devin's usage API if you already have access." `.assessment/05_progress.md` L42 marks `deeper_review/remaining_definition_expansion` as `skipped_budget` "to preserve planning, sample and audit budget". Only 3 of 1,547 assets reached `deep`.
- **Impact:** The estimate is about 3.3× the metered value. The budget skip, and the limited deeper review it caused, is not supported by metered spend. I cannot tell whether the original session had access to the usage API (see "Checks not possible").
- **Fix:** Record the metered value with its source, and re-evaluate the `skipped_budget` decision.

### F-04 — Medium — Plugin SHA in the validator receipt and audit brief is malformed [assess-readout]
- **Evidence:** `reports/validator-receipt.md` L3 and `reports/audit-brief.md` L8 give `babdca18ab31bf23269073aa48e9ce3f78fc1ce`, which has 39 hex characters and does not resolve. The tag points to `babdca18ab31bf23269073aa48ae9ce3f78fc1ce`, which `run.json` L18 and `.assessment/00_context.md` L8 record correctly.
- **Impact:** The pinned procedure revision in the validator provenance cannot be resolved as written. Readout Specifications require the exact input revision in each report.
- **Fix:** Correct both files.

### F-05 — Low — Intake scope changed after Gate 1 approval without fresh approval [assess-access-verify / dbx-assess]
- **Evidence:** Gate 1 approved `8c9584d` (`.assessment/gate1-approval.md`). During discovery, `92ca8e1` (05:19:06Z) and `ba0f614` (05:19:26Z) changed `estate.yaml`: `sqlserver/reference/` added to `wwi-staging`, `sqlserver/control/` moved from `wwi-oltp` to `wwi-dw`/`wwi-staging`, and `database_aliases` added. The intake SHA-256 went from `0dc9220f…` (approved) to `2da6bc7d…` (`05_progress.md` discover row). D-007 calls these label corrections.
- **Impact:** Access-verify P6 asks for fresh approval when the material under review changes and a re-probe when scope changes. Gate 2 (`88aaaa7`) later covered the corrected intake, so the risk is low. Discovery itself ran on unapproved scope.

### F-06 — Medium — Sample "parity" compares two re-implementations, not the legacy objects [assess-sample-verify]
- **Evidence:** All 4 SQL Server templates (`reports/sample-sql/S-0n-sqlserver.sql`) are inline CTE/VALUES rewrites. `verification-spec.json` `legacy_ref` says "local T-SQL equivalent…", and the run never invoked `stg.ufn_CleanString`, `Integration.usp_LoadFactSale` or `Report.vw_DailySalesTrend`. I compared the rewrites to the sources. S-01 matches the function except NUL handling (case 12 excluded, disclosed). S-03 matches `usp_LoadFactSale` L251–259. S-04 matches view L25–91 apart from F-12.
- **Impact:** `reports/estate-overview.md` L13 lists "4 of 4 bounded checks passed" as the strongest verification. What passed is agreement between two agent-written queries on synthetic rows, not "the matched source" (sample-verify P4). The "synthetic fixture parity only" labelling is accurate.
- **Fix:** State this limit in the overview. Where possible, run the deployed legacy function/view on the local fixture with the same VALUES input.

### F-07 — High — Wave order ignores real dependencies tagged `inferred` [assess-disposition-waves / assess-lineage]
- **Evidence:** 89 resolved `inferred` edges put a prerequisite in a later wave than its dependent, affecting 65 dependents. I verified one by hand: `wwi-dw:view:report.vw_dailysalestrend` (wave 15) reads `wwi-dw:table:aggregate.daily%20sales%20summary` (wave 16) at `Report.vw_DailySalesTrend.sql` L49 (`exports/source/lineage-evidence.jsonl#L2398`). Others: `etl.usp_AssertRowCountReconciliation` (wave 2) reads `etl.PackageExecution` (wave 14) and `etl.RowCountAudit` (wave 15); `Integration.usp_RefreshAggregateSupplierPerformance` (19) reads `Aggregate.Supplier Performance` (20). `plan-migration.py` L40–41 skips `method == "inferred"` when building the order graph.
- **Impact:** Disposition-waves Specifications: "Check that each dependency can be met before or within its wave." The published waves schedule consumers before inputs, including on the Daily Sales path that the overview recommends reviewing first. Unresolved/inferred links must at least be listed as prerequisites or risks; here they are silently dropped from ordering.
- **Fix:** Order on resolved inferred edges as well, or list each of the 89 as an explicit package prerequisite or risk.

### F-08 — Low — Earlier sample rounds are missing from evidence; spec names targets that never existed [assess-sample-verify]
- **Evidence:** Databricks history shows three rounds of 4 DESCRIBE + 4 SELECT (05:37:56–05:38:00Z, 05:39:13–05:39:14Z, 05:39:28–05:39:30Z), all SUCCEEDED. `reports/sample-evidence.json` keeps only the last round's 8 statement IDs. `05_progress.md` L44 mentions "One intermediate aggregate formatting attempt". The earlier rounds returned the same hashes with different aggregate formats (none, then pipe-delimited). `verification-spec.json` `target` values (e.g. L33 `devin_dev.assess_e1_wwi_pass2.s01_clean_string`) name objects that were never created; the schema does not exist.
- **Impact:** Sample-verify P5 asks to include failures and retries. The `target` field reads as if tables exist.

### F-09 — Low — No recorded check of whether SSIS is being shut down before R6 [assess-disposition-waves P3]
- **Evidence:** All 420 SSIS assets are `Migrate`/`R6-default`. R5 includes "an ETL tool being shut down", and the skill's What's Needed says "Find tools planned for removal". `.assessment/06_decisions.md` has no entry on SSIS retirement, while `01_target_profile.md` L6 describes a Lakeflow replacement.
- **Fix:** Record the owner's decision on SSIS retirement and re-run R5/R6.

### F-10 — Low — "assessed" coverage includes 246 inventory-depth assets [assess-inventory P5]
- **Evidence:** Of 863 `coverage.assessed` IDs: parsed 614, inventory 246, deep 3. P5 says "assessed when the agreed first-pass inventory checks are complete", but no record defines those checks for catalog-only kinds (sequences, schemas, roles).
- **Fix:** Document the criterion, or move those assets to another group.

### F-11 — Low — Effort `basis: "tier_defaults"` contradicts the uncalibrated placeholders [assess-disposition-waves P6]
- **Evidence:** All 140 packages have `{"acu_p50":0,"acu_p90":0,"basis":"tier_defaults"}` (e.g. `work-packages.json` L37) together with the risk "Uncalibrated effort: zero values are schema placeholders". No tier defaults were applied.
- **Fix:** Use a basis value or note that says "uncalibrated".

### F-12 — Low — S-04 rounding can hide decimal differences in the moving average [assess-sample-verify P3]
- **Evidence:** In both S-04 templates, `rolling_net_sales` is `CAST(ROUND(AVG(...),2) AS DECIMAL(18,2))` before hashing. The legacy view (L86–91) returns an unrounded `AVG`. The spec tolerance `{"abs":0.01}` is never used because the comparison is an exact hash of pre-rounded values.
- **Impact:** `gate2-samples.md` says not to normalize away differences the tests are meant to detect.

### F-13 — Info — Role-grant exports contain only default `public` grants
- **Evidence:** `wwi-oltp|dw|staging_role_grants.csv` are byte-identical: 228 rows, all `public`, 226 on `sys` objects. The manifest marks them `complete: true`. The inventory has 21 role assets with no grant evidence from the pack. No conclusion in the reports relies on these files.

### F-14 — Info — Manifest identity summary is wrong
- **Evidence:** `exports/prod-pack/manifest.json` `catalog_snapshot_review.matched_identities: 829`; the rows give 827. The run handled this correctly (Q-009, reconciliation `manifest_identity_discrepancy`). Kept here for the owner's record only.

### F-15 — Info — Legacy static check failure count grew from 10 to 17
- **Evidence:** All 17 failures are `[forbidden-content]` in run files. This matches the owner-accepted known issue; the test is unchanged.

## Checks not possible

- **Recall/precision against a benchmark:** no independent truth set was supplied, so not run. Lineage figures above cover a 38-key slice only.
- **SQL Server side of samples and the module-hash method:** connecting to SQL Server was forbidden, so I could not re-run the SQL Server templates or recompute `module_sha256` (`sqlserver-nvarchar-stored-bytes@1`) from stored definitions. I compared the hashes as delivered. There is no SQL Server execution proof (statement IDs or logs) in the evidence.
- **Pack provenance:** I cannot verify that the pack came from a separate "production" instance rather than the same loopback fixture; I rely on the owner message. Redaction was spot-checked, not exhaustively scanned.
- **Original session's access to the usage API:** I cannot tell whether `devin-783dc563…` had the session/usage tools, so F-03 may be a tooling gap rather than an omission. The metered value is a live snapshot of a still-running session.
- **Databricks query text:** history redacts it (`<REDACTED>`). I used statement type, results (GET) and statement IDs instead.
- **Full lineage review:** beyond the slice and the 89 order violations, I did not check every edge's direction. I did not review SSIS data-flow XML edges or SSAS/PBI metadata against sources.
- **Desk-check content:** `disposition-desk-check.json` lists what was reviewed but not per-row outcomes, so I could not re-perform the 10% spot-check decisions.

## Return path

The reviewer had no write route; this file goes back to the lead for placement at `assessment-runs/pass2/reports/audit-findings.md`. Each finding should be fixed by its owning unit, the affected reports regenerated, and the validator rerun.
