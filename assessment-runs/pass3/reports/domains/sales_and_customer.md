# Domain Appendix: `sales_and_customer`
- **Run ID**: `e1-wwi-pass3`
- **Plugin**: `estate-assess@0.3.0` (`aaebf475edd50dea3b22458dbe0ae6b1065002ac`)
- **Estate Input Revision**: `Cognition-Partner-Workshops-mirror/dbx-legacy-enterprise-data-platform@137c0c044ae9f19e3e29f16dabe02a7a863d2fce`
- **Target Reference Revision**: `Cognition-Partner-Workshops-mirror/dbx-sqlserver-ssis-migration@92f6e39d4fcefc6a6b02eaf8464949a89e1382c6`
- **Inventory Status**: Provisional (`provisional: true`; SQL Server + Agent prod fixture reconciled, SSIS/SSAS/Power BI live prod services unavailable)

- **Total assets**: 442
- **Dispositions**: `Migrate`=429, `Refactor`=8, `Repoint`=2, `Undecided`=3
- **Complexity tiers**: `HIGH`=21, `LOW`=362, `MEDIUM`=54, `VERY_HIGH`=5

## High / Very High / Undecided / Drifted Assets
| Asset ID | System | Kind | Tier (Score) | Drift | Disposition | Wave / WP |
| --- | --- | --- | --- | --- | --- | --- |
| `sql-dw:procedure:integration.usp_loadfactsale` | `sql-dw` | `procedure` | `VERY_HIGH` (78) | `none` | `Refactor` | W1 / `WP-007` |
| `sql-staging:procedure:stg.usp_deduplicateorderline` | `sql-staging` | `procedure` | `VERY_HIGH` (75) | `none` | `Refactor` | W4 / `WP-050` |
| `sql-staging:procedure:stg.usp_truncateandreload_customer` | `sql-staging` | `procedure` | `VERY_HIGH` (75) | `none` | `Refactor` | W4 / `WP-050` |
| `sql-staging:procedure:work.usp_matchpaymentstoinvoices` | `sql-staging` | `procedure` | `VERY_HIGH` (74) | `none` | `Refactor` | W4 / `WP-050` |
| `sql-oltp:procedure:integration.getcustomerupdates` | `sql-oltp` | `procedure` | `VERY_HIGH` (70) | `none` | `Refactor` | W4 / `WP-048` |
| `sql-oltp:procedure:sales.usp_assigncustomersegments` | `sql-oltp` | `procedure` | `HIGH` (65) | `none` | `Refactor` | W4 / `WP-048` |
| `sql-dw:procedure:integration.usp_migratestagedcustomerdatav2` | `sql-dw` | `procedure` | `HIGH` (63) | `none` | `Migrate` | W1 / `WP-006` |
| `sql-dw:procedure:integration.usp_loadbridgecustomerbuyinggroup` | `sql-dw` | `procedure` | `HIGH` (62) | `none` | `Migrate` | W4 / `WP-047` |
| `sql-oltp:procedure:loyalty.usp_redeemloyaltypoints` | `sql-oltp` | `procedure` | `HIGH` (54) | `none` | `Migrate` | W4 / `WP-048` |
| `sql-oltp:procedure:sales.usp_applypromotiontoorder` | `sql-oltp` | `procedure` | `HIGH` (54) | `none` | `Migrate` | W4 / `WP-048` |
| `sql-oltp:procedure:website.recordcoldroomtemperatures` | `sql-oltp` | `procedure` | `HIGH` (54) | `none` | `Migrate` | W4 / `WP-049` |
| `sql-dw:procedure:integration.usp_loadfactorder` | `sql-dw` | `procedure` | `HIGH` (52) | `none` | `Migrate` | W4 / `WP-047` |
| `sql-dw:procedure:integration.usp_deduplicatefactsale` | `sql-dw` | `procedure` | `HIGH` (49) | `none` | `Migrate` | W4 / `WP-047` |
| `sql-dw:procedure:integration.usp_loadfactwebsession` | `sql-dw` | `procedure` | `HIGH` (49) | `none` | `Migrate` | W4 / `WP-047` |
| `sql-dw:procedure:integration.usp_migratestagedcustomercategorydata` | `sql-dw` | `procedure` | `HIGH` (49) | `none` | `Migrate` | W4 / `WP-047` |
| `sql-staging:procedure:stg.usp_appendincremental_orderline` | `sql-staging` | `procedure` | `HIGH` (49) | `none` | `Migrate` | W4 / `WP-049` |
| `sql-staging:procedure:stg.usp_appendincremental_saleline` | `sql-staging` | `procedure` | `HIGH` (49) | `none` | `Migrate` | W4 / `WP-049` |
| `sql-staging:procedure:stg.usp_deduplicatecustomer` | `sql-staging` | `procedure` | `HIGH` (49) | `none` | `Migrate` | W4 / `WP-049` |
| `sql-dw:procedure:application.configuration_populatelargesaletable` | `sql-dw` | `procedure` | `HIGH` (46) | `none` | `Migrate` | W4 / `WP-047` |
| `sql-dw:procedure:integration.usp_loadfactcreditnote` | `sql-dw` | `procedure` | `HIGH` (46) | `none` | `Migrate` | W4 / `WP-047` |
| `sql-dw:procedure:integration.usp_loadfactloyaltypoints` | `sql-dw` | `procedure` | `HIGH` (46) | `none` | `Migrate` | W4 / `WP-047` |
| `sql-dw:procedure:integration.usp_refreshaggregatepromotioneffectiveness` | `sql-dw` | `procedure` | `HIGH` (46) | `none` | `Migrate` | W4 / `WP-048` |
| `sql-oltp:procedure:website.invoicecustomerorders` | `sql-oltp` | `procedure` | `HIGH` (46) | `none` | `Migrate` | W4 / `WP-049` |
| `sql-oltp:procedure:website.recordvehicletemperature` | `sql-oltp` | `procedure` | `HIGH` (46) | `none` | `Migrate` | W4 / `WP-049` |
| `sql-staging:procedure:stg.usp_conformcustomersegmentfordimension` | `sql-staging` | `procedure` | `HIGH` (46) | `none` | `Migrate` | W4 / `WP-049` |
| `ssas-md:semantic_model:wwi-ssasmd.wide%20world%20importers` | `ssas-md` | `semantic_model` | `HIGH` (43) | `unknown` | `Refactor` | W6 / `WP-082` |
| `sql-oltp:procedure:sales.usp_getorderactivitycount` | `sql-oltp` | `procedure` | `MEDIUM` (30) | `prod_only` | `Undecided` | W6 / `WP-085` |
| `sql-oltp:view:sales.vw_orderactivitysummary` | `sql-oltp` | `view` | `MEDIUM` (30) | `prod_only` | `Undecided` | W6 / `WP-085` |
| `pbi-reports:report:wwi-salesorders` | `pbi-reports` | `report` | `MEDIUM` (23) | `unknown` | `Repoint` | W6 / `WP-083` |
| `pbi-reports:report:wwidw-sales` | `pbi-reports` | `report` | `MEDIUM` (23) | `unknown` | `Repoint` | W6 / `WP-083` |
| `sql-oltp:procedure:website.searchforstockitemsbytags` | `sql-oltp` | `procedure` | `LOW` (18) | `nonprod_only` | `Undecided` | W6 / `WP-085` |
| `ssas-md:other:wwi-ssasmd.dim.customer` | `ssas-md` | `other` | `LOW` (0) | `unknown` | `Refactor` | W6 / `WP-082` |
