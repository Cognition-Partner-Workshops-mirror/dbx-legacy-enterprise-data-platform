# Domain Appendix: `general`
- **Run ID**: `e1-wwi-pass3`
- **Plugin**: `estate-assess@0.3.0` (`aaebf475edd50dea3b22458dbe0ae6b1065002ac`)
- **Estate Input Revision**: `Cognition-Partner-Workshops-mirror/dbx-legacy-enterprise-data-platform@137c0c044ae9f19e3e29f16dabe02a7a863d2fce`
- **Target Reference Revision**: `Cognition-Partner-Workshops-mirror/dbx-sqlserver-ssis-migration@92f6e39d4fcefc6a6b02eaf8464949a89e1382c6`
- **Inventory Status**: Provisional (`provisional: true`; SQL Server + Agent prod fixture reconciled, SSIS/SSAS/Power BI live prod services unavailable)

- **Total assets**: 96
- **Dispositions**: `Migrate`=96
- **Complexity tiers**: `HIGH`=1, `LOW`=85, `MEDIUM`=10

## High / Very High / Undecided / Drifted Assets
| Asset ID | System | Kind | Tier (Score) | Drift | Disposition | Wave / WP |
| --- | --- | --- | --- | --- | --- | --- |
| `sql-oltp:procedure:dataloadsimulation.configuration_applydataloadsimulationprocedures` | `sql-oltp` | `procedure` | `HIGH` (58) | `none` | `Migrate` | W4 / `WP-056` |
