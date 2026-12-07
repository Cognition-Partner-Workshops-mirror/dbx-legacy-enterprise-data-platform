# Domain Appendix: `platform_and_control`
- **Run ID**: `e1-wwi-pass3`
- **Plugin**: `estate-assess@0.3.0` (`aaebf475edd50dea3b22458dbe0ae6b1065002ac`)
- **Estate Input Revision**: `Cognition-Partner-Workshops-mirror/dbx-legacy-enterprise-data-platform@137c0c044ae9f19e3e29f16dabe02a7a863d2fce`
- **Target Reference Revision**: `Cognition-Partner-Workshops-mirror/dbx-sqlserver-ssis-migration@92f6e39d4fcefc6a6b02eaf8464949a89e1382c6`
- **Inventory Status**: Provisional (`provisional: true`; SQL Server + Agent prod fixture reconciled, SSIS/SSAS/Power BI live prod services unavailable)

- **Total assets**: 294
- **Dispositions**: `Migrate`=278, `Refactor`=16
- **Complexity tiers**: `HIGH`=18, `LOW`=215, `MEDIUM`=49, `VERY_HIGH`=12

## High / Very High / Undecided / Drifted Assets
| Asset ID | System | Kind | Tier (Score) | Drift | Disposition | Wave / WP |
| --- | --- | --- | --- | --- | --- | --- |
| `sql-dw:procedure:integration.usp_rekeylatearrivingdimensions` | `sql-dw` | `procedure` | `VERY_HIGH` (88) | `none` | `Refactor` | W4 / `WP-042` |
| `sql-staging:procedure:err.usp_logrejectedrows` | `sql-staging` | `procedure` | `VERY_HIGH` (88) | `none` | `Refactor` | W4 / `WP-042` |
| `sql-dw:procedure:etl.usp_evaluatedataqualityrules` | `sql-dw` | `procedure` | `VERY_HIGH` (85) | `none` | `Refactor` | W4 / `WP-040` |
| `sql-dw:procedure:integration.usp_ensureunknownmembers` | `sql-dw` | `procedure` | `VERY_HIGH` (85) | `none` | `Refactor` | W4 / `WP-041` |
| `sql-dw:procedure:integration.usp_rebuildcolumnstoreindexes` | `sql-dw` | `procedure` | `VERY_HIGH` (85) | `none` | `Refactor` | W4 / `WP-042` |
| `sql-staging:procedure:err.usp_purgerejectedrows` | `sql-staging` | `procedure` | `VERY_HIGH` (85) | `none` | `Refactor` | W4 / `WP-042` |
| `sql-staging:procedure:etl.usp_evaluatedataqualityrules` | `sql-staging` | `procedure` | `VERY_HIGH` (85) | `none` | `Refactor` | W4 / `WP-042` |
| `sql-dw:procedure:integration.usp_applyfactcorrections` | `sql-dw` | `procedure` | `VERY_HIGH` (77) | `none` | `Refactor` | W4 / `WP-041` |
| `sql-staging:procedure:stg.usp_normalizeaddress` | `sql-staging` | `procedure` | `VERY_HIGH` (74) | `none` | `Refactor` | W4 / `WP-043` |
| `sql-dw:procedure:integration.usp_enrichinferredmembers` | `sql-dw` | `procedure` | `VERY_HIGH` (73) | `none` | `Refactor` | W4 / `WP-041` |
| `sql-oltp:procedure:integration.getcityupdates` | `sql-oltp` | `procedure` | `VERY_HIGH` (70) | `none` | `Refactor` | W4 / `WP-042` |
| `sql-oltp:procedure:integration.getemployeeupdates` | `sql-oltp` | `procedure` | `VERY_HIGH` (70) | `none` | `Refactor` | W4 / `WP-042` |
| `sql-staging:procedure:stg.usp_translatesourcecodes` | `sql-staging` | `procedure` | `HIGH` (66) | `none` | `Refactor` | W4 / `WP-043` |
| `sql-staging:procedure:etl.usp_logrejectedrecordset` | `sql-staging` | `procedure` | `HIGH` (64) | `none` | `Refactor` | W4 / `WP-043` |
| `sql-dw:procedure:integration.usp_loadbridgeemployeeterritory` | `sql-dw` | `procedure` | `HIGH` (62) | `none` | `Migrate` | W4 / `WP-041` |
| `sql-dw:procedure:integration.usp_migratestagedreturnreasondata` | `sql-dw` | `procedure` | `HIGH` (62) | `none` | `Migrate` | W4 / `WP-041` |
| `sql-dw:procedure:etl.usp_logrejectedrecordset` | `sql-dw` | `procedure` | `HIGH` (61) | `none` | `Refactor` | W4 / `WP-040` |
| `sql-dw:procedure:integration.populatedatedimensionforyear` | `sql-dw` | `procedure` | `HIGH` (56) | `none` | `Migrate` | W4 / `WP-041` |
| `sql-dw:procedure:integration.usp_populatedatedimensionrange` | `sql-dw` | `procedure` | `HIGH` (56) | `none` | `Migrate` | W4 / `WP-041` |
| `sql-dw:procedure:etl.usp_purgecontrolhistory` | `sql-dw` | `procedure` | `HIGH` (51) | `none` | `Migrate` | W4 / `WP-040` |
| `sql-staging:function:stg.ufn_standardizephone` | `sql-staging` | `function` | `HIGH` (51) | `none` | `Migrate` | W3 / `WP-038` |
| `sql-staging:function:stg.ufn_standardizepostalcode` | `sql-staging` | `function` | `HIGH` (51) | `none` | `Migrate` | W3 / `WP-038` |
| `sql-staging:procedure:etl.usp_purgecontrolhistory` | `sql-staging` | `procedure` | `HIGH` (51) | `none` | `Migrate` | W4 / `WP-043` |
| `sql-oltp:procedure:integration.usp_enqueueoutboundchanges` | `sql-oltp` | `procedure` | `HIGH` (49) | `none` | `Refactor` | W4 / `WP-042` |
| `sql-staging:procedure:work.usp_queuelatearrivingdimensions` | `sql-staging` | `procedure` | `HIGH` (49) | `none` | `Migrate` | W4 / `WP-044` |
| `sql-dw:procedure:etl.usp_logerror` | `sql-dw` | `procedure` | `HIGH` (48) | `none` | `Migrate` | W4 / `WP-040` |
| `sql-staging:procedure:etl.usp_logerror` | `sql-staging` | `procedure` | `HIGH` (48) | `none` | `Migrate` | W4 / `WP-043` |
| `sql-dw:procedure:integration.usp_loadfactreturn` | `sql-dw` | `procedure` | `HIGH` (46) | `none` | `Migrate` | W4 / `WP-041` |
| `sql-staging:procedure:stg.usp_truncateandreload_geography` | `sql-staging` | `procedure` | `HIGH` (46) | `none` | `Migrate` | W4 / `WP-043` |
| `sql-staging:procedure:work.usp_buildproductcrosswalk` | `sql-staging` | `procedure` | `HIGH` (46) | `none` | `Migrate` | W4 / `WP-043` |
| `sql-dw:procedure:integration.getlastetlcutofftime` | `sql-dw` | `procedure` | `MEDIUM` (33) | `definition_differs` | `Migrate` | W4 / `WP-040` |
