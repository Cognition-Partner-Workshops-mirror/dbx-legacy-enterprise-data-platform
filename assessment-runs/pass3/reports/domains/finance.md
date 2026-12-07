# Domain Appendix: `finance`
- **Run ID**: `e1-wwi-pass3`
- **Plugin**: `estate-assess@0.3.0` (`aaebf475edd50dea3b22458dbe0ae6b1065002ac`)
- **Estate Input Revision**: `Cognition-Partner-Workshops-mirror/dbx-legacy-enterprise-data-platform@137c0c044ae9f19e3e29f16dabe02a7a863d2fce`
- **Target Reference Revision**: `Cognition-Partner-Workshops-mirror/dbx-sqlserver-ssis-migration@92f6e39d4fcefc6a6b02eaf8464949a89e1382c6`
- **Inventory Status**: Provisional (`provisional: true`; SQL Server + Agent prod fixture reconciled, SSIS/SSAS/Power BI live prod services unavailable)

- **Total assets**: 133
- **Dispositions**: `Migrate`=122, `Refactor`=10, `Undecided`=1
- **Complexity tiers**: `HIGH`=4, `LOW`=105, `MEDIUM`=18, `VERY_HIGH`=6

## High / Very High / Undecided / Drifted Assets
| Asset ID | System | Kind | Tier (Score) | Drift | Disposition | Wave / WP |
| --- | --- | --- | --- | --- | --- | --- |
| `sql-dw:procedure:integration.usp_publishreportinglayer` | `sql-dw` | `procedure` | `VERY_HIGH` (85) | `none` | `Refactor` | W4 / `WP-054` |
| `sql-dw:procedure:integration.usp_loadfactpayment` | `sql-dw` | `procedure` | `VERY_HIGH` (78) | `none` | `Refactor` | W4 / `WP-054` |
| `sql-dw:procedure:integration.usp_loadfactglposting` | `sql-dw` | `procedure` | `VERY_HIGH` (77) | `none` | `Refactor` | W4 / `WP-054` |
| `sql-dw:procedure:integration.usp_migratestagedtransactiontypedata` | `sql-dw` | `procedure` | `VERY_HIGH` (73) | `none` | `Refactor` | W4 / `WP-054` |
| `sql-oltp:procedure:integration.getpaymentmethodupdates` | `sql-oltp` | `procedure` | `VERY_HIGH` (70) | `none` | `Refactor` | W4 / `WP-054` |
| `sql-oltp:procedure:integration.gettransactiontypeupdates` | `sql-oltp` | `procedure` | `VERY_HIGH` (70) | `none` | `Refactor` | W4 / `WP-054` |
| `sql-staging:procedure:stg.usp_convertcurrencyamounts` | `sql-staging` | `procedure` | `HIGH` (66) | `none` | `Refactor` | W4 / `WP-055` |
| `sql-dw:procedure:integration.usp_migratestagedpaymentmethoddata` | `sql-dw` | `procedure` | `HIGH` (62) | `none` | `Migrate` | W4 / `WP-054` |
| `sql-staging:procedure:ref.usp_loadcurrency` | `sql-staging` | `procedure` | `HIGH` (49) | `none` | `Migrate` | W4 / `WP-054` |
| `sql-staging:procedure:stg.usp_appendincremental_payment` | `sql-staging` | `procedure` | `HIGH` (49) | `none` | `Migrate` | W4 / `WP-054` |
| `sql-agent:etl_job:wwi%20-%20calendar%20close%20verification` | `sql-agent` | `etl_job` | `MEDIUM` (30) | `prod_only` | `Undecided` | W6 / `WP-085` |
| `ssas-md:other:wwi-ssasmd.dim.payment%20method` | `ssas-md` | `other` | `LOW` (0) | `unknown` | `Refactor` | W6 / `WP-082` |
| `ssas-md:other:wwi-ssasmd.dim.transaction%20finalized` | `ssas-md` | `other` | `LOW` (0) | `unknown` | `Refactor` | W6 / `WP-082` |
| `ssas-md:other:wwi-ssasmd.dim.transaction%20type` | `ssas-md` | `other` | `LOW` (0) | `unknown` | `Refactor` | W6 / `WP-082` |
