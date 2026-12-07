# Domain Appendix: `shared_reference`
- **Run ID**: `e1-wwi-pass3`
- **Plugin**: `estate-assess@0.3.0` (`aaebf475edd50dea3b22458dbe0ae6b1065002ac`)
- **Estate Input Revision**: `Cognition-Partner-Workshops-mirror/dbx-legacy-enterprise-data-platform@137c0c044ae9f19e3e29f16dabe02a7a863d2fce`
- **Target Reference Revision**: `Cognition-Partner-Workshops-mirror/dbx-sqlserver-ssis-migration@92f6e39d4fcefc6a6b02eaf8464949a89e1382c6`
- **Inventory Status**: Provisional (`provisional: true`; SQL Server + Agent prod fixture reconciled, SSIS/SSAS/Power BI live prod services unavailable)

- **Total assets**: 96
- **Dispositions**: `Migrate`=92, `Refactor`=4
- **Complexity tiers**: `HIGH`=10, `LOW`=78, `MEDIUM`=7, `VERY_HIGH`=1

## High / Very High / Undecided / Drifted Assets
| Asset ID | System | Kind | Tier (Score) | Drift | Disposition | Wave / WP |
| --- | --- | --- | --- | --- | --- | --- |
| `sql-staging:procedure:ref.usp_reportunmappedcodes` | `sql-staging` | `procedure` | `VERY_HIGH` (75) | `none` | `Refactor` | W4 / `WP-046` |
| `sql-staging:procedure:ref.usp_loadcountry` | `sql-staging` | `procedure` | `HIGH` (49) | `none` | `Migrate` | W4 / `WP-045` |
| `sql-staging:procedure:ref.usp_loadfxratedaily` | `sql-staging` | `procedure` | `HIGH` (49) | `none` | `Migrate` | W4 / `WP-045` |
| `sql-staging:procedure:ref.usp_loadpostalformatrule` | `sql-staging` | `procedure` | `HIGH` (49) | `none` | `Migrate` | W4 / `WP-045` |
| `sql-staging:procedure:ref.usp_loadreasoncode` | `sql-staging` | `procedure` | `HIGH` (49) | `none` | `Migrate` | W4 / `WP-045` |
| `sql-staging:procedure:ref.usp_loadregion` | `sql-staging` | `procedure` | `HIGH` (49) | `none` | `Migrate` | W4 / `WP-045` |
| `sql-staging:procedure:ref.usp_loadstatuscode` | `sql-staging` | `procedure` | `HIGH` (49) | `none` | `Migrate` | W4 / `WP-046` |
| `sql-staging:procedure:ref.usp_loadunitofmeasure` | `sql-staging` | `procedure` | `HIGH` (49) | `none` | `Migrate` | W4 / `WP-046` |
| `sql-staging:procedure:ref.usp_loadcodecrosswalk` | `sql-staging` | `procedure` | `HIGH` (46) | `none` | `Migrate` | W4 / `WP-045` |
| `sql-staging:procedure:ref.usp_loadtaxjurisdiction` | `sql-staging` | `procedure` | `HIGH` (46) | `none` | `Migrate` | W4 / `WP-046` |
| `sql-staging:procedure:ref.usp_loaduomconversion` | `sql-staging` | `procedure` | `HIGH` (46) | `none` | `Migrate` | W4 / `WP-046` |
| `ssas-md:other:wwi-ssasmd.dim.city` | `ssas-md` | `other` | `LOW` (0) | `unknown` | `Refactor` | W6 / `WP-082` |
| `ssas-md:other:wwi-ssasmd.dim.date` | `ssas-md` | `other` | `LOW` (0) | `unknown` | `Refactor` | W6 / `WP-082` |
| `ssas-md:other:wwi-ssasmd.dim.employee` | `ssas-md` | `other` | `LOW` (0) | `unknown` | `Refactor` | W6 / `WP-082` |
