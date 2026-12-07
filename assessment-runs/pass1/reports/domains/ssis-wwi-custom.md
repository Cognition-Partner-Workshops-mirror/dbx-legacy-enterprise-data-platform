# Domain appendix: ssis-wwi-custom

Run e1-wwi-pass1 · legacy input 137c0c044ae9f19e3e29f16dabe02a7a863d2fce

Records: 339. Owner role: technical owner. Scope, runtime evidence and unresolved relationships vary by asset.

## WWI_Orchestration.Master_Customer_Sync.Count Merge Candidates

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.count%20merge%20candidates. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L315](../../exports/discovery/ssis-wwi-custom-git.jsonl#L315).
Resolved: depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.identity%20resolution. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Customer_Sync.Customer Extract

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.customer%20extract. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L304](../../exports/discovery/ssis-wwi-custom-git.jsonl#L304).
Resolved: calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_customeraddress; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_customermaster; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_geography; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_customersegments; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_people; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.start%20batch. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Customer_Sync.Customer Extract Retry

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.customer%20extract%20retry. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L305](../../exports/discovery/ssis-wwi-custom-git.jsonl#L305).
Resolved: calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_customeraddress; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_customermaster; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.increment%20extract%20attempt. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Customer_Sync.Customer Mart Build

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.customer%20mart%20build. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L312](../../exports/discovery/ssis-wwi-custom-git.jsonl#L312).
Resolved: calls → ssis-wwi-custom:package:wwi_customer360.c360_build_customerprofile; calls → ssis-wwi-custom:package:wwi_customer360.c360_build_loyaltyoverlay; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.customer%20support%20dimensions. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Customer_Sync.Customer Mart Publish

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.customer%20mart%20publish. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L313](../../exports/discovery/ssis-wwi-custom-git.jsonl#L313).
Resolved: calls → ssis-wwi-custom:package:wwi_customer360.c360_publish_segments; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.customer%20mart%20build. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Customer_Sync.Customer Screen

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.customer%20screen. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L309](../../exports/discovery/ssis-wwi-custom-git.jsonl#L309).
Resolved: calls → ssis-wwi-custom:package:wwi_dataquality.dq_customer_screen; calls → ssis-wwi-custom:package:wwi_dataquality.dq_referential_screen; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.count%20merge%20candidates. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Customer_Sync.Customer Stage

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.customer%20stage. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L307](../../exports/discovery/ssis-wwi-custom-git.jsonl#L307).
Resolved: calls → ssis-wwi-custom:package:wwi_staging.stg_load_customer; calls → ssis-wwi-custom:package:wwi_staging.stg_load_customeraddress; calls → ssis-wwi-custom:package:wwi_staging.stg_load_employee; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.customer%20extract; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.customer%20extract%20retry. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Customer_Sync.Customer Support Dimensions

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.customer%20support%20dimensions. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L311](../../exports/discovery/ssis-wwi-custom-git.jsonl#L311).
Resolved: calls → ssis-wwi-custom:package:wwi_dimensions.dim_load_city; calls → ssis-wwi-custom:package:wwi_dimensions.dim_load_customercategory; calls → ssis-wwi-custom:package:wwi_dimensions.dim_load_customersegment; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.regional%20customer%20dimensions. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Customer_Sync.Customer Sync Escalation

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.customer%20sync%20escalation. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L314](../../exports/discovery/ssis-wwi-custom-git.jsonl#L314).
Resolved: calls → ssis-wwi-custom:package:wwi_errorhandling.err_notify_operations; calls → ssis-wwi-custom:package:wwi_errorhandling.err_route_rejectedrows; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.count%20merge%20candidates; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.customer%20extract%20retry. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Customer_Sync.End Batch

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.end%20batch. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L316](../../exports/discovery/ssis-wwi-custom-git.jsonl#L316).
Resolved: depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.customer%20mart%20publish; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.customer%20sync%20escalation. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Customer_Sync.Identity Resolution

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.identity%20resolution. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L308](../../exports/discovery/ssis-wwi-custom-git.jsonl#L308).
Resolved: calls → ssis-wwi-custom:package:wwi_staging.stg_work_customerdedup; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.customer%20stage. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Customer_Sync.Increment Extract Attempt

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.increment%20extract%20attempt. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L306](../../exports/discovery/ssis-wwi-custom-git.jsonl#L306).
Resolved: depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.customer%20extract. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Customer_Sync.Regional Customer Dimensions

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.regional%20customer%20dimensions. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L310](../../exports/discovery/ssis-wwi-custom-git.jsonl#L310).
Resolved: calls → ssis-wwi-custom:package:wwi_dimensions.dim_apac_load_customer; calls → ssis-wwi-custom:package:wwi_dimensions.dim_eu_load_customer; calls → ssis-wwi-custom:package:wwi_dimensions.dim_na_load_customer; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.customer%20screen. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Customer_Sync.Start Batch

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.start%20batch. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L303](../../exports/discovery/ssis-wwi-custom-git.jsonl#L303).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Daily_ETL.Aggregates

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.aggregates. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L227](../../exports/discovery/ssis-wwi-custom-git.jsonl#L227).
Resolved: calls → ssis-wwi-custom:package:wwi_aggregates.agg_refresh_dailyinventoryhealth; calls → ssis-wwi-custom:package:wwi_aggregates.agg_refresh_dailysalessummary; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.facts. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Daily_ETL.Customer 360 Build

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.customer%20360%20build. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L231](../../exports/discovery/ssis-wwi-custom-git.jsonl#L231).
Resolved: calls → ssis-wwi-custom:package:wwi_customer360.c360_build_churnflags; calls → ssis-wwi-custom:package:wwi_customer360.c360_build_customerprofile; calls → ssis-wwi-custom:package:wwi_customer360.c360_build_loyaltyoverlay; calls → ssis-wwi-custom:package:wwi_customer360.c360_build_rollingmetrics; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.inventory%20mart; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.procurement%20mart; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.sales%20mart. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Daily_ETL.Customer 360 Publish

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.customer%20360%20publish. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L232](../../exports/discovery/ssis-wwi-custom-git.jsonl#L232).
Resolved: calls → ssis-wwi-custom:package:wwi_customer360.c360_publish_segments; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.customer%20360%20build. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Daily_ETL.Data Quality

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.data%20quality. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L220](../../exports/discovery/ssis-wwi-custom-git.jsonl#L220).
Resolved: calls → ssis-wwi-custom:package:wwi_dataquality.dq_customer_screen; calls → ssis-wwi-custom:package:wwi_dataquality.dq_invoiceline_screen; calls → ssis-wwi-custom:package:wwi_dataquality.dq_orderline_screen; calls → ssis-wwi-custom:package:wwi_dataquality.dq_payment_screen; calls → ssis-wwi-custom:package:wwi_dataquality.dq_rule_engine; calls → ssis-wwi-custom:package:wwi_dataquality.dq_supplier_screen; calls → ssis-wwi-custom:package:wwi_dataquality.dq_threshold_gate; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.stage%20work%20tables. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Daily_ETL.Dimensions

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.dimensions. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L225](../../exports/discovery/ssis-wwi-custom-git.jsonl#L225).
Resolved: calls → ssis-wwi-custom:package:wwi_dimensions.dim_apac_load_customer; calls → ssis-wwi-custom:package:wwi_dimensions.dim_eu_load_customer; calls → ssis-wwi-custom:package:wwi_dimensions.dim_load_city; calls → ssis-wwi-custom:package:wwi_dimensions.dim_load_customercategory; calls → ssis-wwi-custom:package:wwi_dimensions.dim_load_customersegment; calls → ssis-wwi-custom:package:wwi_dimensions.dim_load_employee; calls → ssis-wwi-custom:package:wwi_dimensions.dim_load_productcategory; calls → ssis-wwi-custom:package:wwi_dimensions.dim_load_promotion; calls → ssis-wwi-custom:package:wwi_dimensions.dim_load_salesperson; calls → ssis-wwi-custom:package:wwi_dimensions.dim_load_salesterritory; calls → ssis-wwi-custom:package:wwi_dimensions.dim_load_stockitem; calls → ssis-wwi-custom:package:wwi_dimensions.dim_load_supplier; calls → ssis-wwi-custom:package:wwi_dimensions.dim_load_vendorcontract; calls → ssis-wwi-custom:package:wwi_dimensions.dim_na_load_customer; calls → ssis-wwi-custom:package:wwi_dimensions.dim_rekey_latearriving; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.reference%20refresh. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Daily_ETL.End Batch

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.end%20batch. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L236](../../exports/discovery/ssis-wwi-custom-git.jsonl#L236).
Resolved: depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.failure%20handling; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.reconcile%20row%20counts. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Daily_ETL.Extract Oracle

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.extract%20oracle. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L208](../../exports/discovery/ssis-wwi-custom-git.jsonl#L208).
Resolved: calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_apaging; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_apinvoicehdr; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_apinvoiceline; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_appayment; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_appaymentapply; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_codetranslation; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_costcenter; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_currency; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_customeraddress; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_customermaster; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_fxratedaily; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_geography; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_gljournalline; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_paymentterms; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_producthierarchy; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_productmaster; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_purchaseorderhdr; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_purchaseorderline; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_receiptline; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_suppliermaster; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_taxrate; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_vendorcontract; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.initialise%20attempt%20counter; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.restart%20recovery. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Daily_ETL.Extract Oracle Retry

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.extract%20oracle%20retry. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L213](../../exports/discovery/ssis-wwi-custom-git.jsonl#L213).
Resolved: calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_apaging; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_apinvoicehdr; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_apinvoiceline; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_appayment; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_appaymentapply; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_codetranslation; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_costcenter; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_currency; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_customeraddress; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_customermaster; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_fxratedaily; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_geography; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_gljournalline; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_paymentterms; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_producthierarchy; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_productmaster; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_purchaseorderhdr; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_purchaseorderline; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_receiptline; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_suppliermaster; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_taxrate; calls → ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_vendorcontract; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.extract%20retry%20driver. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Daily_ETL.Extract Retry Driver

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.extract%20retry%20driver. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L212](../../exports/discovery/ssis-wwi-custom-git.jsonl#L212).
Resolved: calls → ssis-wwi-custom:package:wwi_errorhandling.err_retry_failedsteps; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.record%20extract%20attempt. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Daily_ETL.Extract SQL Server

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.extract%20sql%20server. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L209](../../exports/discovery/ssis-wwi-custom-git.jsonl#L209).
Resolved: calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_cities; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_creditnotes; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_customersegments; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_customertransactions; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_invoicelines; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_invoices; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_orderlines; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_orders; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_paymentmethods; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_people; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_promotions; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_returns; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_salesterritories; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_shipmentlines; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_shipments; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_stockitems; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_stockmovements; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_stocktransfers; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_suppliertransactions; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_transactiontypes; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_websessions; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.extract%20oracle. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Daily_ETL.Extract SQL Server Retry

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.extract%20sql%20server%20retry. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L214](../../exports/discovery/ssis-wwi-custom-git.jsonl#L214).
Resolved: calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_cities; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_creditnotes; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_customersegments; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_customertransactions; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_invoicelines; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_invoices; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_orderlines; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_orders; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_paymentmethods; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_people; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_promotions; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_returns; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_salesterritories; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_shipmentlines; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_shipments; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_stockitems; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_stockmovements; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_stocktransfers; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_suppliertransactions; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_transactiontypes; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_websessions; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.extract%20oracle%20retry. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Daily_ETL.Facts

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.facts. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L226](../../exports/discovery/ssis-wwi-custom-git.jsonl#L226).
Resolved: calls → ssis-wwi-custom:package:wwi_facts.fact_apac_load_sale; calls → ssis-wwi-custom:package:wwi_facts.fact_dedup_sale; calls → ssis-wwi-custom:package:wwi_facts.fact_eu_load_sale; calls → ssis-wwi-custom:package:wwi_facts.fact_load_creditnote; calls → ssis-wwi-custom:package:wwi_facts.fact_load_customertransaction; calls → ssis-wwi-custom:package:wwi_facts.fact_load_dailyinventorysnapshot; calls → ssis-wwi-custom:package:wwi_facts.fact_load_dailysalessnapshot; calls → ssis-wwi-custom:package:wwi_facts.fact_load_glposting; calls → ssis-wwi-custom:package:wwi_facts.fact_load_loyaltypoints; calls → ssis-wwi-custom:package:wwi_facts.fact_load_movement; calls → ssis-wwi-custom:package:wwi_facts.fact_load_order; calls → ssis-wwi-custom:package:wwi_facts.fact_load_orderfulfilment; calls → ssis-wwi-custom:package:wwi_facts.fact_load_payment; calls → ssis-wwi-custom:package:wwi_facts.fact_load_purchase; calls → ssis-wwi-custom:package:wwi_facts.fact_load_purchasereceipt; calls → ssis-wwi-custom:package:wwi_facts.fact_load_return; calls → ssis-wwi-custom:package:wwi_facts.fact_load_shipment; calls → ssis-wwi-custom:package:wwi_facts.fact_load_stockholding; calls → ssis-wwi-custom:package:wwi_facts.fact_load_supplierpayment; calls → ssis-wwi-custom:package:wwi_facts.fact_load_suppliertransaction; calls → ssis-wwi-custom:package:wwi_facts.fact_load_transaction; calls → ssis-wwi-custom:package:wwi_facts.fact_load_websession; calls → ssis-wwi-custom:package:wwi_facts.fact_na_load_sale; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.dimensions. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Daily_ETL.Failure Handling

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.failure%20handling. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L234](../../exports/discovery/ssis-wwi-custom-git.jsonl#L234).
Resolved: calls → ssis-wwi-custom:package:wwi_errorhandling.err_handle_packagefailure; calls → ssis-wwi-custom:package:wwi_errorhandling.err_notify_operations; calls → ssis-wwi-custom:package:wwi_errorhandling.err_reconcile_rowcounts; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.data%20quality; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.extract%20oracle%20retry; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.extract%20retry%20driver; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.extract%20sql%20server%20retry; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.record%20extract%20attempt. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Daily_ETL.File Quarantine

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.file%20quarantine. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L217](../../exports/discovery/ssis-wwi-custom-git.jsonl#L217).
Resolved: calls → ssis-wwi-custom:package:wwi_errorhandling.err_quarantine_badfiles; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.file%20screen. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Daily_ETL.File Screen

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.file%20screen. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L216](../../exports/discovery/ssis-wwi-custom-git.jsonl#L216).
Resolved: calls → ssis-wwi-custom:package:wwi_dataquality.dq_file_screen; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.extract%20sql%20server; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.extract%20sql%20server%20retry. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Daily_ETL.Increment Extract Attempt

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.increment%20extract%20attempt. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L210](../../exports/discovery/ssis-wwi-custom-git.jsonl#L210).
Resolved: depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.extract%20oracle; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.extract%20sql%20server. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Daily_ETL.Initialise Attempt Counter

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.initialise%20attempt%20counter. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L207](../../exports/discovery/ssis-wwi-custom-git.jsonl#L207).
Resolved: depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.start%20batch. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Daily_ETL.Inventory Mart

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.inventory%20mart. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L229](../../exports/discovery/ssis-wwi-custom-git.jsonl#L229).
Resolved: calls → ssis-wwi-custom:package:wwi_inventory.inv_load_cyclecountvariance; calls → ssis-wwi-custom:package:wwi_inventory.inv_load_dailysnapshot; calls → ssis-wwi-custom:package:wwi_inventory.inv_load_replenishment; calls → ssis-wwi-custom:package:wwi_inventory.inv_load_stocktransfer; calls → ssis-wwi-custom:package:wwi_inventory.inv_reconcile_onhand; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.aggregates. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Daily_ETL.Procurement Mart

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.procurement%20mart. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L230](../../exports/discovery/ssis-wwi-custom-git.jsonl#L230).
Resolved: calls → ssis-wwi-custom:package:wwi_procurement.prc_export_supplierstatement; calls → ssis-wwi-custom:package:wwi_procurement.prc_load_contractcompliance; calls → ssis-wwi-custom:package:wwi_procurement.prc_load_purchasespend; calls → ssis-wwi-custom:package:wwi_procurement.prc_load_receiptmatching; calls → ssis-wwi-custom:package:wwi_procurement.prc_load_supplierscorecard; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.aggregates. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Daily_ETL.Publish Reporting Layer

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.publish%20reporting%20layer. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L233](../../exports/discovery/ssis-wwi-custom-git.jsonl#L233).
Resolved: calls → ssis-wwi-custom:package:wwi_aggregates.agg_publish_reportinglayer; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.customer%20360%20publish. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Daily_ETL.Reconcile Row Counts

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.reconcile%20row%20counts. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L235](../../exports/discovery/ssis-wwi-custom-git.jsonl#L235).
Resolved: depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.publish%20reporting%20layer. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Daily_ETL.Record Extract Attempt

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.record%20extract%20attempt. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L211](../../exports/discovery/ssis-wwi-custom-git.jsonl#L211).
Resolved: depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.increment%20extract%20attempt. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Daily_ETL.Reference Refresh

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.reference%20refresh. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L224](../../exports/discovery/ssis-wwi-custom-git.jsonl#L224).
Resolved: calls → ssis-wwi-custom:package:wwi_referencedata.ref_load_codetranslation; calls → ssis-wwi-custom:package:wwi_referencedata.ref_load_currency; calls → ssis-wwi-custom:package:wwi_referencedata.ref_load_unknownmembers; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.referential%20rescreen. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Daily_ETL.Referential Rescreen

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.referential%20rescreen. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L223](../../exports/discovery/ssis-wwi-custom-git.jsonl#L223).
Resolved: calls → ssis-wwi-custom:package:wwi_dataquality.dq_referential_screen; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.reject%20routing. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Daily_ETL.Referential Screen

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.referential%20screen. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L221](../../exports/discovery/ssis-wwi-custom-git.jsonl#L221).
Resolved: calls → ssis-wwi-custom:package:wwi_dataquality.dq_referential_screen; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.data%20quality. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Daily_ETL.Reject Routing

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.reject%20routing. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L222](../../exports/discovery/ssis-wwi-custom-git.jsonl#L222).
Resolved: calls → ssis-wwi-custom:package:wwi_dataquality.dq_reject_reprocess; calls → ssis-wwi-custom:package:wwi_errorhandling.err_route_rejectedrows; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.referential%20screen. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Daily_ETL.Restart Recovery

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.restart%20recovery. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L215](../../exports/discovery/ssis-wwi-custom-git.jsonl#L215).
Resolved: calls → ssis-wwi-custom:package:wwi_errorhandling.err_retry_failedsteps; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.initialise%20attempt%20counter. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Daily_ETL.Sales Mart

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.sales%20mart. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L228](../../exports/discovery/ssis-wwi-custom-git.jsonl#L228).
Resolved: calls → ssis-wwi-custom:package:wwi_sales.sls_apac_load_commission; calls → ssis-wwi-custom:package:wwi_sales.sls_eu_load_commission; calls → ssis-wwi-custom:package:wwi_sales.sls_export_partnerfeed; calls → ssis-wwi-custom:package:wwi_sales.sls_load_promotionredemption; calls → ssis-wwi-custom:package:wwi_sales.sls_load_quotaattainment; calls → ssis-wwi-custom:package:wwi_sales.sls_na_load_commission; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.aggregates. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Daily_ETL.Stage Load

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.stage%20load. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L218](../../exports/discovery/ssis-wwi-custom-git.jsonl#L218).
Resolved: calls → ssis-wwi-custom:package:wwi_staging.stg_load_apinvoice; calls → ssis-wwi-custom:package:wwi_staging.stg_load_costcenter; calls → ssis-wwi-custom:package:wwi_staging.stg_load_currency; calls → ssis-wwi-custom:package:wwi_staging.stg_load_customer; calls → ssis-wwi-custom:package:wwi_staging.stg_load_customeraddress; calls → ssis-wwi-custom:package:wwi_staging.stg_load_employee; calls → ssis-wwi-custom:package:wwi_staging.stg_load_geography; calls → ssis-wwi-custom:package:wwi_staging.stg_load_gljournal; calls → ssis-wwi-custom:package:wwi_staging.stg_load_loyaltyledger; calls → ssis-wwi-custom:package:wwi_staging.stg_load_order; calls → ssis-wwi-custom:package:wwi_staging.stg_load_partnersale; calls → ssis-wwi-custom:package:wwi_staging.stg_load_payment; calls → ssis-wwi-custom:package:wwi_staging.stg_load_product; calls → ssis-wwi-custom:package:wwi_staging.stg_load_promotionandterritory; calls → ssis-wwi-custom:package:wwi_staging.stg_load_purchaseorder; calls → ssis-wwi-custom:package:wwi_staging.stg_load_returnandcredit; calls → ssis-wwi-custom:package:wwi_staging.stg_load_sale; calls → ssis-wwi-custom:package:wwi_staging.stg_load_shipment; calls → ssis-wwi-custom:package:wwi_staging.stg_load_stockitem; calls → ssis-wwi-custom:package:wwi_staging.stg_load_stockmovement; calls → ssis-wwi-custom:package:wwi_staging.stg_load_supplier; calls → ssis-wwi-custom:package:wwi_staging.stg_load_taxandterms; calls → ssis-wwi-custom:package:wwi_staging.stg_load_vendorcontract; calls → ssis-wwi-custom:package:wwi_staging.stg_load_websession; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.file%20quarantine; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.file%20screen. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Daily_ETL.Stage Work Tables

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.stage%20work%20tables. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L219](../../exports/discovery/ssis-wwi-custom-git.jsonl#L219).
Resolved: calls → ssis-wwi-custom:package:wwi_staging.stg_work_customerdedup; calls → ssis-wwi-custom:package:wwi_staging.stg_work_inventoryposition; calls → ssis-wwi-custom:package:wwi_staging.stg_work_paymentmatch; calls → ssis-wwi-custom:package:wwi_staging.stg_work_productcrosswalk; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.stage%20load. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Daily_ETL.Start Batch

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.start%20batch. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L206](../../exports/discovery/ssis-wwi-custom-git.jsonl#L206).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_File_Ingestion.Archive Files

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_file_ingestion.archive%20files. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L336](../../exports/discovery/ssis-wwi-custom-git.jsonl#L336).
Resolved: calls → ssis-wwi-custom:package:wwi_maintenance.mnt_archive_processedfiles; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_file_ingestion.file%20stage. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_File_Ingestion.Carrier And Catalog

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_file_ingestion.carrier%20and%20catalog. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L332](../../exports/discovery/ssis-wwi-custom-git.jsonl#L332).
Resolved: calls → ssis-wwi-custom:package:wwi_ingest_files.ing_file_carrierscan; calls → ssis-wwi-custom:package:wwi_ingest_files.ing_file_fxoverride; calls → ssis-wwi-custom:package:wwi_ingest_files.ing_file_suppliercatalog; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_file_ingestion.partner%20drops. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_File_Ingestion.Count Expected Files Missing

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_file_ingestion.count%20expected%20files%20missing. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L330](../../exports/discovery/ssis-wwi-custom-git.jsonl#L330).
Resolved: depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_file_ingestion.start%20batch. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_File_Ingestion.End Batch

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_file_ingestion.end%20batch. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L338](../../exports/discovery/ssis-wwi-custom-git.jsonl#L338).
Resolved: depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_file_ingestion.archive%20files. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_File_Ingestion.End Batch With Warnings

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_file_ingestion.end%20batch%20with%20warnings. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L339](../../exports/discovery/ssis-wwi-custom-git.jsonl#L339).
Resolved: depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_file_ingestion.missing%20file%20notice. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_File_Ingestion.File Screen

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_file_ingestion.file%20screen. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L334](../../exports/discovery/ssis-wwi-custom-git.jsonl#L334).
Resolved: calls → ssis-wwi-custom:package:wwi_dataquality.dq_file_screen; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_file_ingestion.quarantine. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_File_Ingestion.File Stage

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_file_ingestion.file%20stage. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L335](../../exports/discovery/ssis-wwi-custom-git.jsonl#L335).
Resolved: calls → ssis-wwi-custom:package:wwi_staging.stg_load_currency; calls → ssis-wwi-custom:package:wwi_staging.stg_load_partnersale; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_file_ingestion.file%20screen. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_File_Ingestion.Missing File Notice

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_file_ingestion.missing%20file%20notice. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L337](../../exports/discovery/ssis-wwi-custom-git.jsonl#L337).
Resolved: calls → ssis-wwi-custom:package:wwi_errorhandling.err_notify_operations; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_file_ingestion.count%20expected%20files%20missing. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_File_Ingestion.Partner Drops

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_file_ingestion.partner%20drops. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L331](../../exports/discovery/ssis-wwi-custom-git.jsonl#L331).
Resolved: calls → ssis-wwi-custom:package:wwi_ingest_files.ing_file_partnersales_apac; calls → ssis-wwi-custom:package:wwi_ingest_files.ing_file_partnersales_eu; calls → ssis-wwi-custom:package:wwi_ingest_files.ing_file_partnersales_na; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_file_ingestion.count%20expected%20files%20missing. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_File_Ingestion.Quarantine

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_file_ingestion.quarantine. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L333](../../exports/discovery/ssis-wwi-custom-git.jsonl#L333).
Resolved: calls → ssis-wwi-custom:package:wwi_errorhandling.err_quarantine_badfiles; calls → ssis-wwi-custom:package:wwi_ingest_files.ing_file_quarantinemalformed; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_file_ingestion.carrier%20and%20catalog; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_file_ingestion.partner%20drops. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_File_Ingestion.Start Batch

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_file_ingestion.start%20batch. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L329](../../exports/discovery/ssis-wwi-custom-git.jsonl#L329).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Finance_Close.Close Aggregates

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_finance_close.close%20aggregates. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L262](../../exports/discovery/ssis-wwi-custom-git.jsonl#L262).
Resolved: calls → ssis-wwi-custom:package:wwi_aggregates.agg_refresh_financeclosesummary; calls → ssis-wwi-custom:package:wwi_aggregates.agg_refresh_monthlymarginanalysis; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_finance_close.read%20subledger%20variance. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Finance_Close.Close Escalation

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_finance_close.close%20escalation. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L264](../../exports/discovery/ssis-wwi-custom-git.jsonl#L264).
Resolved: calls → ssis-wwi-custom:package:wwi_errorhandling.err_notify_operations; calls → ssis-wwi-custom:package:wwi_errorhandling.err_reconcile_rowcounts; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_finance_close.read%20period%20status; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_finance_close.read%20subledger%20variance. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Finance_Close.End Batch

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_finance_close.end%20batch. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L267](../../exports/discovery/ssis-wwi-custom-git.jsonl#L267).
Resolved: depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_finance_close.reconcile%20row%20counts. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Finance_Close.End Batch With Warnings

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_finance_close.end%20batch%20with%20warnings. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L268](../../exports/discovery/ssis-wwi-custom-git.jsonl#L268).
Resolved: depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_finance_close.close%20escalation. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Finance_Close.FX Revaluation

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_finance_close.fx%20revaluation. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L259](../../exports/discovery/ssis-wwi-custom-git.jsonl#L259).
Resolved: calls → ssis-wwi-custom:package:wwi_finance.fin_currency_revaluation; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_finance_close.subledger%20loads. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Finance_Close.General Ledger

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_finance_close.general%20ledger. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L260](../../exports/discovery/ssis-wwi-custom-git.jsonl#L260).
Resolved: calls → ssis-wwi-custom:package:wwi_finance.fin_load_glpostings; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_finance_close.fx%20revaluation. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Finance_Close.Period Lock

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_finance_close.period%20lock. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L263](../../exports/discovery/ssis-wwi-custom-git.jsonl#L263).
Resolved: calls → ssis-wwi-custom:package:wwi_finance.fin_close_periodlock; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_finance_close.close%20aggregates. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Finance_Close.Read Period Status

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_finance_close.read%20period%20status. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L257](../../exports/discovery/ssis-wwi-custom-git.jsonl#L257).
Resolved: depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_finance_close.start%20batch. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Finance_Close.Read Subledger Variance

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_finance_close.read%20subledger%20variance. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L265](../../exports/discovery/ssis-wwi-custom-git.jsonl#L265).
Resolved: depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_finance_close.subledger%20tie%20out. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Finance_Close.Reconcile Row Counts

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_finance_close.reconcile%20row%20counts. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L266](../../exports/discovery/ssis-wwi-custom-git.jsonl#L266).
Resolved: depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_finance_close.period%20lock. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Finance_Close.Start Batch

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_finance_close.start%20batch. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L256](../../exports/discovery/ssis-wwi-custom-git.jsonl#L256).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Finance_Close.Subledger Loads

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_finance_close.subledger%20loads. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L258](../../exports/discovery/ssis-wwi-custom-git.jsonl#L258).
Resolved: calls → ssis-wwi-custom:package:wwi_finance.fin_load_apaging; calls → ssis-wwi-custom:package:wwi_finance.fin_load_costallocation; calls → ssis-wwi-custom:package:wwi_finance.fin_load_withholdingtax; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_finance_close.read%20period%20status. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Finance_Close.Subledger Tie Out

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_finance_close.subledger%20tie%20out. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L261](../../exports/discovery/ssis-wwi-custom-git.jsonl#L261).
Resolved: calls → ssis-wwi-custom:package:wwi_finance.fin_reconcile_subledgertogl; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_finance_close.general%20ledger. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Hourly_Incremental.Check Nightly Batch

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.check%20nightly%20batch. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L237](../../exports/discovery/ssis-wwi-custom-git.jsonl#L237).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Hourly_Incremental.End Batch

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.end%20batch. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L254](../../exports/discovery/ssis-wwi-custom-git.jsonl#L254).
Resolved: depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.intraday%20aggregate; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.intraday%20failure%20notice; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.run%20ing_file_quarantinemalformed. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Hourly_Incremental.Increment Extract Attempt

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.increment%20extract%20attempt. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L241](../../exports/discovery/ssis-wwi-custom-git.jsonl#L241).
Resolved: depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.incremental%20extract. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Hourly_Incremental.Incremental Extract

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.incremental%20extract. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L239](../../exports/discovery/ssis-wwi-custom-git.jsonl#L239).
Resolved: calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_invoicelines; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_invoices; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_orderlines; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_orders; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_shipmentlines; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_shipments; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.start%20batch. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Hourly_Incremental.Incremental Extract Retry

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.incremental%20extract%20retry. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L240](../../exports/discovery/ssis-wwi-custom-git.jsonl#L240).
Resolved: calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_invoices; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_orders; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_shipments; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.increment%20extract%20attempt. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Hourly_Incremental.Incremental Stage

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.incremental%20stage. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L242](../../exports/discovery/ssis-wwi-custom-git.jsonl#L242).
Resolved: calls → ssis-wwi-custom:package:wwi_staging.stg_load_order; calls → ssis-wwi-custom:package:wwi_staging.stg_load_sale; calls → ssis-wwi-custom:package:wwi_staging.stg_load_shipment; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.incremental%20extract; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.incremental%20extract%20retry. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Hourly_Incremental.Intraday Aggregate

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.intraday%20aggregate. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L245](../../exports/discovery/ssis-wwi-custom-git.jsonl#L245).
Resolved: calls → ssis-wwi-custom:package:wwi_aggregates.agg_refresh_dailysalessummary; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.intraday%20facts. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Hourly_Incremental.Intraday Facts

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.intraday%20facts. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L244](../../exports/discovery/ssis-wwi-custom-git.jsonl#L244).
Resolved: calls → ssis-wwi-custom:package:wwi_facts.fact_load_order; calls → ssis-wwi-custom:package:wwi_facts.fact_load_orderfulfilment; calls → ssis-wwi-custom:package:wwi_facts.fact_load_shipment; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.intraday%20screen. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Hourly_Incremental.Intraday Failure Notice

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.intraday%20failure%20notice. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L246](../../exports/discovery/ssis-wwi-custom-git.jsonl#L246).
Resolved: calls → ssis-wwi-custom:package:wwi_errorhandling.err_notify_operations; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.incremental%20extract%20retry. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Hourly_Incremental.Intraday Screen

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.intraday%20screen. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L243](../../exports/discovery/ssis-wwi-custom-git.jsonl#L243).
Resolved: calls → ssis-wwi-custom:package:wwi_dataquality.dq_invoiceline_screen; calls → ssis-wwi-custom:package:wwi_dataquality.dq_orderline_screen; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.incremental%20stage. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Hourly_Incremental.Log Stand Down

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.log%20stand%20down. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L255](../../exports/discovery/ssis-wwi-custom-git.jsonl#L255).
Resolved: depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.check%20nightly%20batch. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Hourly_Incremental.Run ING_FILE_CarrierScan

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.run%20ing_file_carrierscan. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L248](../../exports/discovery/ssis-wwi-custom-git.jsonl#L248).
Resolved: calls → ssis-wwi-custom:package:wwi_ingest_files.ing_file_carrierscan; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.start%20batch. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Hourly_Incremental.Run ING_FILE_FxOverride

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.run%20ing_file_fxoverride. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L247](../../exports/discovery/ssis-wwi-custom-git.jsonl#L247).
Resolved: calls → ssis-wwi-custom:package:wwi_ingest_files.ing_file_fxoverride; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.start%20batch. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Hourly_Incremental.Run ING_FILE_PartnerSales_APAC

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.run%20ing_file_partnersales_apac. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L251](../../exports/discovery/ssis-wwi-custom-git.jsonl#L251).
Resolved: calls → ssis-wwi-custom:package:wwi_ingest_files.ing_file_partnersales_apac; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.run%20ing_file_partnersales_eu. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Hourly_Incremental.Run ING_FILE_PartnerSales_EU

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.run%20ing_file_partnersales_eu. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L250](../../exports/discovery/ssis-wwi-custom-git.jsonl#L250).
Resolved: calls → ssis-wwi-custom:package:wwi_ingest_files.ing_file_partnersales_eu; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.run%20ing_file_partnersales_na. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Hourly_Incremental.Run ING_FILE_PartnerSales_NA

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.run%20ing_file_partnersales_na. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L249](../../exports/discovery/ssis-wwi-custom-git.jsonl#L249).
Resolved: calls → ssis-wwi-custom:package:wwi_ingest_files.ing_file_partnersales_na; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.run%20ing_file_fxoverride. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Hourly_Incremental.Run ING_FILE_QuarantineMalformed

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.run%20ing_file_quarantinemalformed. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L253](../../exports/discovery/ssis-wwi-custom-git.jsonl#L253).
Resolved: calls → ssis-wwi-custom:package:wwi_ingest_files.ing_file_quarantinemalformed; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.run%20ing_file_partnersales_apac; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.run%20ing_file_suppliercatalog. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Hourly_Incremental.Run ING_FILE_SupplierCatalog

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.run%20ing_file_suppliercatalog. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L252](../../exports/discovery/ssis-wwi-custom-git.jsonl#L252).
Resolved: calls → ssis-wwi-custom:package:wwi_ingest_files.ing_file_suppliercatalog; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.run%20ing_file_carrierscan. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Hourly_Incremental.Start Batch

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.start%20batch. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L238](../../exports/discovery/ssis-wwi-custom-git.jsonl#L238).
Resolved: depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.check%20nightly%20batch. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Intraday_Inventory.End Batch

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_intraday_inventory.end%20batch. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L328](../../exports/discovery/ssis-wwi-custom-git.jsonl#L328).
Resolved: depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_intraday_inventory.inventory%20health; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_intraday_inventory.on%20hand%20variance%20escalation. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Intraday_Inventory.Increment Extract Attempt

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_intraday_inventory.increment%20extract%20attempt. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L320](../../exports/discovery/ssis-wwi-custom-git.jsonl#L320).
Resolved: depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_intraday_inventory.inventory%20extract. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Intraday_Inventory.Inventory Extract

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_intraday_inventory.inventory%20extract. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L318](../../exports/discovery/ssis-wwi-custom-git.jsonl#L318).
Resolved: calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_stockitems; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_stockmovements; calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_stocktransfers; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_intraday_inventory.start%20batch. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Intraday_Inventory.Inventory Extract Retry

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_intraday_inventory.inventory%20extract%20retry. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L319](../../exports/discovery/ssis-wwi-custom-git.jsonl#L319).
Resolved: calls → ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_stockmovements; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_intraday_inventory.increment%20extract%20attempt. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Intraday_Inventory.Inventory Facts

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_intraday_inventory.inventory%20facts. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L322](../../exports/discovery/ssis-wwi-custom-git.jsonl#L322).
Resolved: calls → ssis-wwi-custom:package:wwi_facts.fact_load_movement; calls → ssis-wwi-custom:package:wwi_facts.fact_load_stockholding; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_intraday_inventory.inventory%20stage. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Intraday_Inventory.Inventory Health

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_intraday_inventory.inventory%20health. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L325](../../exports/discovery/ssis-wwi-custom-git.jsonl#L325).
Resolved: calls → ssis-wwi-custom:package:wwi_aggregates.agg_refresh_dailyinventoryhealth; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_intraday_inventory.replenishment. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Intraday_Inventory.Inventory Marts

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_intraday_inventory.inventory%20marts. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L323](../../exports/discovery/ssis-wwi-custom-git.jsonl#L323).
Resolved: calls → ssis-wwi-custom:package:wwi_inventory.inv_load_cyclecountvariance; calls → ssis-wwi-custom:package:wwi_inventory.inv_load_stocktransfer; calls → ssis-wwi-custom:package:wwi_inventory.inv_reconcile_onhand; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_intraday_inventory.inventory%20facts. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Intraday_Inventory.Inventory Stage

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_intraday_inventory.inventory%20stage. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L321](../../exports/discovery/ssis-wwi-custom-git.jsonl#L321).
Resolved: calls → ssis-wwi-custom:package:wwi_staging.stg_load_stockitem; calls → ssis-wwi-custom:package:wwi_staging.stg_load_stockmovement; calls → ssis-wwi-custom:package:wwi_staging.stg_work_inventoryposition; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_intraday_inventory.inventory%20extract; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_intraday_inventory.inventory%20extract%20retry. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Intraday_Inventory.On Hand Variance Escalation

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_intraday_inventory.on%20hand%20variance%20escalation. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L326](../../exports/discovery/ssis-wwi-custom-git.jsonl#L326).
Resolved: calls → ssis-wwi-custom:package:wwi_errorhandling.err_notify_operations; calls → ssis-wwi-custom:package:wwi_errorhandling.err_reconcile_rowcounts; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_intraday_inventory.inventory%20extract%20retry; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_intraday_inventory.read%20on%20hand%20variance. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Intraday_Inventory.Read On Hand Variance

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_intraday_inventory.read%20on%20hand%20variance. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L327](../../exports/discovery/ssis-wwi-custom-git.jsonl#L327).
Resolved: depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_intraday_inventory.inventory%20marts. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Intraday_Inventory.Replenishment

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_intraday_inventory.replenishment. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L324](../../exports/discovery/ssis-wwi-custom-git.jsonl#L324).
Resolved: calls → ssis-wwi-custom:package:wwi_inventory.inv_load_replenishment; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_intraday_inventory.read%20on%20hand%20variance. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Intraday_Inventory.Start Batch

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_intraday_inventory.start%20batch. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L317](../../exports/discovery/ssis-wwi-custom-git.jsonl#L317).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Month_End.Count Pending Corrections

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.count%20pending%20corrections. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L282](../../exports/discovery/ssis-wwi-custom-git.jsonl#L282).
Resolved: depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.start%20batch. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Month_End.Customer Aggregates

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.customer%20aggregates. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L287](../../exports/discovery/ssis-wwi-custom-git.jsonl#L287).
Resolved: calls → ssis-wwi-custom:package:wwi_aggregates.agg_refresh_customer360; calls → ssis-wwi-custom:package:wwi_aggregates.agg_refresh_customerrolling12month; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.finance%20aggregates; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.operations%20aggregates. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Month_End.Customer Mart Refresh

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.customer%20mart%20refresh. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L288](../../exports/discovery/ssis-wwi-custom-git.jsonl#L288).
Resolved: calls → ssis-wwi-custom:package:wwi_customer360.c360_build_churnflags; calls → ssis-wwi-custom:package:wwi_customer360.c360_build_rollingmetrics; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.customer%20aggregates. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Month_End.Customer Segment Publish

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.customer%20segment%20publish. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L289](../../exports/discovery/ssis-wwi-custom-git.jsonl#L289).
Resolved: calls → ssis-wwi-custom:package:wwi_customer360.c360_publish_segments; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.customer%20mart%20refresh. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Month_End.End Batch

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.end%20batch. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L293](../../exports/discovery/ssis-wwi-custom-git.jsonl#L293).
Resolved: depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.month%20end%20escalation; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.reconcile%20row%20counts. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Month_End.Fact Corrections

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.fact%20corrections. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L283](../../exports/discovery/ssis-wwi-custom-git.jsonl#L283).
Resolved: calls → ssis-wwi-custom:package:wwi_facts.fact_apply_corrections; calls → ssis-wwi-custom:package:wwi_facts.fact_dedup_sale; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.count%20pending%20corrections. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Month_End.Finance Aggregates

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.finance%20aggregates. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L286](../../exports/discovery/ssis-wwi-custom-git.jsonl#L286).
Resolved: calls → ssis-wwi-custom:package:wwi_aggregates.agg_refresh_financeclosesummary; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.sales%20aggregates. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Month_End.Month End Escalation

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.month%20end%20escalation. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L291](../../exports/discovery/ssis-wwi-custom-git.jsonl#L291).
Resolved: calls → ssis-wwi-custom:package:wwi_errorhandling.err_notify_operations; calls → ssis-wwi-custom:package:wwi_errorhandling.err_reconcile_rowcounts; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.fact%20corrections. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Month_End.Month End Housekeeping

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.month%20end%20housekeeping. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L290](../../exports/discovery/ssis-wwi-custom-git.jsonl#L290).
Resolved: calls → ssis-wwi-custom:package:wwi_maintenance.mnt_purge_controlhistory; calls → ssis-wwi-custom:package:wwi_maintenance.mnt_update_statistics; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.customer%20segment%20publish. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Month_End.Operations Aggregates

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.operations%20aggregates. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L285](../../exports/discovery/ssis-wwi-custom-git.jsonl#L285).
Resolved: calls → ssis-wwi-custom:package:wwi_aggregates.agg_refresh_deliveryperformancesummary; calls → ssis-wwi-custom:package:wwi_aggregates.agg_refresh_productperformance; calls → ssis-wwi-custom:package:wwi_aggregates.agg_refresh_supplierperformance; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.sales%20aggregates. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Month_End.Reconcile Row Counts

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.reconcile%20row%20counts. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L292](../../exports/discovery/ssis-wwi-custom-git.jsonl#L292).
Resolved: depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.month%20end%20housekeeping. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Month_End.Sales Aggregates

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.sales%20aggregates. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L284](../../exports/discovery/ssis-wwi-custom-git.jsonl#L284).
Resolved: calls → ssis-wwi-custom:package:wwi_aggregates.agg_refresh_monthlymarginanalysis; calls → ssis-wwi-custom:package:wwi_aggregates.agg_refresh_monthlysalessummary; calls → ssis-wwi-custom:package:wwi_aggregates.agg_refresh_promotioneffectiveness; calls → ssis-wwi-custom:package:wwi_aggregates.agg_refresh_regionalsalesperformance; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.count%20pending%20corrections; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.fact%20corrections. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Month_End.Start Batch

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.start%20batch. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L281](../../exports/discovery/ssis-wwi-custom-git.jsonl#L281).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Weekly_Maintenance.Archive

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_maintenance.archive. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L299](../../exports/discovery/ssis-wwi-custom-git.jsonl#L299).
Resolved: calls → ssis-wwi-custom:package:wwi_maintenance.mnt_archive_processedfiles; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_maintenance.statistics. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Weekly_Maintenance.End Batch

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_maintenance.end%20batch. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L302](../../exports/discovery/ssis-wwi-custom-git.jsonl#L302).
Resolved: depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_maintenance.maintenance%20notice; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_maintenance.reject%20housekeeping. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Weekly_Maintenance.Index Maintenance

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_maintenance.index%20maintenance. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L297](../../exports/discovery/ssis-wwi-custom-git.jsonl#L297).
Resolved: calls → ssis-wwi-custom:package:wwi_maintenance.mnt_rebuild_indexes; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_maintenance.purge. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Weekly_Maintenance.Maintenance Notice

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_maintenance.maintenance%20notice. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L301](../../exports/discovery/ssis-wwi-custom-git.jsonl#L301).
Resolved: calls → ssis-wwi-custom:package:wwi_errorhandling.err_notify_operations; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_maintenance.pre%20flight. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Weekly_Maintenance.Pre Flight

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_maintenance.pre%20flight. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L295](../../exports/discovery/ssis-wwi-custom-git.jsonl#L295).
Resolved: calls → ssis-wwi-custom:package:wwi_maintenance.mnt_check_diskspace; calls → ssis-wwi-custom:package:wwi_maintenance.mnt_validate_configuration; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_maintenance.start%20batch. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Weekly_Maintenance.Purge

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_maintenance.purge. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L296](../../exports/discovery/ssis-wwi-custom-git.jsonl#L296).
Resolved: calls → ssis-wwi-custom:package:wwi_maintenance.mnt_purge_controlhistory; calls → ssis-wwi-custom:package:wwi_maintenance.mnt_purge_staginghistory; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_maintenance.pre%20flight. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Weekly_Maintenance.Reject Housekeeping

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_maintenance.reject%20housekeeping. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L300](../../exports/discovery/ssis-wwi-custom-git.jsonl#L300).
Resolved: calls → ssis-wwi-custom:package:wwi_errorhandling.err_reconcile_rowcounts; calls → ssis-wwi-custom:package:wwi_errorhandling.err_route_rejectedrows; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_maintenance.archive. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Weekly_Maintenance.Start Batch

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_maintenance.start%20batch. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L294](../../exports/discovery/ssis-wwi-custom-git.jsonl#L294).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Weekly_Maintenance.Statistics

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_maintenance.statistics. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L298](../../exports/discovery/ssis-wwi-custom-git.jsonl#L298).
Resolved: calls → ssis-wwi-custom:package:wwi_maintenance.mnt_update_statistics; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_maintenance.index%20maintenance; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_maintenance.purge. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Weekly_Reference_Load.Calendar

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_reference_load.calendar. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L274](../../exports/discovery/ssis-wwi-custom-git.jsonl#L274).
Resolved: calls → ssis-wwi-custom:package:wwi_referencedata.ref_load_datedimension; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_reference_load.commercial%20codes; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_reference_load.currency%20and%20terms. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Weekly_Reference_Load.Code Translation

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_reference_load.code%20translation. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L275](../../exports/discovery/ssis-wwi-custom-git.jsonl#L275).
Resolved: calls → ssis-wwi-custom:package:wwi_referencedata.ref_load_codetranslation; calls → ssis-wwi-custom:package:wwi_referencedata.ref_load_unknownmembers; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_reference_load.calendar. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Weekly_Reference_Load.Commercial Codes

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_reference_load.commercial%20codes. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L273](../../exports/discovery/ssis-wwi-custom-git.jsonl#L273).
Resolved: calls → ssis-wwi-custom:package:wwi_referencedata.ref_load_carrier; calls → ssis-wwi-custom:package:wwi_referencedata.ref_load_costcenter; calls → ssis-wwi-custom:package:wwi_referencedata.ref_load_loyaltytier; calls → ssis-wwi-custom:package:wwi_referencedata.ref_load_returnreason; calls → ssis-wwi-custom:package:wwi_referencedata.ref_load_saleschannel; calls → ssis-wwi-custom:package:wwi_referencedata.ref_load_transactiontype; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_reference_load.geography%20and%20sites. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Weekly_Reference_Load.Count Unmapped Codes

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_reference_load.count%20unmapped%20codes. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L278](../../exports/discovery/ssis-wwi-custom-git.jsonl#L278).
Resolved: depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_reference_load.code%20translation. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Weekly_Reference_Load.Currency And Terms

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_reference_load.currency%20and%20terms. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L272](../../exports/discovery/ssis-wwi-custom-git.jsonl#L272).
Resolved: calls → ssis-wwi-custom:package:wwi_referencedata.ref_load_currency; calls → ssis-wwi-custom:package:wwi_referencedata.ref_load_paymentmethod; calls → ssis-wwi-custom:package:wwi_referencedata.ref_load_paymentterms; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_reference_load.geography%20and%20sites. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Weekly_Reference_Load.End Batch

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_reference_load.end%20batch. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L279](../../exports/discovery/ssis-wwi-custom-git.jsonl#L279).
Resolved: depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_reference_load.late%20arriving%20rekey. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Weekly_Reference_Load.End Batch With Warnings

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_reference_load.end%20batch%20with%20warnings. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L280](../../exports/discovery/ssis-wwi-custom-git.jsonl#L280).
Resolved: depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_reference_load.unmapped%20code%20escalation. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Weekly_Reference_Load.Force Full Reload

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_reference_load.force%20full%20reload. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L270](../../exports/discovery/ssis-wwi-custom-git.jsonl#L270).
Resolved: depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_reference_load.start%20batch. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Weekly_Reference_Load.Geography And Sites

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_reference_load.geography%20and%20sites. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L271](../../exports/discovery/ssis-wwi-custom-git.jsonl#L271).
Resolved: calls → ssis-wwi-custom:package:wwi_referencedata.ref_load_geography; calls → ssis-wwi-custom:package:wwi_referencedata.ref_load_warehousesite; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_reference_load.force%20full%20reload. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Weekly_Reference_Load.Late Arriving Rekey

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_reference_load.late%20arriving%20rekey. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L276](../../exports/discovery/ssis-wwi-custom-git.jsonl#L276).
Resolved: calls → ssis-wwi-custom:package:wwi_dimensions.dim_rekey_latearriving; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_reference_load.count%20unmapped%20codes. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Weekly_Reference_Load.Start Batch

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_reference_load.start%20batch. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L269](../../exports/discovery/ssis-wwi-custom-git.jsonl#L269).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Weekly_Reference_Load.Unmapped Code Escalation

ID: ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_reference_load.unmapped%20code%20escalation. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L277](../../exports/discovery/ssis-wwi-custom-git.jsonl#L277).
Resolved: calls → ssis-wwi-custom:package:wwi_errorhandling.err_notify_operations; depends_on → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_reference_load.count%20unmapped%20codes. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Aggregates.AGG_Publish_ReportingLayer

ID: ssis-wwi-custom:package:wwi_aggregates.agg_publish_reportinglayer. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L152](../../exports/discovery/ssis-wwi-custom-git.jsonl#L152).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Aggregates.AGG_Refresh_Customer360

ID: ssis-wwi-custom:package:wwi_aggregates.agg_refresh_customer360. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L153](../../exports/discovery/ssis-wwi-custom-git.jsonl#L153).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Aggregates.AGG_Refresh_CustomerRolling12Month

ID: ssis-wwi-custom:package:wwi_aggregates.agg_refresh_customerrolling12month. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L154](../../exports/discovery/ssis-wwi-custom-git.jsonl#L154).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Aggregates.AGG_Refresh_DailyInventoryHealth

ID: ssis-wwi-custom:package:wwi_aggregates.agg_refresh_dailyinventoryhealth. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L155](../../exports/discovery/ssis-wwi-custom-git.jsonl#L155).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Aggregates.AGG_Refresh_DailySalesSummary

ID: ssis-wwi-custom:package:wwi_aggregates.agg_refresh_dailysalessummary. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L156](../../exports/discovery/ssis-wwi-custom-git.jsonl#L156).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Aggregates.AGG_Refresh_DeliveryPerformanceSummary

ID: ssis-wwi-custom:package:wwi_aggregates.agg_refresh_deliveryperformancesummary. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L157](../../exports/discovery/ssis-wwi-custom-git.jsonl#L157).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Aggregates.AGG_Refresh_FinanceCloseSummary

ID: ssis-wwi-custom:package:wwi_aggregates.agg_refresh_financeclosesummary. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L158](../../exports/discovery/ssis-wwi-custom-git.jsonl#L158).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Aggregates.AGG_Refresh_MonthlyMarginAnalysis

ID: ssis-wwi-custom:package:wwi_aggregates.agg_refresh_monthlymarginanalysis. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L159](../../exports/discovery/ssis-wwi-custom-git.jsonl#L159).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Aggregates.AGG_Refresh_MonthlySalesSummary

ID: ssis-wwi-custom:package:wwi_aggregates.agg_refresh_monthlysalessummary. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L160](../../exports/discovery/ssis-wwi-custom-git.jsonl#L160).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Aggregates.AGG_Refresh_ProductPerformance

ID: ssis-wwi-custom:package:wwi_aggregates.agg_refresh_productperformance. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L161](../../exports/discovery/ssis-wwi-custom-git.jsonl#L161).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Aggregates.AGG_Refresh_PromotionEffectiveness

ID: ssis-wwi-custom:package:wwi_aggregates.agg_refresh_promotioneffectiveness. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L162](../../exports/discovery/ssis-wwi-custom-git.jsonl#L162).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Aggregates.AGG_Refresh_RegionalSalesPerformance

ID: ssis-wwi-custom:package:wwi_aggregates.agg_refresh_regionalsalesperformance. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L163](../../exports/discovery/ssis-wwi-custom-git.jsonl#L163).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Aggregates.AGG_Refresh_SupplierPerformance

ID: ssis-wwi-custom:package:wwi_aggregates.agg_refresh_supplierperformance. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L164](../../exports/discovery/ssis-wwi-custom-git.jsonl#L164).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Customer360.C360_Build_ChurnFlags

ID: ssis-wwi-custom:package:wwi_customer360.c360_build_churnflags. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L188](../../exports/discovery/ssis-wwi-custom-git.jsonl#L188).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Customer360.C360_Build_CustomerProfile

ID: ssis-wwi-custom:package:wwi_customer360.c360_build_customerprofile. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L189](../../exports/discovery/ssis-wwi-custom-git.jsonl#L189).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Customer360.C360_Build_LoyaltyOverlay

ID: ssis-wwi-custom:package:wwi_customer360.c360_build_loyaltyoverlay. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L190](../../exports/discovery/ssis-wwi-custom-git.jsonl#L190).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Customer360.C360_Build_RollingMetrics

ID: ssis-wwi-custom:package:wwi_customer360.c360_build_rollingmetrics. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L191](../../exports/discovery/ssis-wwi-custom-git.jsonl#L191).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Customer360.C360_Publish_Segments

ID: ssis-wwi-custom:package:wwi_customer360.c360_publish_segments. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L192](../../exports/discovery/ssis-wwi-custom-git.jsonl#L192).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_DataQuality.DQ_Customer_Screen

ID: ssis-wwi-custom:package:wwi_dataquality.dq_customer_screen. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L89](../../exports/discovery/ssis-wwi-custom-git.jsonl#L89).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_DataQuality.DQ_File_Screen

ID: ssis-wwi-custom:package:wwi_dataquality.dq_file_screen. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L90](../../exports/discovery/ssis-wwi-custom-git.jsonl#L90).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_DataQuality.DQ_InvoiceLine_Screen

ID: ssis-wwi-custom:package:wwi_dataquality.dq_invoiceline_screen. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L91](../../exports/discovery/ssis-wwi-custom-git.jsonl#L91).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_DataQuality.DQ_OrderLine_Screen

ID: ssis-wwi-custom:package:wwi_dataquality.dq_orderline_screen. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L92](../../exports/discovery/ssis-wwi-custom-git.jsonl#L92).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_DataQuality.DQ_Payment_Screen

ID: ssis-wwi-custom:package:wwi_dataquality.dq_payment_screen. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L93](../../exports/discovery/ssis-wwi-custom-git.jsonl#L93).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_DataQuality.DQ_Referential_Screen

ID: ssis-wwi-custom:package:wwi_dataquality.dq_referential_screen. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L94](../../exports/discovery/ssis-wwi-custom-git.jsonl#L94).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_DataQuality.DQ_Reject_Reprocess

ID: ssis-wwi-custom:package:wwi_dataquality.dq_reject_reprocess. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L95](../../exports/discovery/ssis-wwi-custom-git.jsonl#L95).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_DataQuality.DQ_Rule_Engine

ID: ssis-wwi-custom:package:wwi_dataquality.dq_rule_engine. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L96](../../exports/discovery/ssis-wwi-custom-git.jsonl#L96).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_DataQuality.DQ_Supplier_Screen

ID: ssis-wwi-custom:package:wwi_dataquality.dq_supplier_screen. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L97](../../exports/discovery/ssis-wwi-custom-git.jsonl#L97).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_DataQuality.DQ_Threshold_Gate

ID: ssis-wwi-custom:package:wwi_dataquality.dq_threshold_gate. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L98](../../exports/discovery/ssis-wwi-custom-git.jsonl#L98).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Dimensions.DIM_APAC_Load_Customer

ID: ssis-wwi-custom:package:wwi_dimensions.dim_apac_load_customer. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L113](../../exports/discovery/ssis-wwi-custom-git.jsonl#L113).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Dimensions.DIM_EU_Load_Customer

ID: ssis-wwi-custom:package:wwi_dimensions.dim_eu_load_customer. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L114](../../exports/discovery/ssis-wwi-custom-git.jsonl#L114).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Dimensions.DIM_Load_City

ID: ssis-wwi-custom:package:wwi_dimensions.dim_load_city. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L115](../../exports/discovery/ssis-wwi-custom-git.jsonl#L115).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Dimensions.DIM_Load_CustomerCategory

ID: ssis-wwi-custom:package:wwi_dimensions.dim_load_customercategory. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L116](../../exports/discovery/ssis-wwi-custom-git.jsonl#L116).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Dimensions.DIM_Load_CustomerSegment

ID: ssis-wwi-custom:package:wwi_dimensions.dim_load_customersegment. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L117](../../exports/discovery/ssis-wwi-custom-git.jsonl#L117).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Dimensions.DIM_Load_Employee

ID: ssis-wwi-custom:package:wwi_dimensions.dim_load_employee. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L118](../../exports/discovery/ssis-wwi-custom-git.jsonl#L118).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Dimensions.DIM_Load_ProductCategory

ID: ssis-wwi-custom:package:wwi_dimensions.dim_load_productcategory. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L119](../../exports/discovery/ssis-wwi-custom-git.jsonl#L119).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Dimensions.DIM_Load_Promotion

ID: ssis-wwi-custom:package:wwi_dimensions.dim_load_promotion. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L120](../../exports/discovery/ssis-wwi-custom-git.jsonl#L120).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Dimensions.DIM_Load_Salesperson

ID: ssis-wwi-custom:package:wwi_dimensions.dim_load_salesperson. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L122](../../exports/discovery/ssis-wwi-custom-git.jsonl#L122).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Dimensions.DIM_Load_SalesTerritory

ID: ssis-wwi-custom:package:wwi_dimensions.dim_load_salesterritory. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L121](../../exports/discovery/ssis-wwi-custom-git.jsonl#L121).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Dimensions.DIM_Load_StockItem

ID: ssis-wwi-custom:package:wwi_dimensions.dim_load_stockitem. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L123](../../exports/discovery/ssis-wwi-custom-git.jsonl#L123).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Dimensions.DIM_Load_Supplier

ID: ssis-wwi-custom:package:wwi_dimensions.dim_load_supplier. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L124](../../exports/discovery/ssis-wwi-custom-git.jsonl#L124).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Dimensions.DIM_Load_VendorContract

ID: ssis-wwi-custom:package:wwi_dimensions.dim_load_vendorcontract. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L125](../../exports/discovery/ssis-wwi-custom-git.jsonl#L125).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Dimensions.DIM_NA_Load_Customer

ID: ssis-wwi-custom:package:wwi_dimensions.dim_na_load_customer. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L126](../../exports/discovery/ssis-wwi-custom-git.jsonl#L126).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Dimensions.DIM_Rekey_LateArriving

ID: ssis-wwi-custom:package:wwi_dimensions.dim_rekey_latearriving. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L127](../../exports/discovery/ssis-wwi-custom-git.jsonl#L127).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_ErrorHandling.ERR_Handle_PackageFailure

ID: ssis-wwi-custom:package:wwi_errorhandling.err_handle_packagefailure. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L193](../../exports/discovery/ssis-wwi-custom-git.jsonl#L193).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_ErrorHandling.ERR_Notify_Operations

ID: ssis-wwi-custom:package:wwi_errorhandling.err_notify_operations. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L194](../../exports/discovery/ssis-wwi-custom-git.jsonl#L194).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_ErrorHandling.ERR_Quarantine_BadFiles

ID: ssis-wwi-custom:package:wwi_errorhandling.err_quarantine_badfiles. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L195](../../exports/discovery/ssis-wwi-custom-git.jsonl#L195).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_ErrorHandling.ERR_Reconcile_RowCounts

ID: ssis-wwi-custom:package:wwi_errorhandling.err_reconcile_rowcounts. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L196](../../exports/discovery/ssis-wwi-custom-git.jsonl#L196).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_ErrorHandling.ERR_Retry_FailedSteps

ID: ssis-wwi-custom:package:wwi_errorhandling.err_retry_failedsteps. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L197](../../exports/discovery/ssis-wwi-custom-git.jsonl#L197).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_ErrorHandling.ERR_Route_RejectedRows

ID: ssis-wwi-custom:package:wwi_errorhandling.err_route_rejectedrows. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L198](../../exports/discovery/ssis-wwi-custom-git.jsonl#L198).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_Oracle.EXT_ORA_ApAging

ID: ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_apaging. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L10](../../exports/discovery/ssis-wwi-custom-git.jsonl#L10).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_Oracle.EXT_ORA_ApInvoiceHdr

ID: ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_apinvoicehdr. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L11](../../exports/discovery/ssis-wwi-custom-git.jsonl#L11).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_Oracle.EXT_ORA_ApInvoiceLine

ID: ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_apinvoiceline. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L12](../../exports/discovery/ssis-wwi-custom-git.jsonl#L12).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_Oracle.EXT_ORA_ApPayment

ID: ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_appayment. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L13](../../exports/discovery/ssis-wwi-custom-git.jsonl#L13).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_Oracle.EXT_ORA_ApPaymentApply

ID: ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_appaymentapply. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L14](../../exports/discovery/ssis-wwi-custom-git.jsonl#L14).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_Oracle.EXT_ORA_CodeTranslation

ID: ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_codetranslation. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L15](../../exports/discovery/ssis-wwi-custom-git.jsonl#L15).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_Oracle.EXT_ORA_CostCenter

ID: ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_costcenter. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L16](../../exports/discovery/ssis-wwi-custom-git.jsonl#L16).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_Oracle.EXT_ORA_Currency

ID: ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_currency. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L17](../../exports/discovery/ssis-wwi-custom-git.jsonl#L17).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_Oracle.EXT_ORA_CustomerAddress

ID: ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_customeraddress. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L18](../../exports/discovery/ssis-wwi-custom-git.jsonl#L18).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_Oracle.EXT_ORA_CustomerMaster

ID: ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_customermaster. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L19](../../exports/discovery/ssis-wwi-custom-git.jsonl#L19).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_Oracle.EXT_ORA_FxRateDaily

ID: ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_fxratedaily. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L20](../../exports/discovery/ssis-wwi-custom-git.jsonl#L20).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_Oracle.EXT_ORA_Geography

ID: ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_geography. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L21](../../exports/discovery/ssis-wwi-custom-git.jsonl#L21).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_Oracle.EXT_ORA_GlJournalLine

ID: ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_gljournalline. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L22](../../exports/discovery/ssis-wwi-custom-git.jsonl#L22).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_Oracle.EXT_ORA_PaymentTerms

ID: ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_paymentterms. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L23](../../exports/discovery/ssis-wwi-custom-git.jsonl#L23).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_Oracle.EXT_ORA_ProductHierarchy

ID: ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_producthierarchy. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L24](../../exports/discovery/ssis-wwi-custom-git.jsonl#L24).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_Oracle.EXT_ORA_ProductMaster

ID: ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_productmaster. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L25](../../exports/discovery/ssis-wwi-custom-git.jsonl#L25).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_Oracle.EXT_ORA_PurchaseOrderHdr

ID: ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_purchaseorderhdr. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L26](../../exports/discovery/ssis-wwi-custom-git.jsonl#L26).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_Oracle.EXT_ORA_PurchaseOrderLine

ID: ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_purchaseorderline. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L27](../../exports/discovery/ssis-wwi-custom-git.jsonl#L27).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_Oracle.EXT_ORA_ReceiptLine

ID: ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_receiptline. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L28](../../exports/discovery/ssis-wwi-custom-git.jsonl#L28).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_Oracle.EXT_ORA_SupplierMaster

ID: ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_suppliermaster. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L29](../../exports/discovery/ssis-wwi-custom-git.jsonl#L29).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_Oracle.EXT_ORA_TaxRate

ID: ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_taxrate. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L30](../../exports/discovery/ssis-wwi-custom-git.jsonl#L30).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_Oracle.EXT_ORA_VendorContract

ID: ssis-wwi-custom:package:wwi_extract_oracle.ext_ora_vendorcontract. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L31](../../exports/discovery/ssis-wwi-custom-git.jsonl#L31).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_SqlServer.EXT_SQL_Cities

ID: ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_cities. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L32](../../exports/discovery/ssis-wwi-custom-git.jsonl#L32).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_SqlServer.EXT_SQL_CreditNotes

ID: ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_creditnotes. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L33](../../exports/discovery/ssis-wwi-custom-git.jsonl#L33).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_SqlServer.EXT_SQL_CustomerSegments

ID: ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_customersegments. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L34](../../exports/discovery/ssis-wwi-custom-git.jsonl#L34).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_SqlServer.EXT_SQL_CustomerTransactions

ID: ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_customertransactions. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L35](../../exports/discovery/ssis-wwi-custom-git.jsonl#L35).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_SqlServer.EXT_SQL_InvoiceLines

ID: ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_invoicelines. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L36](../../exports/discovery/ssis-wwi-custom-git.jsonl#L36).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_SqlServer.EXT_SQL_Invoices

ID: ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_invoices. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L37](../../exports/discovery/ssis-wwi-custom-git.jsonl#L37).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_SqlServer.EXT_SQL_LoyaltyLedger

ID: ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_loyaltyledger. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L38](../../exports/discovery/ssis-wwi-custom-git.jsonl#L38).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_SqlServer.EXT_SQL_OrderLines

ID: ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_orderlines. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L39](../../exports/discovery/ssis-wwi-custom-git.jsonl#L39).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_SqlServer.EXT_SQL_Orders

ID: ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_orders. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L40](../../exports/discovery/ssis-wwi-custom-git.jsonl#L40).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_SqlServer.EXT_SQL_PaymentMethods

ID: ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_paymentmethods. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L41](../../exports/discovery/ssis-wwi-custom-git.jsonl#L41).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_SqlServer.EXT_SQL_People

ID: ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_people. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L42](../../exports/discovery/ssis-wwi-custom-git.jsonl#L42).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_SqlServer.EXT_SQL_Promotions

ID: ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_promotions. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L43](../../exports/discovery/ssis-wwi-custom-git.jsonl#L43).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_SqlServer.EXT_SQL_Returns

ID: ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_returns. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L44](../../exports/discovery/ssis-wwi-custom-git.jsonl#L44).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_SqlServer.EXT_SQL_SalesTerritories

ID: ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_salesterritories. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L45](../../exports/discovery/ssis-wwi-custom-git.jsonl#L45).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_SqlServer.EXT_SQL_ShipmentLines

ID: ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_shipmentlines. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L46](../../exports/discovery/ssis-wwi-custom-git.jsonl#L46).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_SqlServer.EXT_SQL_Shipments

ID: ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_shipments. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L47](../../exports/discovery/ssis-wwi-custom-git.jsonl#L47).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_SqlServer.EXT_SQL_StockItems

ID: ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_stockitems. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L48](../../exports/discovery/ssis-wwi-custom-git.jsonl#L48).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_SqlServer.EXT_SQL_StockMovements

ID: ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_stockmovements. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L49](../../exports/discovery/ssis-wwi-custom-git.jsonl#L49).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_SqlServer.EXT_SQL_StockTransfers

ID: ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_stocktransfers. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L50](../../exports/discovery/ssis-wwi-custom-git.jsonl#L50).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_SqlServer.EXT_SQL_SupplierTransactions

ID: ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_suppliertransactions. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L51](../../exports/discovery/ssis-wwi-custom-git.jsonl#L51).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_SqlServer.EXT_SQL_TransactionTypes

ID: ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_transactiontypes. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L52](../../exports/discovery/ssis-wwi-custom-git.jsonl#L52).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Extract_SqlServer.EXT_SQL_WebSessions

ID: ssis-wwi-custom:package:wwi_extract_sqlserver.ext_sql_websessions. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L53](../../exports/discovery/ssis-wwi-custom-git.jsonl#L53).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Facts.FACT_APAC_Load_Sale

ID: ssis-wwi-custom:package:wwi_facts.fact_apac_load_sale. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L128](../../exports/discovery/ssis-wwi-custom-git.jsonl#L128).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Facts.FACT_Apply_Corrections

ID: ssis-wwi-custom:package:wwi_facts.fact_apply_corrections. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L129](../../exports/discovery/ssis-wwi-custom-git.jsonl#L129).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Facts.FACT_Dedup_Sale

ID: ssis-wwi-custom:package:wwi_facts.fact_dedup_sale. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L130](../../exports/discovery/ssis-wwi-custom-git.jsonl#L130).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Facts.FACT_EU_Load_Sale

ID: ssis-wwi-custom:package:wwi_facts.fact_eu_load_sale. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L131](../../exports/discovery/ssis-wwi-custom-git.jsonl#L131).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Facts.FACT_Load_CreditNote

ID: ssis-wwi-custom:package:wwi_facts.fact_load_creditnote. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L132](../../exports/discovery/ssis-wwi-custom-git.jsonl#L132).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Facts.FACT_Load_CustomerTransaction

ID: ssis-wwi-custom:package:wwi_facts.fact_load_customertransaction. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L133](../../exports/discovery/ssis-wwi-custom-git.jsonl#L133).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Facts.FACT_Load_DailyInventorySnapshot

ID: ssis-wwi-custom:package:wwi_facts.fact_load_dailyinventorysnapshot. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L134](../../exports/discovery/ssis-wwi-custom-git.jsonl#L134).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Facts.FACT_Load_DailySalesSnapshot

ID: ssis-wwi-custom:package:wwi_facts.fact_load_dailysalessnapshot. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L135](../../exports/discovery/ssis-wwi-custom-git.jsonl#L135).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Facts.FACT_Load_GLPosting

ID: ssis-wwi-custom:package:wwi_facts.fact_load_glposting. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L136](../../exports/discovery/ssis-wwi-custom-git.jsonl#L136).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Facts.FACT_Load_LoyaltyPoints

ID: ssis-wwi-custom:package:wwi_facts.fact_load_loyaltypoints. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L137](../../exports/discovery/ssis-wwi-custom-git.jsonl#L137).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Facts.FACT_Load_Movement

ID: ssis-wwi-custom:package:wwi_facts.fact_load_movement. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L138](../../exports/discovery/ssis-wwi-custom-git.jsonl#L138).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Facts.FACT_Load_Order

ID: ssis-wwi-custom:package:wwi_facts.fact_load_order. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L139](../../exports/discovery/ssis-wwi-custom-git.jsonl#L139).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Facts.FACT_Load_OrderFulfilment

ID: ssis-wwi-custom:package:wwi_facts.fact_load_orderfulfilment. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L140](../../exports/discovery/ssis-wwi-custom-git.jsonl#L140).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Facts.FACT_Load_Payment

ID: ssis-wwi-custom:package:wwi_facts.fact_load_payment. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L141](../../exports/discovery/ssis-wwi-custom-git.jsonl#L141).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Facts.FACT_Load_Purchase

ID: ssis-wwi-custom:package:wwi_facts.fact_load_purchase. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L142](../../exports/discovery/ssis-wwi-custom-git.jsonl#L142).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Facts.FACT_Load_PurchaseReceipt

ID: ssis-wwi-custom:package:wwi_facts.fact_load_purchasereceipt. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L143](../../exports/discovery/ssis-wwi-custom-git.jsonl#L143).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Facts.FACT_Load_Return

ID: ssis-wwi-custom:package:wwi_facts.fact_load_return. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L144](../../exports/discovery/ssis-wwi-custom-git.jsonl#L144).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Facts.FACT_Load_Shipment

ID: ssis-wwi-custom:package:wwi_facts.fact_load_shipment. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L145](../../exports/discovery/ssis-wwi-custom-git.jsonl#L145).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Facts.FACT_Load_StockHolding

ID: ssis-wwi-custom:package:wwi_facts.fact_load_stockholding. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L146](../../exports/discovery/ssis-wwi-custom-git.jsonl#L146).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Facts.FACT_Load_SupplierPayment

ID: ssis-wwi-custom:package:wwi_facts.fact_load_supplierpayment. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L147](../../exports/discovery/ssis-wwi-custom-git.jsonl#L147).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Facts.FACT_Load_SupplierTransaction

ID: ssis-wwi-custom:package:wwi_facts.fact_load_suppliertransaction. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L148](../../exports/discovery/ssis-wwi-custom-git.jsonl#L148).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Facts.FACT_Load_Transaction

ID: ssis-wwi-custom:package:wwi_facts.fact_load_transaction. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L149](../../exports/discovery/ssis-wwi-custom-git.jsonl#L149).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Facts.FACT_Load_WebSession

ID: ssis-wwi-custom:package:wwi_facts.fact_load_websession. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L150](../../exports/discovery/ssis-wwi-custom-git.jsonl#L150).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Facts.FACT_NA_Load_Sale

ID: ssis-wwi-custom:package:wwi_facts.fact_na_load_sale. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L151](../../exports/discovery/ssis-wwi-custom-git.jsonl#L151).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Finance.FIN_Close_PeriodLock

ID: ssis-wwi-custom:package:wwi_finance.fin_close_periodlock. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L165](../../exports/discovery/ssis-wwi-custom-git.jsonl#L165).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Finance.FIN_Currency_Revaluation

ID: ssis-wwi-custom:package:wwi_finance.fin_currency_revaluation. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L166](../../exports/discovery/ssis-wwi-custom-git.jsonl#L166).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Finance.FIN_Load_ApAging

ID: ssis-wwi-custom:package:wwi_finance.fin_load_apaging. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L167](../../exports/discovery/ssis-wwi-custom-git.jsonl#L167).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Finance.FIN_Load_CostAllocation

ID: ssis-wwi-custom:package:wwi_finance.fin_load_costallocation. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L168](../../exports/discovery/ssis-wwi-custom-git.jsonl#L168).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Finance.FIN_Load_GlPostings

ID: ssis-wwi-custom:package:wwi_finance.fin_load_glpostings. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L169](../../exports/discovery/ssis-wwi-custom-git.jsonl#L169).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Finance.FIN_Load_WithholdingTax

ID: ssis-wwi-custom:package:wwi_finance.fin_load_withholdingtax. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L170](../../exports/discovery/ssis-wwi-custom-git.jsonl#L170).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Finance.FIN_Reconcile_SubledgerToGl

ID: ssis-wwi-custom:package:wwi_finance.fin_reconcile_subledgertogl. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L171](../../exports/discovery/ssis-wwi-custom-git.jsonl#L171).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Ingest_Files.ING_FILE_CarrierScan

ID: ssis-wwi-custom:package:wwi_ingest_files.ing_file_carrierscan. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L54](../../exports/discovery/ssis-wwi-custom-git.jsonl#L54).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Ingest_Files.ING_FILE_FxOverride

ID: ssis-wwi-custom:package:wwi_ingest_files.ing_file_fxoverride. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L55](../../exports/discovery/ssis-wwi-custom-git.jsonl#L55).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Ingest_Files.ING_FILE_PartnerSales_APAC

ID: ssis-wwi-custom:package:wwi_ingest_files.ing_file_partnersales_apac. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L56](../../exports/discovery/ssis-wwi-custom-git.jsonl#L56).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Ingest_Files.ING_FILE_PartnerSales_EU

ID: ssis-wwi-custom:package:wwi_ingest_files.ing_file_partnersales_eu. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L57](../../exports/discovery/ssis-wwi-custom-git.jsonl#L57).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Ingest_Files.ING_FILE_PartnerSales_NA

ID: ssis-wwi-custom:package:wwi_ingest_files.ing_file_partnersales_na. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L58](../../exports/discovery/ssis-wwi-custom-git.jsonl#L58).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Ingest_Files.ING_FILE_QuarantineMalformed

ID: ssis-wwi-custom:package:wwi_ingest_files.ing_file_quarantinemalformed. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L59](../../exports/discovery/ssis-wwi-custom-git.jsonl#L59).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Ingest_Files.ING_FILE_SupplierCatalog

ID: ssis-wwi-custom:package:wwi_ingest_files.ing_file_suppliercatalog. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L60](../../exports/discovery/ssis-wwi-custom-git.jsonl#L60).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Inventory.INV_Load_CycleCountVariance

ID: ssis-wwi-custom:package:wwi_inventory.inv_load_cyclecountvariance. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L178](../../exports/discovery/ssis-wwi-custom-git.jsonl#L178).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Inventory.INV_Load_DailySnapshot

ID: ssis-wwi-custom:package:wwi_inventory.inv_load_dailysnapshot. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L179](../../exports/discovery/ssis-wwi-custom-git.jsonl#L179).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Inventory.INV_Load_Replenishment

ID: ssis-wwi-custom:package:wwi_inventory.inv_load_replenishment. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L180](../../exports/discovery/ssis-wwi-custom-git.jsonl#L180).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Inventory.INV_Load_StockTransfer

ID: ssis-wwi-custom:package:wwi_inventory.inv_load_stocktransfer. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L181](../../exports/discovery/ssis-wwi-custom-git.jsonl#L181).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Inventory.INV_Reconcile_OnHand

ID: ssis-wwi-custom:package:wwi_inventory.inv_reconcile_onhand. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L182](../../exports/discovery/ssis-wwi-custom-git.jsonl#L182).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Maintenance.MNT_Archive_ProcessedFiles

ID: ssis-wwi-custom:package:wwi_maintenance.mnt_archive_processedfiles. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L199](../../exports/discovery/ssis-wwi-custom-git.jsonl#L199).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Maintenance.MNT_Check_DiskSpace

ID: ssis-wwi-custom:package:wwi_maintenance.mnt_check_diskspace. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L200](../../exports/discovery/ssis-wwi-custom-git.jsonl#L200).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Maintenance.MNT_Purge_ControlHistory

ID: ssis-wwi-custom:package:wwi_maintenance.mnt_purge_controlhistory. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L201](../../exports/discovery/ssis-wwi-custom-git.jsonl#L201).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Maintenance.MNT_Purge_StagingHistory

ID: ssis-wwi-custom:package:wwi_maintenance.mnt_purge_staginghistory. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L202](../../exports/discovery/ssis-wwi-custom-git.jsonl#L202).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Maintenance.MNT_Rebuild_Indexes

ID: ssis-wwi-custom:package:wwi_maintenance.mnt_rebuild_indexes. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L203](../../exports/discovery/ssis-wwi-custom-git.jsonl#L203).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Maintenance.MNT_Update_Statistics

ID: ssis-wwi-custom:package:wwi_maintenance.mnt_update_statistics. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L204](../../exports/discovery/ssis-wwi-custom-git.jsonl#L204).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Maintenance.MNT_Validate_Configuration

ID: ssis-wwi-custom:package:wwi_maintenance.mnt_validate_configuration. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L205](../../exports/discovery/ssis-wwi-custom-git.jsonl#L205).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Customer_Sync

ID: ssis-wwi-custom:package:wwi_orchestration.master_customer_sync. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L1](../../exports/discovery/ssis-wwi-custom-git.jsonl#L1).
Resolved: contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.count%20merge%20candidates; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.customer%20extract; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.customer%20extract%20retry; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.customer%20mart%20build; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.customer%20mart%20publish; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.customer%20screen; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.customer%20stage; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.customer%20support%20dimensions; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.customer%20sync%20escalation; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.end%20batch; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.identity%20resolution; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.increment%20extract%20attempt; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.regional%20customer%20dimensions; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_customer_sync.start%20batch. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Daily_ETL

ID: ssis-wwi-custom:package:wwi_orchestration.master_daily_etl. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L2](../../exports/discovery/ssis-wwi-custom-git.jsonl#L2).
Resolved: contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.aggregates; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.customer%20360%20build; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.customer%20360%20publish; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.data%20quality; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.dimensions; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.end%20batch; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.extract%20oracle; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.extract%20oracle%20retry; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.extract%20retry%20driver; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.extract%20sql%20server; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.extract%20sql%20server%20retry; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.facts; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.failure%20handling; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.file%20quarantine; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.file%20screen; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.increment%20extract%20attempt; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.initialise%20attempt%20counter; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.inventory%20mart; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.procurement%20mart; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.publish%20reporting%20layer; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.reconcile%20row%20counts; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.record%20extract%20attempt; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.reference%20refresh; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.referential%20rescreen; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.referential%20screen; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.reject%20routing; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.restart%20recovery; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.sales%20mart; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.stage%20load; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.stage%20work%20tables; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_daily_etl.start%20batch. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_File_Ingestion

ID: ssis-wwi-custom:package:wwi_orchestration.master_file_ingestion. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L3](../../exports/discovery/ssis-wwi-custom-git.jsonl#L3).
Resolved: contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_file_ingestion.archive%20files; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_file_ingestion.carrier%20and%20catalog; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_file_ingestion.count%20expected%20files%20missing; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_file_ingestion.end%20batch; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_file_ingestion.end%20batch%20with%20warnings; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_file_ingestion.file%20screen; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_file_ingestion.file%20stage; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_file_ingestion.missing%20file%20notice; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_file_ingestion.partner%20drops; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_file_ingestion.quarantine; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_file_ingestion.start%20batch. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Finance_Close

ID: ssis-wwi-custom:package:wwi_orchestration.master_finance_close. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L4](../../exports/discovery/ssis-wwi-custom-git.jsonl#L4).
Resolved: contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_finance_close.close%20aggregates; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_finance_close.close%20escalation; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_finance_close.end%20batch; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_finance_close.end%20batch%20with%20warnings; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_finance_close.fx%20revaluation; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_finance_close.general%20ledger; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_finance_close.period%20lock; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_finance_close.read%20period%20status; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_finance_close.read%20subledger%20variance; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_finance_close.reconcile%20row%20counts; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_finance_close.start%20batch; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_finance_close.subledger%20loads; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_finance_close.subledger%20tie%20out. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Hourly_Incremental

ID: ssis-wwi-custom:package:wwi_orchestration.master_hourly_incremental. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L5](../../exports/discovery/ssis-wwi-custom-git.jsonl#L5).
Resolved: contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.check%20nightly%20batch; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.end%20batch; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.increment%20extract%20attempt; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.incremental%20extract; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.incremental%20extract%20retry; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.incremental%20stage; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.intraday%20aggregate; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.intraday%20facts; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.intraday%20failure%20notice; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.intraday%20screen; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.log%20stand%20down; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.run%20ing_file_carrierscan; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.run%20ing_file_fxoverride; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.run%20ing_file_partnersales_apac; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.run%20ing_file_partnersales_eu; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.run%20ing_file_partnersales_na; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.run%20ing_file_quarantinemalformed; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.run%20ing_file_suppliercatalog; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_hourly_incremental.start%20batch. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Intraday_Inventory

ID: ssis-wwi-custom:package:wwi_orchestration.master_intraday_inventory. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L6](../../exports/discovery/ssis-wwi-custom-git.jsonl#L6).
Resolved: contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_intraday_inventory.end%20batch; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_intraday_inventory.increment%20extract%20attempt; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_intraday_inventory.inventory%20extract; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_intraday_inventory.inventory%20extract%20retry; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_intraday_inventory.inventory%20facts; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_intraday_inventory.inventory%20health; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_intraday_inventory.inventory%20marts; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_intraday_inventory.inventory%20stage; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_intraday_inventory.on%20hand%20variance%20escalation; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_intraday_inventory.read%20on%20hand%20variance; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_intraday_inventory.replenishment; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_intraday_inventory.start%20batch. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Month_End

ID: ssis-wwi-custom:package:wwi_orchestration.master_month_end. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L7](../../exports/discovery/ssis-wwi-custom-git.jsonl#L7).
Resolved: contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.count%20pending%20corrections; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.customer%20aggregates; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.customer%20mart%20refresh; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.customer%20segment%20publish; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.end%20batch; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.fact%20corrections; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.finance%20aggregates; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.month%20end%20escalation; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.month%20end%20housekeeping; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.operations%20aggregates; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.reconcile%20row%20counts; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.sales%20aggregates; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_month_end.start%20batch. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Weekly_Maintenance

ID: ssis-wwi-custom:package:wwi_orchestration.master_weekly_maintenance. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L8](../../exports/discovery/ssis-wwi-custom-git.jsonl#L8).
Resolved: contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_maintenance.archive; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_maintenance.end%20batch; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_maintenance.index%20maintenance; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_maintenance.maintenance%20notice; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_maintenance.pre%20flight; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_maintenance.purge; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_maintenance.reject%20housekeeping; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_maintenance.start%20batch; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_maintenance.statistics. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Orchestration.Master_Weekly_Reference_Load

ID: ssis-wwi-custom:package:wwi_orchestration.master_weekly_reference_load. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L9](../../exports/discovery/ssis-wwi-custom-git.jsonl#L9).
Resolved: contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_reference_load.calendar; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_reference_load.code%20translation; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_reference_load.commercial%20codes; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_reference_load.count%20unmapped%20codes; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_reference_load.currency%20and%20terms; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_reference_load.end%20batch; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_reference_load.end%20batch%20with%20warnings; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_reference_load.force%20full%20reload; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_reference_load.geography%20and%20sites; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_reference_load.late%20arriving%20rekey; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_reference_load.start%20batch; contains → ssis-wwi-custom:etl_step:wwi_orchestration.master_weekly_reference_load.unmapped%20code%20escalation. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Procurement.PRC_Export_SupplierStatement

ID: ssis-wwi-custom:package:wwi_procurement.prc_export_supplierstatement. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L183](../../exports/discovery/ssis-wwi-custom-git.jsonl#L183).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Procurement.PRC_Load_ContractCompliance

ID: ssis-wwi-custom:package:wwi_procurement.prc_load_contractcompliance. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L184](../../exports/discovery/ssis-wwi-custom-git.jsonl#L184).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Procurement.PRC_Load_PurchaseSpend

ID: ssis-wwi-custom:package:wwi_procurement.prc_load_purchasespend. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L185](../../exports/discovery/ssis-wwi-custom-git.jsonl#L185).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Procurement.PRC_Load_ReceiptMatching

ID: ssis-wwi-custom:package:wwi_procurement.prc_load_receiptmatching. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L186](../../exports/discovery/ssis-wwi-custom-git.jsonl#L186).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Procurement.PRC_Load_SupplierScorecard

ID: ssis-wwi-custom:package:wwi_procurement.prc_load_supplierscorecard. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L187](../../exports/discovery/ssis-wwi-custom-git.jsonl#L187).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_ReferenceData.REF_Load_Carrier

ID: ssis-wwi-custom:package:wwi_referencedata.ref_load_carrier. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L99](../../exports/discovery/ssis-wwi-custom-git.jsonl#L99).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_ReferenceData.REF_Load_CodeTranslation

ID: ssis-wwi-custom:package:wwi_referencedata.ref_load_codetranslation. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L100](../../exports/discovery/ssis-wwi-custom-git.jsonl#L100).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_ReferenceData.REF_Load_CostCenter

ID: ssis-wwi-custom:package:wwi_referencedata.ref_load_costcenter. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L101](../../exports/discovery/ssis-wwi-custom-git.jsonl#L101).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_ReferenceData.REF_Load_Currency

ID: ssis-wwi-custom:package:wwi_referencedata.ref_load_currency. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L102](../../exports/discovery/ssis-wwi-custom-git.jsonl#L102).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_ReferenceData.REF_Load_DateDimension

ID: ssis-wwi-custom:package:wwi_referencedata.ref_load_datedimension. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L103](../../exports/discovery/ssis-wwi-custom-git.jsonl#L103).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_ReferenceData.REF_Load_Geography

ID: ssis-wwi-custom:package:wwi_referencedata.ref_load_geography. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L104](../../exports/discovery/ssis-wwi-custom-git.jsonl#L104).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_ReferenceData.REF_Load_LoyaltyTier

ID: ssis-wwi-custom:package:wwi_referencedata.ref_load_loyaltytier. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L105](../../exports/discovery/ssis-wwi-custom-git.jsonl#L105).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_ReferenceData.REF_Load_PaymentMethod

ID: ssis-wwi-custom:package:wwi_referencedata.ref_load_paymentmethod. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L106](../../exports/discovery/ssis-wwi-custom-git.jsonl#L106).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_ReferenceData.REF_Load_PaymentTerms

ID: ssis-wwi-custom:package:wwi_referencedata.ref_load_paymentterms. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L107](../../exports/discovery/ssis-wwi-custom-git.jsonl#L107).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_ReferenceData.REF_Load_ReturnReason

ID: ssis-wwi-custom:package:wwi_referencedata.ref_load_returnreason. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L108](../../exports/discovery/ssis-wwi-custom-git.jsonl#L108).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_ReferenceData.REF_Load_SalesChannel

ID: ssis-wwi-custom:package:wwi_referencedata.ref_load_saleschannel. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L109](../../exports/discovery/ssis-wwi-custom-git.jsonl#L109).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_ReferenceData.REF_Load_TransactionType

ID: ssis-wwi-custom:package:wwi_referencedata.ref_load_transactiontype. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L110](../../exports/discovery/ssis-wwi-custom-git.jsonl#L110).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_ReferenceData.REF_Load_UnknownMembers

ID: ssis-wwi-custom:package:wwi_referencedata.ref_load_unknownmembers. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L111](../../exports/discovery/ssis-wwi-custom-git.jsonl#L111).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_ReferenceData.REF_Load_WarehouseSite

ID: ssis-wwi-custom:package:wwi_referencedata.ref_load_warehousesite. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L112](../../exports/discovery/ssis-wwi-custom-git.jsonl#L112).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Sales.SLS_APAC_Load_Commission

ID: ssis-wwi-custom:package:wwi_sales.sls_apac_load_commission. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L172](../../exports/discovery/ssis-wwi-custom-git.jsonl#L172).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Sales.SLS_EU_Load_Commission

ID: ssis-wwi-custom:package:wwi_sales.sls_eu_load_commission. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L173](../../exports/discovery/ssis-wwi-custom-git.jsonl#L173).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Sales.SLS_Export_PartnerFeed

ID: ssis-wwi-custom:package:wwi_sales.sls_export_partnerfeed. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L174](../../exports/discovery/ssis-wwi-custom-git.jsonl#L174).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Sales.SLS_Load_PromotionRedemption

ID: ssis-wwi-custom:package:wwi_sales.sls_load_promotionredemption. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L175](../../exports/discovery/ssis-wwi-custom-git.jsonl#L175).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Sales.SLS_Load_QuotaAttainment

ID: ssis-wwi-custom:package:wwi_sales.sls_load_quotaattainment. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L176](../../exports/discovery/ssis-wwi-custom-git.jsonl#L176).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Sales.SLS_NA_Load_Commission

ID: ssis-wwi-custom:package:wwi_sales.sls_na_load_commission. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L177](../../exports/discovery/ssis-wwi-custom-git.jsonl#L177).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Staging.STG_Load_ApInvoice

ID: ssis-wwi-custom:package:wwi_staging.stg_load_apinvoice. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L61](../../exports/discovery/ssis-wwi-custom-git.jsonl#L61).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Staging.STG_Load_CostCenter

ID: ssis-wwi-custom:package:wwi_staging.stg_load_costcenter. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L62](../../exports/discovery/ssis-wwi-custom-git.jsonl#L62).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Staging.STG_Load_Currency

ID: ssis-wwi-custom:package:wwi_staging.stg_load_currency. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L63](../../exports/discovery/ssis-wwi-custom-git.jsonl#L63).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Staging.STG_Load_Customer

ID: ssis-wwi-custom:package:wwi_staging.stg_load_customer. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L64](../../exports/discovery/ssis-wwi-custom-git.jsonl#L64).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Staging.STG_Load_CustomerAddress

ID: ssis-wwi-custom:package:wwi_staging.stg_load_customeraddress. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L65](../../exports/discovery/ssis-wwi-custom-git.jsonl#L65).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Staging.STG_Load_Employee

ID: ssis-wwi-custom:package:wwi_staging.stg_load_employee. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L66](../../exports/discovery/ssis-wwi-custom-git.jsonl#L66).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Staging.STG_Load_Geography

ID: ssis-wwi-custom:package:wwi_staging.stg_load_geography. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L67](../../exports/discovery/ssis-wwi-custom-git.jsonl#L67).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Staging.STG_Load_GlJournal

ID: ssis-wwi-custom:package:wwi_staging.stg_load_gljournal. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L68](../../exports/discovery/ssis-wwi-custom-git.jsonl#L68).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Staging.STG_Load_LoyaltyLedger

ID: ssis-wwi-custom:package:wwi_staging.stg_load_loyaltyledger. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L69](../../exports/discovery/ssis-wwi-custom-git.jsonl#L69).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Staging.STG_Load_Order

ID: ssis-wwi-custom:package:wwi_staging.stg_load_order. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L70](../../exports/discovery/ssis-wwi-custom-git.jsonl#L70).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Staging.STG_Load_PartnerSale

ID: ssis-wwi-custom:package:wwi_staging.stg_load_partnersale. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L71](../../exports/discovery/ssis-wwi-custom-git.jsonl#L71).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Staging.STG_Load_Payment

ID: ssis-wwi-custom:package:wwi_staging.stg_load_payment. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L72](../../exports/discovery/ssis-wwi-custom-git.jsonl#L72).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Staging.STG_Load_Product

ID: ssis-wwi-custom:package:wwi_staging.stg_load_product. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L73](../../exports/discovery/ssis-wwi-custom-git.jsonl#L73).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Staging.STG_Load_PromotionAndTerritory

ID: ssis-wwi-custom:package:wwi_staging.stg_load_promotionandterritory. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L74](../../exports/discovery/ssis-wwi-custom-git.jsonl#L74).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Staging.STG_Load_PurchaseOrder

ID: ssis-wwi-custom:package:wwi_staging.stg_load_purchaseorder. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L75](../../exports/discovery/ssis-wwi-custom-git.jsonl#L75).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Staging.STG_Load_ReturnAndCredit

ID: ssis-wwi-custom:package:wwi_staging.stg_load_returnandcredit. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L76](../../exports/discovery/ssis-wwi-custom-git.jsonl#L76).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Staging.STG_Load_Sale

ID: ssis-wwi-custom:package:wwi_staging.stg_load_sale. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L77](../../exports/discovery/ssis-wwi-custom-git.jsonl#L77).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Staging.STG_Load_Shipment

ID: ssis-wwi-custom:package:wwi_staging.stg_load_shipment. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L78](../../exports/discovery/ssis-wwi-custom-git.jsonl#L78).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Staging.STG_Load_StockItem

ID: ssis-wwi-custom:package:wwi_staging.stg_load_stockitem. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L79](../../exports/discovery/ssis-wwi-custom-git.jsonl#L79).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Staging.STG_Load_StockMovement

ID: ssis-wwi-custom:package:wwi_staging.stg_load_stockmovement. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L80](../../exports/discovery/ssis-wwi-custom-git.jsonl#L80).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Staging.STG_Load_Supplier

ID: ssis-wwi-custom:package:wwi_staging.stg_load_supplier. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L81](../../exports/discovery/ssis-wwi-custom-git.jsonl#L81).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Staging.STG_Load_TaxAndTerms

ID: ssis-wwi-custom:package:wwi_staging.stg_load_taxandterms. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L82](../../exports/discovery/ssis-wwi-custom-git.jsonl#L82).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Staging.STG_Load_VendorContract

ID: ssis-wwi-custom:package:wwi_staging.stg_load_vendorcontract. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L83](../../exports/discovery/ssis-wwi-custom-git.jsonl#L83).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Staging.STG_Load_WebSession

ID: ssis-wwi-custom:package:wwi_staging.stg_load_websession. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L84](../../exports/discovery/ssis-wwi-custom-git.jsonl#L84).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Staging.STG_Work_CustomerDedup

ID: ssis-wwi-custom:package:wwi_staging.stg_work_customerdedup. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L85](../../exports/discovery/ssis-wwi-custom-git.jsonl#L85).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Staging.STG_Work_InventoryPosition

ID: ssis-wwi-custom:package:wwi_staging.stg_work_inventoryposition. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L86](../../exports/discovery/ssis-wwi-custom-git.jsonl#L86).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Staging.STG_Work_PaymentMatch

ID: ssis-wwi-custom:package:wwi_staging.stg_work_paymentmatch. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L87](../../exports/discovery/ssis-wwi-custom-git.jsonl#L87).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_Staging.STG_Work_ProductCrosswalk

ID: ssis-wwi-custom:package:wwi_staging.stg_work_productcrosswalk. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [ssis-wwi-custom-git.jsonl#L88](../../exports/discovery/ssis-wwi-custom-git.jsonl#L88).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.
