# Independent audit brief — E1 pass 2

Run `e1-wwi-pass2`; original assessment session `devin-783dc56390b942d7be930b3d367d2d3f`. This is the handoff brief for the independent audit of `9a5d5ae656a5903d9257ebf1b1868d3f15c2edb5`. See the [verbatim findings](audit-findings.md) for its result.

## Immutable inputs and scope

- Check out the exact pushed **audit-candidate SHA supplied by the lead** on [run PR #2](https://github.com/Cognition-Partner-Workshops-mirror/dbx-legacy-enterprise-data-platform/pull/2). Verify the [pinned plugin validator receipt](validator-receipt.md) against that checkout. Do not use a moving branch tip after audit work starts.
- Legacy definitions: `137c0c044ae9f19e3e29f16dabe02a7a863d2fce`. Migration target context: `92f6e39d4fcefc6a6b02eaf8464949a89e1382c6`, read-only. Plugin: tag `v0.2.0`, `babdca18ab31bf23269073aa48ae9ce3f78fc1ce`; use its `plugin/` folder only.
- SQL Server OLTP/DW/staging, SQL Agent, SSIS, SSAS Multidimensional and Power BI. Exclude Oracle, other assessment runs and target deployment. The pack is a DBA-designated production fixture, not a real deployed estate census. Do not connect to production or query live workloads for the audit.

## Recalculate and report

1. **`assess-readout` Procedures 1, 6–7; `assess-inventory` Procedures 3–5:** rerun the plugin validator from the README, recalculate asset/system/depth/coverage counts, reconcile samples of line citations and exact hashes, distinguish unknown coverage from a measured zero. If the evaluator can supply independent truth, compute recall and precision on comparable IDs; otherwise say not run.
2. **`assess-access-verify` Procedure 6; `dbx-assess` Procedures 4–6:** verify both approval receipts and reviewed SHAs, phase order, the pack wait and budget limits. Check that later commands stayed within the approved fixture route.
3. **`assess-prod-pack` Procedures 2–6:** independently compare raw attachment checksums, rows and identities; check alias, redaction, metadata-vs-usage classes, header-only Agent history and partial evidence. Verify a matching and differing module hash, and compare the fixture row count with the more limited named match summary.
4. **`assess-lineage` Procedures 2–5:** choose pinned source files independently, trace resolved and unresolved examples, direction and proof. Check rechecked top-reach dependencies, no containment-as-execution, and any structural cycle assumptions. Audit a small slice against direct source and report numerator/denominator where reproducible.
5. **`assess-disposition-waves` Procedures 3–6:** verify retirement safety, owner holds, mappings, dependency waves and shared cutovers; inspect default and risk decisions. Check that uncalibrated effort is not presented as cost.
6. **`assess-sample-verify` Procedures 2–6:** independently inspect all four SQL templates and aggregate-only receipts; check query scope, equal filters, type normalization, keys, tolerances and excluded behaviours. Verify the synthetic-only distinction and lack of persistent writes. Report omitted checks (including if statement history cannot be accessed) separately.
7. Review the generated reports against the machine documents. The legacy forbidden-content failure is owner-accepted as a known issue; do not change the test.

## Findings handoff

Write Markdown at `assessment-runs/pass2/reports/audit-findings.md` on an owner-authorized route, or return it to the lead to place there. Include reviewer/session, exact candidate SHA, UTC start/end, checks, independent calculations, each finding's severity and evidence, and checks not possible. Do not change the audited inventory; return fixes to its owning unit. For final validation, the assessment operator records each finding as open/fixed, links the correction, and regenerates affected reports.
