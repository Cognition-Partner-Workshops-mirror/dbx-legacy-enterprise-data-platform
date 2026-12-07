# Domain Appendix: `procurement`
- **Run ID**: `e1-wwi-pass3`
- **Plugin**: `estate-assess@0.3.0` (`aaebf475edd50dea3b22458dbe0ae6b1065002ac`)
- **Estate Input Revision**: `Cognition-Partner-Workshops-mirror/dbx-legacy-enterprise-data-platform@137c0c044ae9f19e3e29f16dabe02a7a863d2fce`
- **Target Reference Revision**: `Cognition-Partner-Workshops-mirror/dbx-sqlserver-ssis-migration@92f6e39d4fcefc6a6b02eaf8464949a89e1382c6`
- **Inventory Status**: Provisional (`provisional: true`; SQL Server + Agent prod fixture reconciled, SSIS/SSAS/Power BI live prod services unavailable)

- **Total assets**: 104
- **Dispositions**: `Migrate`=99, `Refactor`=5
- **Complexity tiers**: `HIGH`=3, `LOW`=82, `MEDIUM`=16, `VERY_HIGH`=3

## High / Very High / Undecided / Drifted Assets
| Asset ID | System | Kind | Tier (Score) | Drift | Disposition | Wave / WP |
| --- | --- | --- | --- | --- | --- | --- |
| `sql-dw:procedure:integration.usp_loadfactpurchase` | `sql-dw` | `procedure` | `VERY_HIGH` (78) | `none` | `Refactor` | W4 / `WP-053` |
| `sql-dw:procedure:integration.usp_loadfactsupplierpayment` | `sql-dw` | `procedure` | `VERY_HIGH` (77) | `none` | `Refactor` | W4 / `WP-053` |
| `sql-oltp:procedure:integration.getsupplierupdates` | `sql-oltp` | `procedure` | `VERY_HIGH` (70) | `none` | `Refactor` | W4 / `WP-053` |
| `sql-staging:procedure:stg.usp_normalizesupplier` | `sql-staging` | `procedure` | `HIGH` (56) | `none` | `Migrate` | W4 / `WP-053` |
| `sql-staging:procedure:stg.usp_truncateandreload_supplier` | `sql-staging` | `procedure` | `HIGH` (49) | `none` | `Migrate` | W4 / `WP-053` |
| `sql-dw:procedure:integration.usp_loadfactpurchasereceipt` | `sql-dw` | `procedure` | `HIGH` (46) | `none` | `Migrate` | W4 / `WP-053` |
| `ssas-md:other:wwi-ssasmd.dim.purchase%20finalized` | `ssas-md` | `other` | `LOW` (0) | `unknown` | `Refactor` | W6 / `WP-082` |
| `ssas-md:other:wwi-ssasmd.dim.supplier` | `ssas-md` | `other` | `LOW` (0) | `unknown` | `Refactor` | W6 / `WP-082` |
