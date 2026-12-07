# Domain Appendix: `inventory_and_logistics`
- **Run ID**: `e1-wwi-pass3`
- **Plugin**: `estate-assess@0.3.0` (`aaebf475edd50dea3b22458dbe0ae6b1065002ac`)
- **Estate Input Revision**: `Cognition-Partner-Workshops-mirror/dbx-legacy-enterprise-data-platform@137c0c044ae9f19e3e29f16dabe02a7a863d2fce`
- **Target Reference Revision**: `Cognition-Partner-Workshops-mirror/dbx-sqlserver-ssis-migration@92f6e39d4fcefc6a6b02eaf8464949a89e1382c6`
- **Inventory Status**: Provisional (`provisional: true`; SQL Server + Agent prod fixture reconciled, SSIS/SSAS/Power BI live prod services unavailable)

- **Total assets**: 169
- **Dispositions**: `Migrate`=164, `Refactor`=5
- **Complexity tiers**: `HIGH`=6, `LOW`=142, `MEDIUM`=18, `VERY_HIGH`=3

## High / Very High / Undecided / Drifted Assets
| Asset ID | System | Kind | Tier (Score) | Drift | Disposition | Wave / WP |
| --- | --- | --- | --- | --- | --- | --- |
| `sql-dw:procedure:integration.usp_loadfactmovement` | `sql-dw` | `procedure` | `VERY_HIGH` (78) | `none` | `Refactor` | W4 / `WP-051` |
| `sql-staging:procedure:stg.usp_appendincremental_shipment` | `sql-staging` | `procedure` | `VERY_HIGH` (78) | `none` | `Refactor` | W4 / `WP-052` |
| `sql-oltp:procedure:integration.getstockitemupdates` | `sql-oltp` | `procedure` | `VERY_HIGH` (70) | `none` | `Refactor` | W4 / `WP-051` |
| `sql-dw:procedure:integration.usp_loadfactstockholding` | `sql-dw` | `procedure` | `HIGH` (66) | `none` | `Refactor` | W4 / `WP-051` |
| `sql-staging:procedure:work.usp_buildinventorypositiondaily` | `sql-staging` | `procedure` | `HIGH` (56) | `none` | `Migrate` | W4 / `WP-052` |
| `sql-oltp:procedure:warehouse.usp_reconcilecyclecount` | `sql-oltp` | `procedure` | `HIGH` (54) | `none` | `Migrate` | W4 / `WP-051` |
| `sql-oltp:procedure:warehouse.usp_transferstockbetweensites` | `sql-oltp` | `procedure` | `HIGH` (54) | `none` | `Migrate` | W4 / `WP-051` |
| `sql-dw:procedure:integration.usp_loadfactshipment` | `sql-dw` | `procedure` | `HIGH` (49) | `none` | `Migrate` | W4 / `WP-051` |
| `sql-dw:procedure:integration.usp_loadfactdailyinventorysnapshot` | `sql-dw` | `procedure` | `HIGH` (46) | `none` | `Migrate` | W4 / `WP-051` |
| `ssas-md:other:wwi-ssasmd.dim.stock%20item` | `ssas-md` | `other` | `LOW` (0) | `unknown` | `Refactor` | W6 / `WP-082` |
