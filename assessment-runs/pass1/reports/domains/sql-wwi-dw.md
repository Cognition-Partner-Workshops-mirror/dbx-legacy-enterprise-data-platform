# Domain appendix: sql-wwi-dw

Run e1-wwi-pass1 · legacy input 137c0c044ae9f19e3e29f16dabe02a7a863d2fce

Records: 330. Owner role: technical owner. Scope, runtime evidence and unresolved relationships vary by asset.

## etl.ufn_GetConfigurationValue

ID: sql-wwi-dw:function:etl.ufn_getconfigurationvalue. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_function.
Evidence: [sql-wwi-dw-git.jsonl#L39](../../exports/discovery/sql-wwi-dw-git.jsonl#L39), [sql-wwi-dw-objects.jsonl#L100](../../exports/discovery/sql-wwi-dw-objects.jsonl#L100), [sql-wwi-dw-objects.csv#L101](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L101).
Resolved: reads → sql-wwi-dw:table:etl.configuration. Unresolved: 4 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-032. Questions: Q-005, Q-008.

## Integration.GenerateDateDimensionColumns

ID: sql-wwi-dw:function:integration.generatedatedimensioncolumns. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_function.
Evidence: [sql-wwi-dw-git.jsonl#L258](../../exports/discovery/sql-wwi-dw-git.jsonl#L258), [sql-wwi-dw-objects.jsonl#L163](../../exports/discovery/sql-wwi-dw-objects.jsonl#L163), [sql-wwi-dw-objects.csv#L164](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L164).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-010. Questions: Q-005, Q-008.

## PF_Date

ID: sql-wwi-dw:other:pf_date. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-dw-git.jsonl#L308](../../exports/discovery/sql-wwi-dw-git.jsonl#L308).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## PS_Date

ID: sql-wwi-dw:other:ps_date. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-dw-git.jsonl#L309](../../exports/discovery/sql-wwi-dw-git.jsonl#L309).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Application.Configuration_ApplyPartitionedColumnstoreIndexing

ID: sql-wwi-dw:procedure:application.configuration_applypartitionedcolumnstoreindexing. Depth: inventory. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-objects.jsonl#L13](../../exports/discovery/sql-wwi-dw-objects.jsonl#L13), [sql-wwi-dw-objects.csv#L14](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L14).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-010. Questions: Q-005, Q-008.

## Application.Configuration_ApplyPolybase

ID: sql-wwi-dw:procedure:application.configuration_applypolybase. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L241](../../exports/discovery/sql-wwi-dw-git.jsonl#L241), [sql-wwi-dw-objects.jsonl#L14](../../exports/discovery/sql-wwi-dw-objects.jsonl#L14), [sql-wwi-dw-objects.csv#L15](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L15).
Resolved: none. Unresolved: 13 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-010. Questions: Q-005, Q-008.

## Application.Configuration_ConfigureForEnterpriseEdition

ID: sql-wwi-dw:procedure:application.configuration_configureforenterpriseedition. Depth: inventory. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-objects.jsonl#L15](../../exports/discovery/sql-wwi-dw-objects.jsonl#L15), [sql-wwi-dw-objects.csv#L16](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L16).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-010. Questions: Q-005, Q-008.

## Application.Configuration_EnableInMemory

ID: sql-wwi-dw:procedure:application.configuration_enableinmemory. Depth: inventory. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-objects.jsonl#L16](../../exports/discovery/sql-wwi-dw-objects.jsonl#L16), [sql-wwi-dw-objects.csv#L17](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L17).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-010. Questions: Q-005, Q-008.

## Application.Configuration_PopulateLargeSaleTable

ID: sql-wwi-dw:procedure:application.configuration_populatelargesaletable. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L242](../../exports/discovery/sql-wwi-dw-git.jsonl#L242), [sql-wwi-dw-objects.jsonl#L17](../../exports/discovery/sql-wwi-dw-objects.jsonl#L17), [sql-wwi-dw-objects.csv#L18](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L18).
Resolved: reads → sql-wwi-dw:table:fact.sale; writes → sql-wwi-dw:table:integration.lineage. Unresolved: 39 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-052. Questions: Q-005, Q-008.

## Application.Configuration_ReseedETL

ID: sql-wwi-dw:procedure:application.configuration_reseedetl. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L243](../../exports/discovery/sql-wwi-dw-git.jsonl#L243), [sql-wwi-dw-objects.jsonl#L18](../../exports/discovery/sql-wwi-dw-objects.jsonl#L18), [sql-wwi-dw-objects.csv#L19](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L19).
Resolved: reads → sql-wwi-dw:table:dimension.city; reads → sql-wwi-dw:table:dimension.customer; reads → sql-wwi-dw:table:dimension.employee; reads → sql-wwi-dw:table:dimension.payment%20method; reads → sql-wwi-dw:table:dimension.stock%20item; reads → sql-wwi-dw:table:dimension.supplier; reads → sql-wwi-dw:table:dimension.transaction%20type; reads → sql-wwi-dw:table:fact.movement; reads → sql-wwi-dw:table:fact.order; reads → sql-wwi-dw:table:fact.purchase; reads → sql-wwi-dw:table:fact.sale; reads → sql-wwi-dw:table:fact.stock%20holding; reads → sql-wwi-dw:table:fact.transaction; writes → sql-wwi-dw:table:dimension.city; writes → sql-wwi-dw:table:dimension.customer; writes → sql-wwi-dw:table:dimension.employee; writes → sql-wwi-dw:table:dimension.payment%20method; writes → sql-wwi-dw:table:dimension.stock%20item; writes → sql-wwi-dw:table:dimension.supplier; writes → sql-wwi-dw:table:dimension.transaction%20type; writes → sql-wwi-dw:table:integration.etl%20cutoff. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-052. Questions: Q-005, Q-008.

## etl.usp_AssertRowCountReconciliation

ID: sql-wwi-dw:procedure:etl.usp_assertrowcountreconciliation. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L35](../../exports/discovery/sql-wwi-dw-git.jsonl#L35), [sql-wwi-dw-objects.jsonl#L101](../../exports/discovery/sql-wwi-dw-objects.jsonl#L101), [sql-wwi-dw-objects.csv#L102](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L102).
Resolved: reads → sql-wwi-dw:table:etl.reconciliationexemption; writes → sql-wwi-dw:table:etl.errorlog. Unresolved: 13 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-032. Questions: Q-005, Q-008.

## etl.usp_AssertRowCountTolerance

ID: sql-wwi-dw:procedure:etl.usp_assertrowcounttolerance. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L36](../../exports/discovery/sql-wwi-dw-git.jsonl#L36), [sql-wwi-dw-objects.jsonl#L102](../../exports/discovery/sql-wwi-dw-objects.jsonl#L102), [sql-wwi-dw-objects.csv#L103](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L103).
Resolved: reads → sql-wwi-dw:table:etl.packageexecution; reads → sql-wwi-dw:table:etl.reconciliationexemption; reads → sql-wwi-dw:table:etl.rowcountaudit. Unresolved: 21 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-066. Questions: Q-005, Q-008.

## etl.usp_EndBatch

ID: sql-wwi-dw:procedure:etl.usp_endbatch. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L37](../../exports/discovery/sql-wwi-dw-git.jsonl#L37), [sql-wwi-dw-objects.jsonl#L103](../../exports/discovery/sql-wwi-dw-objects.jsonl#L103), [sql-wwi-dw-objects.csv#L104](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L104).
Resolved: reads → sql-wwi-dw:table:etl.errorlog; reads → sql-wwi-dw:table:etl.packageexecution; writes → sql-wwi-dw:table:etl.batch; writes → sql-wwi-dw:table:etl.batchstep. Unresolved: 4 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-052. Questions: Q-005, Q-008.

## etl.usp_EndBatchStep

ID: sql-wwi-dw:procedure:etl.usp_endbatchstep. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L55](../../exports/discovery/sql-wwi-dw-git.jsonl#L55), [sql-wwi-dw-objects.jsonl#L104](../../exports/discovery/sql-wwi-dw-objects.jsonl#L104), [sql-wwi-dw-objects.csv#L105](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L105).
Resolved: writes → sql-wwi-dw:table:etl.batchstep. Unresolved: 4 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-009. Questions: Q-005, Q-008.

## etl.usp_EvaluateDataQualityRules

ID: sql-wwi-dw:procedure:etl.usp_evaluatedataqualityrules. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Refactor — High risk or temporal row-by-row procedure; set-oriented refactor for owner review. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L38](../../exports/discovery/sql-wwi-dw-git.jsonl#L38), [sql-wwi-dw-objects.jsonl#L105](../../exports/discovery/sql-wwi-dw-objects.jsonl#L105), [sql-wwi-dw-objects.csv#L106](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L106).
Resolved: reads → sql-wwi-dw:table:etl.dataqualityrule; writes → sql-wwi-dw:table:etl.dataqualityresult. Unresolved: 22 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-032. Questions: Q-005, Q-008.

## etl.usp_GetConfiguration

ID: sql-wwi-dw:procedure:etl.usp_getconfiguration. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L40](../../exports/discovery/sql-wwi-dw-git.jsonl#L40), [sql-wwi-dw-objects.jsonl#L106](../../exports/discovery/sql-wwi-dw-objects.jsonl#L106), [sql-wwi-dw-objects.csv#L107](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L107).
Resolved: none. Unresolved: 6 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-008. Questions: Q-005, Q-008.

## etl.usp_GetWatermark

ID: sql-wwi-dw:procedure:etl.usp_getwatermark. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L41](../../exports/discovery/sql-wwi-dw-git.jsonl#L41), [sql-wwi-dw-objects.jsonl#L107](../../exports/discovery/sql-wwi-dw-objects.jsonl#L107), [sql-wwi-dw-objects.csv#L108](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L108).
Resolved: reads → sql-wwi-dw:table:etl.configuration; reads → sql-wwi-dw:table:etl.watermark; writes → sql-wwi-dw:table:etl.watermark. Unresolved: 13 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-034. Questions: Q-005, Q-008.

## etl.usp_LogError

ID: sql-wwi-dw:procedure:etl.usp_logerror. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L42](../../exports/discovery/sql-wwi-dw-git.jsonl#L42), [sql-wwi-dw-objects.jsonl#L108](../../exports/discovery/sql-wwi-dw-objects.jsonl#L108), [sql-wwi-dw-objects.csv#L109](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L109).
Resolved: reads → sql-wwi-dw:table:etl.packageexecution; writes → sql-wwi-dw:table:etl.errorlog. Unresolved: 10 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-052. Questions: Q-005, Q-008.

## etl.usp_LogPackageEnd

ID: sql-wwi-dw:procedure:etl.usp_logpackageend. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L43](../../exports/discovery/sql-wwi-dw-git.jsonl#L43), [sql-wwi-dw-objects.jsonl#L109](../../exports/discovery/sql-wwi-dw-objects.jsonl#L109), [sql-wwi-dw-objects.csv#L110](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L110).
Resolved: reads → sql-wwi-dw:table:etl.configuration; reads → sql-wwi-dw:table:etl.packageexecution; writes → sql-wwi-dw:table:etl.errorlog; writes → sql-wwi-dw:table:etl.packageexecution. Unresolved: 5 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-052. Questions: Q-005, Q-008.

## etl.usp_LogPackageStart

ID: sql-wwi-dw:procedure:etl.usp_logpackagestart. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L44](../../exports/discovery/sql-wwi-dw-git.jsonl#L44), [sql-wwi-dw-objects.jsonl#L110](../../exports/discovery/sql-wwi-dw-objects.jsonl#L110), [sql-wwi-dw-objects.csv#L111](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L111).
Resolved: reads → sql-wwi-dw:table:etl.batchstep; reads → sql-wwi-dw:table:etl.packageexecution; writes → sql-wwi-dw:table:etl.packageexecution. Unresolved: 5 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-052. Questions: Q-005, Q-008.

## etl.usp_LogReject

ID: sql-wwi-dw:procedure:etl.usp_logreject. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L45](../../exports/discovery/sql-wwi-dw-git.jsonl#L45), [sql-wwi-dw-objects.jsonl#L111](../../exports/discovery/sql-wwi-dw-objects.jsonl#L111), [sql-wwi-dw-objects.csv#L112](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L112).
Resolved: none. Unresolved: 4 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-008. Questions: Q-005, Q-008.

## etl.usp_LogRejectedRecord

ID: sql-wwi-dw:procedure:etl.usp_logrejectedrecord. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L46](../../exports/discovery/sql-wwi-dw-git.jsonl#L46), [sql-wwi-dw-objects.jsonl#L112](../../exports/discovery/sql-wwi-dw-objects.jsonl#L112), [sql-wwi-dw-objects.csv#L113](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L113).
Resolved: writes → sql-wwi-dw:table:etl.packageexecution; writes → sql-wwi-dw:table:etl.rejectedrecord. Unresolved: 5 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-009. Questions: Q-005, Q-008.

## etl.usp_LogRejectedRecordSet

ID: sql-wwi-dw:procedure:etl.usp_logrejectedrecordset. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L48](../../exports/discovery/sql-wwi-dw-git.jsonl#L48), [sql-wwi-dw-objects.jsonl#L113](../../exports/discovery/sql-wwi-dw-objects.jsonl#L113), [sql-wwi-dw-objects.csv#L114](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L114).
Resolved: reads → sql-wwi-dw:table:etl.packageexecution; reads → sql-wwi-dw:table:etl.rejectedrecordstaging; writes → sql-wwi-dw:table:etl.rejectedrecord; writes → sql-wwi-dw:table:etl.rejectedrecordstaging. Unresolved: 8 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-052. Questions: Q-005, Q-008.

## etl.usp_LogRowCount

ID: sql-wwi-dw:procedure:etl.usp_logrowcount. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L49](../../exports/discovery/sql-wwi-dw-git.jsonl#L49), [sql-wwi-dw-objects.jsonl#L114](../../exports/discovery/sql-wwi-dw-objects.jsonl#L114), [sql-wwi-dw-objects.csv#L115](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L115).
Resolved: reads → sql-wwi-dw:table:etl.packageexecution; writes → sql-wwi-dw:table:etl.rowcountaudit. Unresolved: 4 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-052. Questions: Q-005, Q-008.

## etl.usp_PurgeControlHistory

ID: sql-wwi-dw:procedure:etl.usp_purgecontrolhistory. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L51](../../exports/discovery/sql-wwi-dw-git.jsonl#L51), [sql-wwi-dw-objects.jsonl#L115](../../exports/discovery/sql-wwi-dw-objects.jsonl#L115), [sql-wwi-dw-objects.csv#L116](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L116).
Resolved: reads → sql-wwi-dw:table:etl.batch; reads → sql-wwi-dw:table:etl.batchstep; reads → sql-wwi-dw:table:etl.controlpurgeaudit; reads → sql-wwi-dw:table:etl.dataqualityresult; reads → sql-wwi-dw:table:etl.errorlog; reads → sql-wwi-dw:table:etl.packageexecution; reads → sql-wwi-dw:table:etl.rejectedrecord; reads → sql-wwi-dw:table:etl.rowcountaudit; writes → sql-wwi-dw:table:etl.batch; writes → sql-wwi-dw:table:etl.batchstep; writes → sql-wwi-dw:table:etl.controlpurgeaudit; writes → sql-wwi-dw:table:etl.dataqualityresult; writes → sql-wwi-dw:table:etl.errorlog; writes → sql-wwi-dw:table:etl.rejectedrecord; writes → sql-wwi-dw:table:etl.rejectedrecordstaging. Unresolved: 26 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-052. Questions: Q-005, Q-008.

## etl.usp_SetWatermark

ID: sql-wwi-dw:procedure:etl.usp_setwatermark. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L52](../../exports/discovery/sql-wwi-dw-git.jsonl#L52), [sql-wwi-dw-objects.jsonl#L116](../../exports/discovery/sql-wwi-dw-objects.jsonl#L116), [sql-wwi-dw-objects.csv#L117](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L117).
Resolved: reads → sql-wwi-dw:table:etl.watermark; writes → sql-wwi-dw:table:etl.errorlog; writes → sql-wwi-dw:table:etl.watermark. Unresolved: 11 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-034. Questions: Q-005, Q-008.

## etl.usp_StartBatch

ID: sql-wwi-dw:procedure:etl.usp_startbatch. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L53](../../exports/discovery/sql-wwi-dw-git.jsonl#L53), [sql-wwi-dw-objects.jsonl#L117](../../exports/discovery/sql-wwi-dw-objects.jsonl#L117), [sql-wwi-dw-objects.csv#L118](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L118).
Resolved: depends_on → sql-wwi-dw:table:etl.batch; depends_on → sql-wwi-dw:table:etl.configuration; reads → sql-wwi-dw:table:etl.batch; reads → sql-wwi-dw:table:etl.configuration; writes → sql-wwi-dw:table:etl.batch. Unresolved: 9 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-052. Questions: Q-005, Q-008.

## etl.usp_StartBatchStep

ID: sql-wwi-dw:procedure:etl.usp_startbatchstep. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L54](../../exports/discovery/sql-wwi-dw-git.jsonl#L54), [sql-wwi-dw-objects.jsonl#L118](../../exports/discovery/sql-wwi-dw-objects.jsonl#L118), [sql-wwi-dw-objects.csv#L119](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L119).
Resolved: reads → sql-wwi-dw:table:etl.batchstep; writes → sql-wwi-dw:table:etl.batchstep. Unresolved: 4 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-052. Questions: Q-005, Q-008.

## Integration.GetLastETLCutoffTime

ID: sql-wwi-dw:procedure:integration.getlastetlcutofftime. Depth: parsed. Fixture presence: True; drift: definition_differs.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L259](../../exports/discovery/sql-wwi-dw-git.jsonl#L259), [sql-wwi-dw-objects.jsonl#L164](../../exports/discovery/sql-wwi-dw-objects.jsonl#L164), [sql-wwi-dw-objects.csv#L165](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L165).
Resolved: reads → sql-wwi-dw:table:integration.etl%20cutoff. Unresolved: 7 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-066. Questions: Q-005, Q-008.

## Integration.GetLineageKey

ID: sql-wwi-dw:procedure:integration.getlineagekey. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L260](../../exports/discovery/sql-wwi-dw-git.jsonl#L260), [sql-wwi-dw-objects.jsonl#L165](../../exports/discovery/sql-wwi-dw-objects.jsonl#L165), [sql-wwi-dw-objects.csv#L166](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L166).
Resolved: writes → sql-wwi-dw:table:integration.lineage. Unresolved: 4 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-010. Questions: Q-005, Q-008.

## Integration.MigrateStagedCityData

ID: sql-wwi-dw:procedure:integration.migratestagedcitydata. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L261](../../exports/discovery/sql-wwi-dw-git.jsonl#L261), [sql-wwi-dw-objects.jsonl#L168](../../exports/discovery/sql-wwi-dw-objects.jsonl#L168), [sql-wwi-dw-objects.csv#L169](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L169).
Resolved: reads → sql-wwi-dw:table:dimension.city; reads → sql-wwi-dw:table:integration.city_staging; reads → sql-wwi-dw:table:integration.etl%20cutoff; reads → sql-wwi-dw:table:integration.lineage; writes → sql-wwi-dw:table:dimension.city; writes → sql-wwi-dw:table:integration.etl%20cutoff; writes → sql-wwi-dw:table:integration.lineage. Unresolved: 7 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-052. Questions: Q-005, Q-008.

## Integration.MigrateStagedCustomerData

ID: sql-wwi-dw:procedure:integration.migratestagedcustomerdata. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L262](../../exports/discovery/sql-wwi-dw-git.jsonl#L262), [sql-wwi-dw-objects.jsonl#L169](../../exports/discovery/sql-wwi-dw-objects.jsonl#L169), [sql-wwi-dw-objects.csv#L170](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L170).
Resolved: reads → sql-wwi-dw:table:dimension.customer; reads → sql-wwi-dw:table:integration.customer_staging; reads → sql-wwi-dw:table:integration.etl%20cutoff; reads → sql-wwi-dw:table:integration.lineage; writes → sql-wwi-dw:table:dimension.customer; writes → sql-wwi-dw:table:integration.etl%20cutoff; writes → sql-wwi-dw:table:integration.lineage. Unresolved: 7 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-052. Questions: Q-005, Q-008.

## Integration.MigrateStagedEmployeeData

ID: sql-wwi-dw:procedure:integration.migratestagedemployeedata. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L263](../../exports/discovery/sql-wwi-dw-git.jsonl#L263), [sql-wwi-dw-objects.jsonl#L170](../../exports/discovery/sql-wwi-dw-objects.jsonl#L170), [sql-wwi-dw-objects.csv#L171](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L171).
Resolved: reads → sql-wwi-dw:table:dimension.employee; reads → sql-wwi-dw:table:integration.employee_staging; reads → sql-wwi-dw:table:integration.etl%20cutoff; reads → sql-wwi-dw:table:integration.lineage; writes → sql-wwi-dw:table:dimension.employee; writes → sql-wwi-dw:table:integration.etl%20cutoff; writes → sql-wwi-dw:table:integration.lineage. Unresolved: 7 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-052. Questions: Q-005, Q-008.

## Integration.MigrateStagedMovementData

ID: sql-wwi-dw:procedure:integration.migratestagedmovementdata. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L264](../../exports/discovery/sql-wwi-dw-git.jsonl#L264), [sql-wwi-dw-objects.jsonl#L171](../../exports/discovery/sql-wwi-dw-objects.jsonl#L171), [sql-wwi-dw-objects.csv#L172](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L172).
Resolved: reads → sql-wwi-dw:table:dimension.customer; reads → sql-wwi-dw:table:dimension.stock%20item; reads → sql-wwi-dw:table:dimension.supplier; reads → sql-wwi-dw:table:dimension.transaction%20type; reads → sql-wwi-dw:table:integration.etl%20cutoff; reads → sql-wwi-dw:table:integration.lineage; reads → sql-wwi-dw:table:integration.movement_staging; writes → sql-wwi-dw:table:integration.etl%20cutoff; writes → sql-wwi-dw:table:integration.lineage. Unresolved: 17 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-052. Questions: Q-005, Q-008.

## Integration.MigrateStagedOrderData

ID: sql-wwi-dw:procedure:integration.migratestagedorderdata. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L265](../../exports/discovery/sql-wwi-dw-git.jsonl#L265), [sql-wwi-dw-objects.jsonl#L172](../../exports/discovery/sql-wwi-dw-objects.jsonl#L172), [sql-wwi-dw-objects.csv#L173](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L173).
Resolved: reads → sql-wwi-dw:table:dimension.city; reads → sql-wwi-dw:table:dimension.customer; reads → sql-wwi-dw:table:dimension.employee; reads → sql-wwi-dw:table:dimension.stock%20item; reads → sql-wwi-dw:table:integration.etl%20cutoff; reads → sql-wwi-dw:table:integration.lineage; reads → sql-wwi-dw:table:integration.order_staging; writes → sql-wwi-dw:table:fact.order; writes → sql-wwi-dw:table:integration.etl%20cutoff; writes → sql-wwi-dw:table:integration.lineage. Unresolved: 6 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-052. Questions: Q-005, Q-008.

## Integration.MigrateStagedPaymentMethodData

ID: sql-wwi-dw:procedure:integration.migratestagedpaymentmethoddata. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L266](../../exports/discovery/sql-wwi-dw-git.jsonl#L266), [sql-wwi-dw-objects.jsonl#L173](../../exports/discovery/sql-wwi-dw-objects.jsonl#L173), [sql-wwi-dw-objects.csv#L174](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L174).
Resolved: reads → sql-wwi-dw:table:dimension.payment%20method; reads → sql-wwi-dw:table:integration.etl%20cutoff; reads → sql-wwi-dw:table:integration.lineage; reads → sql-wwi-dw:table:integration.paymentmethod_staging; writes → sql-wwi-dw:table:dimension.payment%20method; writes → sql-wwi-dw:table:integration.etl%20cutoff; writes → sql-wwi-dw:table:integration.lineage. Unresolved: 7 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-052. Questions: Q-005, Q-008.

## Integration.MigrateStagedPurchaseData

ID: sql-wwi-dw:procedure:integration.migratestagedpurchasedata. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L267](../../exports/discovery/sql-wwi-dw-git.jsonl#L267), [sql-wwi-dw-objects.jsonl#L174](../../exports/discovery/sql-wwi-dw-objects.jsonl#L174), [sql-wwi-dw-objects.csv#L175](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L175).
Resolved: reads → sql-wwi-dw:table:dimension.stock%20item; reads → sql-wwi-dw:table:dimension.supplier; reads → sql-wwi-dw:table:integration.etl%20cutoff; reads → sql-wwi-dw:table:integration.lineage; reads → sql-wwi-dw:table:integration.purchase_staging; writes → sql-wwi-dw:table:fact.purchase; writes → sql-wwi-dw:table:integration.etl%20cutoff; writes → sql-wwi-dw:table:integration.lineage. Unresolved: 6 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-052. Questions: Q-005, Q-008.

## Integration.MigrateStagedSaleData

ID: sql-wwi-dw:procedure:integration.migratestagedsaledata. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L268](../../exports/discovery/sql-wwi-dw-git.jsonl#L268), [sql-wwi-dw-objects.jsonl#L175](../../exports/discovery/sql-wwi-dw-objects.jsonl#L175), [sql-wwi-dw-objects.csv#L176](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L176).
Resolved: reads → sql-wwi-dw:table:dimension.city; reads → sql-wwi-dw:table:dimension.customer; reads → sql-wwi-dw:table:dimension.employee; reads → sql-wwi-dw:table:dimension.stock%20item; reads → sql-wwi-dw:table:integration.etl%20cutoff; reads → sql-wwi-dw:table:integration.lineage; reads → sql-wwi-dw:table:integration.sale_staging; writes → sql-wwi-dw:table:fact.sale; writes → sql-wwi-dw:table:integration.etl%20cutoff; writes → sql-wwi-dw:table:integration.lineage. Unresolved: 6 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-052. Questions: Q-005, Q-008.

## Integration.MigrateStagedStockHoldingData

ID: sql-wwi-dw:procedure:integration.migratestagedstockholdingdata. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L269](../../exports/discovery/sql-wwi-dw-git.jsonl#L269), [sql-wwi-dw-objects.jsonl#L176](../../exports/discovery/sql-wwi-dw-objects.jsonl#L176), [sql-wwi-dw-objects.csv#L177](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L177).
Resolved: reads → sql-wwi-dw:table:dimension.stock%20item; reads → sql-wwi-dw:table:fact.stock%20holding; reads → sql-wwi-dw:table:integration.etl%20cutoff; reads → sql-wwi-dw:table:integration.lineage; reads → sql-wwi-dw:table:integration.stockholding_staging; writes → sql-wwi-dw:table:fact.stock%20holding; writes → sql-wwi-dw:table:integration.etl%20cutoff; writes → sql-wwi-dw:table:integration.lineage. Unresolved: 5 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-052. Questions: Q-005, Q-008.

## Integration.MigrateStagedStockItemData

ID: sql-wwi-dw:procedure:integration.migratestagedstockitemdata. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L270](../../exports/discovery/sql-wwi-dw-git.jsonl#L270), [sql-wwi-dw-objects.jsonl#L177](../../exports/discovery/sql-wwi-dw-objects.jsonl#L177), [sql-wwi-dw-objects.csv#L178](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L178).
Resolved: reads → sql-wwi-dw:table:dimension.stock%20item; reads → sql-wwi-dw:table:integration.etl%20cutoff; reads → sql-wwi-dw:table:integration.lineage; reads → sql-wwi-dw:table:integration.stockitem_staging; writes → sql-wwi-dw:table:dimension.stock%20item; writes → sql-wwi-dw:table:integration.etl%20cutoff; writes → sql-wwi-dw:table:integration.lineage. Unresolved: 7 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-053. Questions: Q-005, Q-008.

## Integration.MigrateStagedSupplierData

ID: sql-wwi-dw:procedure:integration.migratestagedsupplierdata. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L271](../../exports/discovery/sql-wwi-dw-git.jsonl#L271), [sql-wwi-dw-objects.jsonl#L178](../../exports/discovery/sql-wwi-dw-objects.jsonl#L178), [sql-wwi-dw-objects.csv#L179](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L179).
Resolved: reads → sql-wwi-dw:table:dimension.supplier; reads → sql-wwi-dw:table:integration.etl%20cutoff; reads → sql-wwi-dw:table:integration.lineage; reads → sql-wwi-dw:table:integration.supplier_staging; writes → sql-wwi-dw:table:dimension.supplier; writes → sql-wwi-dw:table:integration.etl%20cutoff; writes → sql-wwi-dw:table:integration.lineage. Unresolved: 7 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-053. Questions: Q-005, Q-008.

## Integration.MigrateStagedTransactionData

ID: sql-wwi-dw:procedure:integration.migratestagedtransactiondata. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L272](../../exports/discovery/sql-wwi-dw-git.jsonl#L272), [sql-wwi-dw-objects.jsonl#L179](../../exports/discovery/sql-wwi-dw-objects.jsonl#L179), [sql-wwi-dw-objects.csv#L180](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L180).
Resolved: reads → sql-wwi-dw:table:dimension.customer; reads → sql-wwi-dw:table:dimension.payment%20method; reads → sql-wwi-dw:table:dimension.supplier; reads → sql-wwi-dw:table:dimension.transaction%20type; reads → sql-wwi-dw:table:integration.etl%20cutoff; reads → sql-wwi-dw:table:integration.lineage; reads → sql-wwi-dw:table:integration.transaction_staging; writes → sql-wwi-dw:table:fact.transaction; writes → sql-wwi-dw:table:integration.etl%20cutoff; writes → sql-wwi-dw:table:integration.lineage. Unresolved: 5 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-053. Questions: Q-005, Q-008.

## Integration.MigrateStagedTransactionTypeData

ID: sql-wwi-dw:procedure:integration.migratestagedtransactiontypedata. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L273](../../exports/discovery/sql-wwi-dw-git.jsonl#L273), [sql-wwi-dw-objects.jsonl#L180](../../exports/discovery/sql-wwi-dw-objects.jsonl#L180), [sql-wwi-dw-objects.csv#L181](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L181).
Resolved: reads → sql-wwi-dw:table:dimension.transaction%20type; reads → sql-wwi-dw:table:integration.etl%20cutoff; reads → sql-wwi-dw:table:integration.lineage; reads → sql-wwi-dw:table:integration.transactiontype_staging; writes → sql-wwi-dw:table:dimension.transaction%20type; writes → sql-wwi-dw:table:integration.etl%20cutoff; writes → sql-wwi-dw:table:integration.lineage. Unresolved: 7 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-053. Questions: Q-005, Q-008.

## Integration.PopulateDateDimensionForYear

ID: sql-wwi-dw:procedure:integration.populatedatedimensionforyear. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L274](../../exports/discovery/sql-wwi-dw-git.jsonl#L274), [sql-wwi-dw-objects.jsonl#L184](../../exports/discovery/sql-wwi-dw-objects.jsonl#L184), [sql-wwi-dw-objects.csv#L185](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L185).
Resolved: writes → sql-wwi-dw:table:dimension.date. Unresolved: 12 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-008. Questions: Q-005, Q-008.

## Integration.usp_AllocateDimensionKeyRange

ID: sql-wwi-dw:procedure:integration.usp_allocatedimensionkeyrange. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L63](../../exports/discovery/sql-wwi-dw-git.jsonl#L63), [sql-wwi-dw-objects.jsonl#L192](../../exports/discovery/sql-wwi-dw-objects.jsonl#L192), [sql-wwi-dw-objects.csv#L193](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L193).
Resolved: reads → sql-wwi-dw:table:integration.dimensionkeyregistry; writes → sql-wwi-dw:table:integration.dimensionkeyregistry. Unresolved: 13 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-020. Questions: Q-005, Q-008.

## Integration.usp_ApplyFactCorrections

ID: sql-wwi-dw:procedure:integration.usp_applyfactcorrections. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L100](../../exports/discovery/sql-wwi-dw-git.jsonl#L100), [sql-wwi-dw-objects.jsonl#L193](../../exports/discovery/sql-wwi-dw-objects.jsonl#L193), [sql-wwi-dw-objects.csv#L194](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L194).
Resolved: reads → sql-wwi-dw:table:fact.sale; writes → sql-wwi-dw:table:fact.order; writes → sql-wwi-dw:table:fact.payment; writes → sql-wwi-dw:table:fact.sale. Unresolved: 34 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-053. Questions: Q-005, Q-008.

## Integration.usp_DeduplicateFactSale

ID: sql-wwi-dw:procedure:integration.usp_deduplicatefactsale. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L101](../../exports/discovery/sql-wwi-dw-git.jsonl#L101), [sql-wwi-dw-objects.jsonl#L194](../../exports/discovery/sql-wwi-dw-objects.jsonl#L194), [sql-wwi-dw-objects.csv#L195](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L195).
Resolved: reads → sql-wwi-dw:table:fact.sale; writes → sql-wwi-dw:table:fact.sale. Unresolved: 29 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-053. Questions: Q-005, Q-008.

## Integration.usp_EnrichInferredMembers

ID: sql-wwi-dw:procedure:integration.usp_enrichinferredmembers. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Refactor — High risk or temporal row-by-row procedure; set-oriented refactor for owner review. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L64](../../exports/discovery/sql-wwi-dw-git.jsonl#L64), [sql-wwi-dw-objects.jsonl#L195](../../exports/discovery/sql-wwi-dw-objects.jsonl#L195), [sql-wwi-dw-objects.csv#L196](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L196).
Resolved: reads → sql-wwi-dw:table:dimension.customer; reads → sql-wwi-dw:table:dimension.stock%20item; reads → sql-wwi-dw:table:integration.inferredmemberqueue; writes → sql-wwi-dw:table:etl.rejectedrecord; writes → sql-wwi-dw:table:integration.dimensionloadaudit; writes → sql-wwi-dw:table:integration.inferredmemberqueue. Unresolved: 31 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-053. Questions: Q-005, Q-008.

## Integration.usp_EnsureUnknownMembers

ID: sql-wwi-dw:procedure:integration.usp_ensureunknownmembers. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Refactor — High risk or temporal row-by-row procedure; set-oriented refactor for owner review. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L65](../../exports/discovery/sql-wwi-dw-git.jsonl#L65), [sql-wwi-dw-objects.jsonl#L196](../../exports/discovery/sql-wwi-dw-objects.jsonl#L196), [sql-wwi-dw-objects.csv#L197](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L197).
Resolved: reads → sql-wwi-dw:table:integration.dimensionkeyregistry; writes → sql-wwi-dw:table:integration.dimensionloadaudit. Unresolved: 48 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-032. Questions: Q-005, Q-008.

## Integration.usp_InsertInferredMember

ID: sql-wwi-dw:procedure:integration.usp_insertinferredmember. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L66](../../exports/discovery/sql-wwi-dw-git.jsonl#L66), [sql-wwi-dw-objects.jsonl#L197](../../exports/discovery/sql-wwi-dw-objects.jsonl#L197), [sql-wwi-dw-objects.csv#L198](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L198).
Resolved: reads → sql-wwi-dw:table:integration.dimensionkeyregistry; reads → sql-wwi-dw:table:integration.inferredmemberqueue; writes → sql-wwi-dw:table:dimension.city; writes → sql-wwi-dw:table:dimension.customer; writes → sql-wwi-dw:table:dimension.geography; writes → sql-wwi-dw:table:dimension.promotion; writes → sql-wwi-dw:table:dimension.stock%20item; writes → sql-wwi-dw:table:dimension.supplier; writes → sql-wwi-dw:table:integration.inferredmemberqueue. Unresolved: 15 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-053. Questions: Q-005, Q-008.

## Integration.usp_LoadBridgeCustomerBuyingGroup

ID: sql-wwi-dw:procedure:integration.usp_loadbridgecustomerbuyinggroup. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L67](../../exports/discovery/sql-wwi-dw-git.jsonl#L67), [sql-wwi-dw-objects.jsonl#L198](../../exports/discovery/sql-wwi-dw-objects.jsonl#L198), [sql-wwi-dw-objects.csv#L199](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L199).
Resolved: none. Unresolved: 8 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-008. Questions: Q-005, Q-008.

## Integration.usp_LoadBridgeEmployeeTerritory

ID: sql-wwi-dw:procedure:integration.usp_loadbridgeemployeeterritory. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L68](../../exports/discovery/sql-wwi-dw-git.jsonl#L68), [sql-wwi-dw-objects.jsonl#L199](../../exports/discovery/sql-wwi-dw-objects.jsonl#L199), [sql-wwi-dw-objects.csv#L200](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L200).
Resolved: none. Unresolved: 6 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-008. Questions: Q-005, Q-008.

## Integration.usp_LoadCustomerDemographicMiniDimension

ID: sql-wwi-dw:procedure:integration.usp_loadcustomerdemographicminidimension. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L69](../../exports/discovery/sql-wwi-dw-git.jsonl#L69), [sql-wwi-dw-objects.jsonl#L200](../../exports/discovery/sql-wwi-dw-objects.jsonl#L200), [sql-wwi-dw-objects.csv#L201](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L201).
Resolved: none. Unresolved: 5 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-008. Questions: Q-005, Q-008.

## Integration.usp_LoadFactCreditNote

ID: sql-wwi-dw:procedure:integration.usp_loadfactcreditnote. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L102](../../exports/discovery/sql-wwi-dw-git.jsonl#L102), [sql-wwi-dw-objects.jsonl#L201](../../exports/discovery/sql-wwi-dw-objects.jsonl#L201), [sql-wwi-dw-objects.csv#L202](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L202).
Resolved: reads → sql-wwi-dw:table:dimension.currency; reads → sql-wwi-dw:table:dimension.customer; reads → sql-wwi-dw:table:dimension.employee; reads → sql-wwi-dw:table:dimension.sales%20territory; reads → sql-wwi-dw:table:dimension.salesperson; reads → sql-wwi-dw:table:dimension.stock%20item; reads → sql-wwi-dw:table:fact.credit%20note; reads → sql-wwi-dw:table:fact.return; writes → sql-wwi-dw:table:fact.credit%20note. Unresolved: 23 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-090. Questions: Q-005, Q-008.

## Integration.usp_LoadFactDailyInventorySnapshot

ID: sql-wwi-dw:procedure:integration.usp_loadfactdailyinventorysnapshot. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L103](../../exports/discovery/sql-wwi-dw-git.jsonl#L103), [sql-wwi-dw-objects.jsonl#L202](../../exports/discovery/sql-wwi-dw-objects.jsonl#L202), [sql-wwi-dw-objects.csv#L203](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L203).
Resolved: reads → sql-wwi-dw:table:fact.daily%20inventory%20snapshot; reads → sql-wwi-dw:table:fact.movement; reads → sql-wwi-dw:table:fact.stock%20holding; writes → sql-wwi-dw:table:fact.daily%20inventory%20snapshot. Unresolved: 19 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-074. Questions: Q-005, Q-008.

## Integration.usp_LoadFactDailySalesSnapshot

ID: sql-wwi-dw:procedure:integration.usp_loadfactdailysalessnapshot. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L104](../../exports/discovery/sql-wwi-dw-git.jsonl#L104), [sql-wwi-dw-objects.jsonl#L203](../../exports/discovery/sql-wwi-dw-objects.jsonl#L203), [sql-wwi-dw-objects.csv#L204](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L204).
Resolved: reads → sql-wwi-dw:table:dimension.date; reads → sql-wwi-dw:table:fact.credit%20note; reads → sql-wwi-dw:table:fact.return; reads → sql-wwi-dw:table:fact.sale; writes → sql-wwi-dw:table:fact.daily%20sales%20snapshot. Unresolved: 16 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-096. Questions: Q-005, Q-008.

## Integration.usp_LoadFactGlPosting

ID: sql-wwi-dw:procedure:integration.usp_loadfactglposting. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L105](../../exports/discovery/sql-wwi-dw-git.jsonl#L105), [sql-wwi-dw-objects.jsonl#L204](../../exports/discovery/sql-wwi-dw-objects.jsonl#L204), [sql-wwi-dw-objects.csv#L205](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L205).
Resolved: reads → sql-wwi-dw:table:dimension.cost%20center; reads → sql-wwi-dw:table:dimension.currency; reads → sql-wwi-dw:table:dimension.customer; reads → sql-wwi-dw:table:dimension.employee; reads → sql-wwi-dw:table:dimension.gl%20account; reads → sql-wwi-dw:table:dimension.supplier; reads → sql-wwi-dw:table:fact.gl%20posting; writes → sql-wwi-dw:table:fact.gl%20posting. Unresolved: 36 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-073. Questions: Q-005, Q-008.

## Integration.usp_LoadFactLoyaltyPoints

ID: sql-wwi-dw:procedure:integration.usp_loadfactloyaltypoints. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L106](../../exports/discovery/sql-wwi-dw-git.jsonl#L106), [sql-wwi-dw-objects.jsonl#L205](../../exports/discovery/sql-wwi-dw-objects.jsonl#L205), [sql-wwi-dw-objects.csv#L206](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L206).
Resolved: reads → sql-wwi-dw:table:dimension.customer; reads → sql-wwi-dw:table:dimension.loyalty%20tier; reads → sql-wwi-dw:table:dimension.promotion; reads → sql-wwi-dw:table:dimension.sales%20channel; reads → sql-wwi-dw:table:fact.loyalty%20points; writes → sql-wwi-dw:table:fact.loyalty%20points. Unresolved: 27 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-072. Questions: Q-005, Q-008.

## Integration.usp_LoadFactMovement

ID: sql-wwi-dw:procedure:integration.usp_loadfactmovement. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L107](../../exports/discovery/sql-wwi-dw-git.jsonl#L107), [sql-wwi-dw-objects.jsonl#L206](../../exports/discovery/sql-wwi-dw-objects.jsonl#L206), [sql-wwi-dw-objects.csv#L207](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L207).
Resolved: reads → sql-wwi-dw:table:dimension.stock%20item; reads → sql-wwi-dw:table:dimension.transaction%20type; reads → sql-wwi-dw:table:dimension.warehouse%20site; reads → sql-wwi-dw:table:fact.movement; writes → sql-wwi-dw:table:fact.movement. Unresolved: 51 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-053. Questions: Q-005, Q-008.

## Integration.usp_LoadFactOrder

ID: sql-wwi-dw:procedure:integration.usp_loadfactorder. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L108](../../exports/discovery/sql-wwi-dw-git.jsonl#L108), [sql-wwi-dw-objects.jsonl#L207](../../exports/discovery/sql-wwi-dw-objects.jsonl#L207), [sql-wwi-dw-objects.csv#L208](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L208).
Resolved: reads → sql-wwi-dw:table:dimension.customer; reads → sql-wwi-dw:table:dimension.customer%20segment; reads → sql-wwi-dw:table:dimension.promotion; reads → sql-wwi-dw:table:dimension.sales%20channel; reads → sql-wwi-dw:table:dimension.salesperson; reads → sql-wwi-dw:table:dimension.stock%20item; reads → sql-wwi-dw:table:fact.order; writes → sql-wwi-dw:table:fact.order. Unresolved: 30 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-053. Questions: Q-005, Q-008.

## Integration.usp_LoadFactOrderFulfilment

ID: sql-wwi-dw:procedure:integration.usp_loadfactorderfulfilment. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L109](../../exports/discovery/sql-wwi-dw-git.jsonl#L109), [sql-wwi-dw-objects.jsonl#L208](../../exports/discovery/sql-wwi-dw-objects.jsonl#L208), [sql-wwi-dw-objects.csv#L209](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L209).
Resolved: reads → sql-wwi-dw:table:fact.order; reads → sql-wwi-dw:table:fact.order%20fulfilment; reads → sql-wwi-dw:table:fact.payment; reads → sql-wwi-dw:table:fact.sale; reads → sql-wwi-dw:table:fact.shipment; writes → sql-wwi-dw:table:fact.order%20fulfilment. Unresolved: 17 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-089. Questions: Q-005, Q-008.

## Integration.usp_LoadFactPayment

ID: sql-wwi-dw:procedure:integration.usp_loadfactpayment. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L110](../../exports/discovery/sql-wwi-dw-git.jsonl#L110), [sql-wwi-dw-objects.jsonl#L209](../../exports/discovery/sql-wwi-dw-objects.jsonl#L209), [sql-wwi-dw-objects.csv#L210](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L210).
Resolved: reads → sql-wwi-dw:table:dimension.cost%20center; reads → sql-wwi-dw:table:dimension.currency; reads → sql-wwi-dw:table:dimension.customer; reads → sql-wwi-dw:table:dimension.payment%20method; reads → sql-wwi-dw:table:dimension.sales%20territory; reads → sql-wwi-dw:table:fact.payment; writes → sql-wwi-dw:table:fact.payment. Unresolved: 43 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-071. Questions: Q-005, Q-008.

## Integration.usp_LoadFactPurchase

ID: sql-wwi-dw:procedure:integration.usp_loadfactpurchase. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L111](../../exports/discovery/sql-wwi-dw-git.jsonl#L111), [sql-wwi-dw-objects.jsonl#L210](../../exports/discovery/sql-wwi-dw-objects.jsonl#L210), [sql-wwi-dw-objects.csv#L211](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L211).
Resolved: reads → sql-wwi-dw:table:dimension.cost%20center; reads → sql-wwi-dw:table:dimension.employee; reads → sql-wwi-dw:table:dimension.payment%20terms; reads → sql-wwi-dw:table:dimension.stock%20item; reads → sql-wwi-dw:table:dimension.supplier; reads → sql-wwi-dw:table:dimension.vendor%20contract; reads → sql-wwi-dw:table:dimension.warehouse%20site; writes → sql-wwi-dw:table:fact.purchase. Unresolved: 41 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-053. Questions: Q-005, Q-008.

## Integration.usp_LoadFactPurchaseReceipt

ID: sql-wwi-dw:procedure:integration.usp_loadfactpurchasereceipt. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L112](../../exports/discovery/sql-wwi-dw-git.jsonl#L112), [sql-wwi-dw-objects.jsonl#L211](../../exports/discovery/sql-wwi-dw-objects.jsonl#L211), [sql-wwi-dw-objects.csv#L212](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L212).
Resolved: reads → sql-wwi-dw:table:dimension.currency; reads → sql-wwi-dw:table:dimension.employee; reads → sql-wwi-dw:table:dimension.stock%20item; reads → sql-wwi-dw:table:dimension.supplier; reads → sql-wwi-dw:table:dimension.vendor%20contract; reads → sql-wwi-dw:table:dimension.warehouse%20site; reads → sql-wwi-dw:table:fact.purchase%20receipt; writes → sql-wwi-dw:table:fact.purchase%20receipt. Unresolved: 24 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-069. Questions: Q-005, Q-008.

## Integration.usp_LoadFactReturn

ID: sql-wwi-dw:procedure:integration.usp_loadfactreturn. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L113](../../exports/discovery/sql-wwi-dw-git.jsonl#L113), [sql-wwi-dw-objects.jsonl#L212](../../exports/discovery/sql-wwi-dw-objects.jsonl#L212), [sql-wwi-dw-objects.csv#L213](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L213).
Resolved: reads → sql-wwi-dw:table:dimension.currency; reads → sql-wwi-dw:table:dimension.customer; reads → sql-wwi-dw:table:dimension.return%20reason; reads → sql-wwi-dw:table:dimension.sales%20territory; reads → sql-wwi-dw:table:dimension.salesperson; reads → sql-wwi-dw:table:dimension.stock%20item; reads → sql-wwi-dw:table:dimension.warehouse%20site; reads → sql-wwi-dw:table:fact.return; reads → sql-wwi-dw:table:fact.sale; writes → sql-wwi-dw:table:fact.return. Unresolved: 24 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-075. Questions: Q-005, Q-008.

## Integration.usp_LoadFactSale

ID: sql-wwi-dw:procedure:integration.usp_loadfactsale. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L114](../../exports/discovery/sql-wwi-dw-git.jsonl#L114), [sql-wwi-dw-objects.jsonl#L213](../../exports/discovery/sql-wwi-dw-objects.jsonl#L213), [sql-wwi-dw-objects.csv#L214](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L214).
Resolved: none. Unresolved: 8 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-008. Questions: Q-005, Q-008.

## Integration.usp_LoadFactShipment

ID: sql-wwi-dw:procedure:integration.usp_loadfactshipment. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L115](../../exports/discovery/sql-wwi-dw-git.jsonl#L115), [sql-wwi-dw-objects.jsonl#L214](../../exports/discovery/sql-wwi-dw-objects.jsonl#L214), [sql-wwi-dw-objects.csv#L215](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L215).
Resolved: reads → sql-wwi-dw:table:dimension.carrier; reads → sql-wwi-dw:table:dimension.city; reads → sql-wwi-dw:table:dimension.customer; reads → sql-wwi-dw:table:dimension.sales%20territory; reads → sql-wwi-dw:table:dimension.warehouse%20site; reads → sql-wwi-dw:table:fact.shipment; writes → sql-wwi-dw:table:fact.shipment. Unresolved: 25 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-070. Questions: Q-005, Q-008.

## Integration.usp_LoadFactStockHolding

ID: sql-wwi-dw:procedure:integration.usp_loadfactstockholding. Depth: deep. Fixture presence: True; drift: none.
Disposition: Refactor — High risk or temporal row-by-row procedure; set-oriented refactor for owner review. Target: devin_dev.e1_wwi_pass1_s04.stock_holding_fixture.
Evidence: [sql-wwi-dw-git.jsonl#L116](../../exports/discovery/sql-wwi-dw-git.jsonl#L116), [sql-wwi-dw-objects.jsonl#L215](../../exports/discovery/sql-wwi-dw-objects.jsonl#L215), [sql-wwi-dw-objects.csv#L216](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L216), [depth.md#L4](../../evidence/discovery/depth.md#L4).
Resolved: calls → sql-wwi-dw:procedure:etl.usp_logerror; calls → sql-wwi-dw:procedure:etl.usp_logpackageend; calls → sql-wwi-dw:procedure:etl.usp_logpackagestart; calls → sql-wwi-dw:procedure:etl.usp_logrowcount; reads → sql-wwi-dw:table:dimension.stock%20item; reads → sql-wwi-dw:table:dimension.warehouse%20site; reads → sql-wwi-dw:table:fact.stock%20holding; writes → sql-wwi-dw:table:fact.stock%20holding. Unresolved: 31 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-004, WP-053. Questions: Q-002, Q-004, Q-005, Q-006, Q-008. [Verification](../../evidence/samples/results.md#wp-004): not_run.

## Integration.usp_LoadFactSupplierPayment

ID: sql-wwi-dw:procedure:integration.usp_loadfactsupplierpayment. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L117](../../exports/discovery/sql-wwi-dw-git.jsonl#L117), [sql-wwi-dw-objects.jsonl#L216](../../exports/discovery/sql-wwi-dw-objects.jsonl#L216), [sql-wwi-dw-objects.csv#L217](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L217).
Resolved: reads → sql-wwi-dw:table:dimension.cost%20center; reads → sql-wwi-dw:table:dimension.currency; reads → sql-wwi-dw:table:dimension.payment%20method; reads → sql-wwi-dw:table:dimension.payment%20terms; reads → sql-wwi-dw:table:dimension.supplier; reads → sql-wwi-dw:table:dimension.vendor%20contract; reads → sql-wwi-dw:table:fact.supplier%20payment; writes → sql-wwi-dw:table:fact.supplier%20payment. Unresolved: 37 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-068. Questions: Q-005, Q-008.

## Integration.usp_LoadFactWebSession

ID: sql-wwi-dw:procedure:integration.usp_loadfactwebsession. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L118](../../exports/discovery/sql-wwi-dw-git.jsonl#L118), [sql-wwi-dw-objects.jsonl#L217](../../exports/discovery/sql-wwi-dw-objects.jsonl#L217), [sql-wwi-dw-objects.csv#L218](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L218).
Resolved: reads → sql-wwi-dw:table:dimension.customer; reads → sql-wwi-dw:table:dimension.geography; reads → sql-wwi-dw:table:dimension.sales%20channel; reads → sql-wwi-dw:table:fact.web%20session; writes → sql-wwi-dw:table:fact.web%20session. Unresolved: 29 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-067. Questions: Q-005, Q-008.

## Integration.usp_LoadGlAccountHierarchy

ID: sql-wwi-dw:procedure:integration.usp_loadglaccounthierarchy. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L70](../../exports/discovery/sql-wwi-dw-git.jsonl#L70), [sql-wwi-dw-objects.jsonl#L218](../../exports/discovery/sql-wwi-dw-objects.jsonl#L218), [sql-wwi-dw-objects.csv#L219](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L219).
Resolved: reads → sql-wwi-dw:table:dimension.gl%20account; writes → sql-wwi-dw:table:integration.dimensionloadaudit. Unresolved: 64 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-032. Questions: Q-005, Q-008.

## Integration.usp_LoadJunkDimensionOrderStatus

ID: sql-wwi-dw:procedure:integration.usp_loadjunkdimensionorderstatus. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L71](../../exports/discovery/sql-wwi-dw-git.jsonl#L71), [sql-wwi-dw-objects.jsonl#L219](../../exports/discovery/sql-wwi-dw-objects.jsonl#L219), [sql-wwi-dw-objects.csv#L220](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L220).
Resolved: reads → sql-wwi-dw:table:dimension.order%20status%20junk; writes → sql-wwi-dw:table:dimension.order%20status%20junk; writes → sql-wwi-dw:table:integration.dimensionloadaudit. Unresolved: 17 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-012. Questions: Q-005, Q-008.

## Integration.usp_LoadProductHierarchy

ID: sql-wwi-dw:procedure:integration.usp_loadproducthierarchy. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L72](../../exports/discovery/sql-wwi-dw-git.jsonl#L72), [sql-wwi-dw-objects.jsonl#L220](../../exports/discovery/sql-wwi-dw-objects.jsonl#L220), [sql-wwi-dw-objects.csv#L221](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L221).
Resolved: reads → sql-wwi-dw:table:dimension.product%20category; reads → sql-wwi-dw:table:dimension.product%20hierarchy; writes → sql-wwi-dw:table:dimension.product%20hierarchy; writes → sql-wwi-dw:table:etl.rejectedrecord; writes → sql-wwi-dw:table:integration.dimensionloadaudit. Unresolved: 37 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-035. Questions: Q-005, Q-008.

## Integration.usp_LoadSupplierCategoryDimension

ID: sql-wwi-dw:procedure:integration.usp_loadsuppliercategorydimension. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L73](../../exports/discovery/sql-wwi-dw-git.jsonl#L73), [sql-wwi-dw-objects.jsonl#L221](../../exports/discovery/sql-wwi-dw-objects.jsonl#L221), [sql-wwi-dw-objects.csv#L222](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L222).
Resolved: writes → sql-wwi-dw:table:dimension.supplier%20category; writes → sql-wwi-dw:table:etl.rejectedrecord; writes → sql-wwi-dw:table:integration.dimensionloadaudit. Unresolved: 17 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-009. Questions: Q-005, Q-008.

## Integration.usp_MigrateStagedBuyingGroupData

ID: sql-wwi-dw:procedure:integration.usp_migratestagedbuyinggroupdata. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L74](../../exports/discovery/sql-wwi-dw-git.jsonl#L74), [sql-wwi-dw-objects.jsonl#L222](../../exports/discovery/sql-wwi-dw-objects.jsonl#L222), [sql-wwi-dw-objects.csv#L223](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L223).
Resolved: reads → sql-wwi-dw:table:dimension.buying%20group; writes → sql-wwi-dw:table:dimension.buying%20group; writes → sql-wwi-dw:table:etl.rejectedrecord; writes → sql-wwi-dw:table:integration.dimensionloadaudit. Unresolved: 20 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-018. Questions: Q-005, Q-008.

## Integration.usp_MigrateStagedCarrierData

ID: sql-wwi-dw:procedure:integration.usp_migratestagedcarrierdata. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L75](../../exports/discovery/sql-wwi-dw-git.jsonl#L75), [sql-wwi-dw-objects.jsonl#L223](../../exports/discovery/sql-wwi-dw-objects.jsonl#L223), [sql-wwi-dw-objects.csv#L224](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L224).
Resolved: reads → sql-wwi-dw:table:dimension.carrier; writes → sql-wwi-dw:table:dimension.carrier; writes → sql-wwi-dw:table:etl.rejectedrecord; writes → sql-wwi-dw:table:integration.dimensionloadaudit. Unresolved: 24 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-017. Questions: Q-005, Q-008.

## Integration.usp_MigrateStagedCityData

ID: sql-wwi-dw:procedure:integration.usp_migratestagedcitydata. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L76](../../exports/discovery/sql-wwi-dw-git.jsonl#L76), [sql-wwi-dw-objects.jsonl#L224](../../exports/discovery/sql-wwi-dw-objects.jsonl#L224), [sql-wwi-dw-objects.csv#L225](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L225).
Resolved: reads → sql-wwi-dw:table:dimension.city; reads → sql-wwi-dw:table:dimension.country; reads → sql-wwi-dw:table:dimension.geography; reads → sql-wwi-dw:table:dimension.region; reads → sql-wwi-dw:table:dimension.sales%20territory; reads → sql-wwi-dw:table:dimension.tax%20jurisdiction; writes → sql-wwi-dw:table:dimension.city; writes → sql-wwi-dw:table:etl.rejectedrecord; writes → sql-wwi-dw:table:integration.dimensionloadaudit. Unresolved: 36 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-053. Questions: Q-005, Q-008.

## Integration.usp_MigrateStagedCostCenterData

ID: sql-wwi-dw:procedure:integration.usp_migratestagedcostcenterdata. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L77](../../exports/discovery/sql-wwi-dw-git.jsonl#L77), [sql-wwi-dw-objects.jsonl#L225](../../exports/discovery/sql-wwi-dw-objects.jsonl#L225), [sql-wwi-dw-objects.csv#L226](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L226).
Resolved: writes → sql-wwi-dw:table:etl.rejectedrecord. Unresolved: 9 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-009. Questions: Q-005, Q-008.

## Integration.usp_MigrateStagedCurrencyData

ID: sql-wwi-dw:procedure:integration.usp_migratestagedcurrencydata. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L78](../../exports/discovery/sql-wwi-dw-git.jsonl#L78), [sql-wwi-dw-objects.jsonl#L226](../../exports/discovery/sql-wwi-dw-objects.jsonl#L226), [sql-wwi-dw-objects.csv#L227](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L227).
Resolved: reads → sql-wwi-dw:table:dimension.currency; writes → sql-wwi-dw:table:dimension.currency; writes → sql-wwi-dw:table:etl.rejectedrecord; writes → sql-wwi-dw:table:integration.dimensionloadaudit. Unresolved: 18 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-016. Questions: Q-005, Q-008.

## Integration.usp_MigrateStagedCustomerCategoryData

ID: sql-wwi-dw:procedure:integration.usp_migratestagedcustomercategorydata. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L79](../../exports/discovery/sql-wwi-dw-git.jsonl#L79), [sql-wwi-dw-objects.jsonl#L227](../../exports/discovery/sql-wwi-dw-objects.jsonl#L227), [sql-wwi-dw-objects.csv#L228](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L228).
Resolved: writes → sql-wwi-dw:table:etl.rejectedrecord; writes → sql-wwi-dw:table:integration.dimensionloadaudit. Unresolved: 14 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-009. Questions: Q-005, Q-008.

## Integration.usp_MigrateStagedCustomerDataV2

ID: sql-wwi-dw:procedure:integration.usp_migratestagedcustomerdatav2. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L80](../../exports/discovery/sql-wwi-dw-git.jsonl#L80), [sql-wwi-dw-objects.jsonl#L228](../../exports/discovery/sql-wwi-dw-objects.jsonl#L228), [sql-wwi-dw-objects.csv#L229](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L229).
Resolved: none. Unresolved: 8 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-008. Questions: Q-005, Q-008.

## Integration.usp_MigrateStagedCustomerSegmentData

ID: sql-wwi-dw:procedure:integration.usp_migratestagedcustomersegmentdata. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L81](../../exports/discovery/sql-wwi-dw-git.jsonl#L81), [sql-wwi-dw-objects.jsonl#L229](../../exports/discovery/sql-wwi-dw-objects.jsonl#L229), [sql-wwi-dw-objects.csv#L230](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L230).
Resolved: reads → sql-wwi-dw:table:dimension.customer; reads → sql-wwi-dw:table:dimension.customer%20segment; writes → sql-wwi-dw:table:dimension.customer%20segment; writes → sql-wwi-dw:table:etl.rejectedrecord; writes → sql-wwi-dw:table:integration.dimensionloadaudit. Unresolved: 26 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-053. Questions: Q-005, Q-008.

## Integration.usp_MigrateStagedEmployeeData

ID: sql-wwi-dw:procedure:integration.usp_migratestagedemployeedata. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L82](../../exports/discovery/sql-wwi-dw-git.jsonl#L82), [sql-wwi-dw-objects.jsonl#L230](../../exports/discovery/sql-wwi-dw-objects.jsonl#L230), [sql-wwi-dw-objects.csv#L231](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L231).
Resolved: reads → sql-wwi-dw:table:dimension.cost%20center; reads → sql-wwi-dw:table:dimension.employee; reads → sql-wwi-dw:table:dimension.sales%20territory; writes → sql-wwi-dw:table:dimension.employee; writes → sql-wwi-dw:table:etl.rejectedrecord; writes → sql-wwi-dw:table:integration.dimensionloadaudit. Unresolved: 30 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-053. Questions: Q-005, Q-008.

## Integration.usp_MigrateStagedGeographyData

ID: sql-wwi-dw:procedure:integration.usp_migratestagedgeographydata. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L83](../../exports/discovery/sql-wwi-dw-git.jsonl#L83), [sql-wwi-dw-objects.jsonl#L231](../../exports/discovery/sql-wwi-dw-objects.jsonl#L231), [sql-wwi-dw-objects.csv#L232](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L232).
Resolved: none. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-008. Questions: Q-005, Q-008.

## Integration.usp_MigrateStagedLoyaltyTierData

ID: sql-wwi-dw:procedure:integration.usp_migratestagedloyaltytierdata. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L84](../../exports/discovery/sql-wwi-dw-git.jsonl#L84), [sql-wwi-dw-objects.jsonl#L232](../../exports/discovery/sql-wwi-dw-objects.jsonl#L232), [sql-wwi-dw-objects.csv#L233](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L233).
Resolved: reads → sql-wwi-dw:table:dimension.loyalty%20tier; writes → sql-wwi-dw:table:dimension.loyalty%20tier; writes → sql-wwi-dw:table:etl.rejectedrecord; writes → sql-wwi-dw:table:integration.dimensionloadaudit. Unresolved: 22 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-015. Questions: Q-005, Q-008.

## Integration.usp_MigrateStagedPaymentMethodData

ID: sql-wwi-dw:procedure:integration.usp_migratestagedpaymentmethoddata. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L85](../../exports/discovery/sql-wwi-dw-git.jsonl#L85), [sql-wwi-dw-objects.jsonl#L233](../../exports/discovery/sql-wwi-dw-objects.jsonl#L233), [sql-wwi-dw-objects.csv#L234](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L234).
Resolved: writes → sql-wwi-dw:table:dimension.payment%20method; writes → sql-wwi-dw:table:etl.rejectedrecord; writes → sql-wwi-dw:table:integration.dimensionloadaudit. Unresolved: 35 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-009. Questions: Q-005, Q-008.

## Integration.usp_MigrateStagedPaymentTermsData

ID: sql-wwi-dw:procedure:integration.usp_migratestagedpaymenttermsdata. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L86](../../exports/discovery/sql-wwi-dw-git.jsonl#L86), [sql-wwi-dw-objects.jsonl#L234](../../exports/discovery/sql-wwi-dw-objects.jsonl#L234), [sql-wwi-dw-objects.csv#L235](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L235).
Resolved: none. Unresolved: 5 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-008. Questions: Q-005, Q-008.

## Integration.usp_MigrateStagedProductData

ID: sql-wwi-dw:procedure:integration.usp_migratestagedproductdata. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L87](../../exports/discovery/sql-wwi-dw-git.jsonl#L87), [sql-wwi-dw-objects.jsonl#L235](../../exports/discovery/sql-wwi-dw-objects.jsonl#L235), [sql-wwi-dw-objects.csv#L236](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L236).
Resolved: reads → sql-wwi-dw:table:dimension.product%20category; writes → sql-wwi-dw:table:dimension.product%20category; writes → sql-wwi-dw:table:etl.rejectedrecord; writes → sql-wwi-dw:table:integration.dimensionloadaudit. Unresolved: 21 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-019. Questions: Q-005, Q-008.

## Integration.usp_MigrateStagedPromotionData

ID: sql-wwi-dw:procedure:integration.usp_migratestagedpromotiondata. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L88](../../exports/discovery/sql-wwi-dw-git.jsonl#L88), [sql-wwi-dw-objects.jsonl#L236](../../exports/discovery/sql-wwi-dw-objects.jsonl#L236), [sql-wwi-dw-objects.csv#L237](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L237).
Resolved: reads → sql-wwi-dw:table:dimension.product%20category; reads → sql-wwi-dw:table:dimension.sales%20channel; writes → sql-wwi-dw:table:etl.rejectedrecord. Unresolved: 18 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-032. Questions: Q-005, Q-008.

## Integration.usp_MigrateStagedReturnReasonData

ID: sql-wwi-dw:procedure:integration.usp_migratestagedreturnreasondata. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L89](../../exports/discovery/sql-wwi-dw-git.jsonl#L89), [sql-wwi-dw-objects.jsonl#L237](../../exports/discovery/sql-wwi-dw-objects.jsonl#L237), [sql-wwi-dw-objects.csv#L238](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L238).
Resolved: reads → sql-wwi-dw:table:dimension.return%20reason; writes → sql-wwi-dw:table:dimension.return%20reason; writes → sql-wwi-dw:table:etl.rejectedrecord; writes → sql-wwi-dw:table:integration.dimensionloadaudit. Unresolved: 36 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-013. Questions: Q-005, Q-008.

## Integration.usp_MigrateStagedSalesChannelData

ID: sql-wwi-dw:procedure:integration.usp_migratestagedsaleschanneldata. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L90](../../exports/discovery/sql-wwi-dw-git.jsonl#L90), [sql-wwi-dw-objects.jsonl#L238](../../exports/discovery/sql-wwi-dw-objects.jsonl#L238), [sql-wwi-dw-objects.csv#L239](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L239).
Resolved: reads → sql-wwi-dw:table:dimension.sales%20channel; writes → sql-wwi-dw:table:dimension.sales%20channel; writes → sql-wwi-dw:table:etl.rejectedrecord; writes → sql-wwi-dw:table:integration.dimensionloadaudit. Unresolved: 21 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-014. Questions: Q-005, Q-008.

## Integration.usp_MigrateStagedSalespersonData

ID: sql-wwi-dw:procedure:integration.usp_migratestagedsalespersondata. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L92](../../exports/discovery/sql-wwi-dw-git.jsonl#L92), [sql-wwi-dw-objects.jsonl#L239](../../exports/discovery/sql-wwi-dw-objects.jsonl#L239), [sql-wwi-dw-objects.csv#L240](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L240).
Resolved: reads → sql-wwi-dw:table:dimension.employee; reads → sql-wwi-dw:table:dimension.sales%20territory; reads → sql-wwi-dw:table:dimension.salesperson; writes → sql-wwi-dw:table:dimension.salesperson; writes → sql-wwi-dw:table:etl.rejectedrecord; writes → sql-wwi-dw:table:integration.dimensionloadaudit. Unresolved: 26 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-053. Questions: Q-005, Q-008.

## Integration.usp_MigrateStagedSalesTerritoryData

ID: sql-wwi-dw:procedure:integration.usp_migratestagedsalesterritorydata. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L91](../../exports/discovery/sql-wwi-dw-git.jsonl#L91), [sql-wwi-dw-objects.jsonl#L240](../../exports/discovery/sql-wwi-dw-objects.jsonl#L240), [sql-wwi-dw-objects.csv#L241](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L241).
Resolved: reads → sql-wwi-dw:table:dimension.employee%20territory%20bridge; reads → sql-wwi-dw:table:dimension.region; reads → sql-wwi-dw:table:dimension.sales%20territory; writes → sql-wwi-dw:table:dimension.sales%20territory; writes → sql-wwi-dw:table:etl.rejectedrecord; writes → sql-wwi-dw:table:integration.dimensionloadaudit. Unresolved: 23 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-036. Questions: Q-005, Q-008.

## Integration.usp_MigrateStagedStockItemData

ID: sql-wwi-dw:procedure:integration.usp_migratestagedstockitemdata. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L93](../../exports/discovery/sql-wwi-dw-git.jsonl#L93), [sql-wwi-dw-objects.jsonl#L241](../../exports/discovery/sql-wwi-dw-objects.jsonl#L241), [sql-wwi-dw-objects.csv#L242](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L242).
Resolved: reads → sql-wwi-dw:table:dimension.product%20category; reads → sql-wwi-dw:table:dimension.product%20hierarchy; reads → sql-wwi-dw:table:dimension.stock%20item; reads → sql-wwi-dw:table:dimension.supplier; writes → sql-wwi-dw:table:dimension.stock%20item; writes → sql-wwi-dw:table:etl.rejectedrecord; writes → sql-wwi-dw:table:integration.dimensionloadaudit. Unresolved: 33 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-053. Questions: Q-005, Q-008.

## Integration.usp_MigrateStagedSupplierDataV2

ID: sql-wwi-dw:procedure:integration.usp_migratestagedsupplierdatav2. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L94](../../exports/discovery/sql-wwi-dw-git.jsonl#L94), [sql-wwi-dw-objects.jsonl#L242](../../exports/discovery/sql-wwi-dw-objects.jsonl#L242), [sql-wwi-dw-objects.csv#L243](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L243).
Resolved: reads → sql-wwi-dw:table:dimension.supplier; reads → sql-wwi-dw:table:dimension.supplier%20category; writes → sql-wwi-dw:table:dimension.supplier; writes → sql-wwi-dw:table:etl.rejectedrecord; writes → sql-wwi-dw:table:integration.dimensionloadaudit. Unresolved: 25 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-053. Questions: Q-005, Q-008.

## Integration.usp_MigrateStagedTransactionTypeData

ID: sql-wwi-dw:procedure:integration.usp_migratestagedtransactiontypedata. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Refactor — High risk or temporal row-by-row procedure; set-oriented refactor for owner review. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L95](../../exports/discovery/sql-wwi-dw-git.jsonl#L95), [sql-wwi-dw-objects.jsonl#L243](../../exports/discovery/sql-wwi-dw-objects.jsonl#L243), [sql-wwi-dw-objects.csv#L244](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L244).
Resolved: reads → sql-wwi-dw:table:dimension.transaction%20type; writes → sql-wwi-dw:table:dimension.transaction%20type; writes → sql-wwi-dw:table:etl.rejectedrecord; writes → sql-wwi-dw:table:integration.dimensionloadaudit. Unresolved: 30 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-053. Questions: Q-005, Q-008.

## Integration.usp_MigrateStagedVendorContractData

ID: sql-wwi-dw:procedure:integration.usp_migratestagedvendorcontractdata. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L96](../../exports/discovery/sql-wwi-dw-git.jsonl#L96), [sql-wwi-dw-objects.jsonl#L244](../../exports/discovery/sql-wwi-dw-objects.jsonl#L244), [sql-wwi-dw-objects.csv#L245](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L245).
Resolved: reads → sql-wwi-dw:table:dimension.supplier; reads → sql-wwi-dw:table:dimension.vendor%20contract; writes → sql-wwi-dw:table:dimension.vendor%20contract; writes → sql-wwi-dw:table:etl.rejectedrecord; writes → sql-wwi-dw:table:integration.dimensionloadaudit. Unresolved: 35 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-053. Questions: Q-005, Q-008.

## Integration.usp_MigrateStagedWarehouseSiteData

ID: sql-wwi-dw:procedure:integration.usp_migratestagedwarehousesitedata. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L97](../../exports/discovery/sql-wwi-dw-git.jsonl#L97), [sql-wwi-dw-objects.jsonl#L245](../../exports/discovery/sql-wwi-dw-objects.jsonl#L245), [sql-wwi-dw-objects.csv#L246](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L246).
Resolved: reads → sql-wwi-dw:table:dimension.city; reads → sql-wwi-dw:table:dimension.cost%20center; reads → sql-wwi-dw:table:dimension.geography; reads → sql-wwi-dw:table:dimension.warehouse%20site; writes → sql-wwi-dw:table:dimension.warehouse%20site; writes → sql-wwi-dw:table:etl.rejectedrecord; writes → sql-wwi-dw:table:integration.dimensionloadaudit. Unresolved: 19 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-054. Questions: Q-005, Q-008.

## Integration.usp_PopulateDateDimension

ID: sql-wwi-dw:procedure:integration.usp_populatedatedimension. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L98](../../exports/discovery/sql-wwi-dw-git.jsonl#L98), [sql-wwi-dw-objects.jsonl#L246](../../exports/discovery/sql-wwi-dw-objects.jsonl#L246), [sql-wwi-dw-objects.csv#L247](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L247).
Resolved: writes → sql-wwi-dw:table:dimension.date. Unresolved: 8 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-008. Questions: Q-005, Q-008.

## Integration.usp_PopulateDateDimensionRange

ID: sql-wwi-dw:procedure:integration.usp_populatedatedimensionrange. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L119](../../exports/discovery/sql-wwi-dw-git.jsonl#L119), [sql-wwi-dw-objects.jsonl#L247](../../exports/discovery/sql-wwi-dw-objects.jsonl#L247), [sql-wwi-dw-objects.csv#L248](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L248).
Resolved: reads → sql-wwi-dw:table:dimension.date; writes → sql-wwi-dw:table:dimension.date. Unresolved: 21 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-033. Questions: Q-005, Q-008.

## Integration.usp_PopulateTimeDimension

ID: sql-wwi-dw:procedure:integration.usp_populatetimedimension. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L99](../../exports/discovery/sql-wwi-dw-git.jsonl#L99), [sql-wwi-dw-objects.jsonl#L248](../../exports/discovery/sql-wwi-dw-objects.jsonl#L248), [sql-wwi-dw-objects.csv#L249](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L249).
Resolved: reads → sql-wwi-dw:table:dimension.time; writes → sql-wwi-dw:table:dimension.time; writes → sql-wwi-dw:table:integration.dimensionloadaudit. Unresolved: 13 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-011. Questions: Q-005, Q-008.

## Integration.usp_PublishReportingLayer

ID: sql-wwi-dw:procedure:integration.usp_publishreportinglayer. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Refactor — High risk or temporal row-by-row procedure; set-oriented refactor for owner review. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L120](../../exports/discovery/sql-wwi-dw-git.jsonl#L120), [sql-wwi-dw-objects.jsonl#L249](../../exports/discovery/sql-wwi-dw-objects.jsonl#L249), [sql-wwi-dw-objects.csv#L250](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L250).
Resolved: none. Unresolved: 39 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-008. Questions: Q-005, Q-008.

## Integration.usp_RebuildColumnstoreIndexes

ID: sql-wwi-dw:procedure:integration.usp_rebuildcolumnstoreindexes. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Refactor — High risk or temporal row-by-row procedure; set-oriented refactor for owner review. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L121](../../exports/discovery/sql-wwi-dw-git.jsonl#L121), [sql-wwi-dw-objects.jsonl#L250](../../exports/discovery/sql-wwi-dw-objects.jsonl#L250), [sql-wwi-dw-objects.csv#L251](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L251).
Resolved: none. Unresolved: 38 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-008. Questions: Q-005, Q-008.

## Integration.usp_RefreshAggregateCustomer360

ID: sql-wwi-dw:procedure:integration.usp_refreshaggregatecustomer360. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L122](../../exports/discovery/sql-wwi-dw-git.jsonl#L122), [sql-wwi-dw-objects.jsonl#L251](../../exports/discovery/sql-wwi-dw-objects.jsonl#L251), [sql-wwi-dw-objects.csv#L252](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L252).
Resolved: reads → sql-wwi-dw:table:aggregate.customer%20rolling%2012%20month; reads → sql-wwi-dw:table:dimension.customer; reads → sql-wwi-dw:table:fact.loyalty%20points; reads → sql-wwi-dw:table:fact.monthly%20customer%20balance; reads → sql-wwi-dw:table:fact.payment; reads → sql-wwi-dw:table:fact.return; reads → sql-wwi-dw:table:fact.sale; reads → sql-wwi-dw:table:fact.web%20session; writes → sql-wwi-dw:table:aggregate.customer%20360; writes → sql-wwi-dw:table:aggregate.customer%20rolling%2012%20month. Unresolved: 19 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-088. Questions: Q-005, Q-008.

## Integration.usp_RefreshAggregateDailySales

ID: sql-wwi-dw:procedure:integration.usp_refreshaggregatedailysales. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L123](../../exports/discovery/sql-wwi-dw-git.jsonl#L123), [sql-wwi-dw-objects.jsonl#L252](../../exports/discovery/sql-wwi-dw-objects.jsonl#L252), [sql-wwi-dw-objects.csv#L253](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L253).
Resolved: reads → sql-wwi-dw:table:aggregate.daily%20sales%20summary; reads → sql-wwi-dw:table:dimension.date; reads → sql-wwi-dw:table:dimension.stock%20item; reads → sql-wwi-dw:table:fact.return; reads → sql-wwi-dw:table:fact.sale; writes → sql-wwi-dw:table:aggregate.daily%20sales%20summary. Unresolved: 17 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-087. Questions: Q-005, Q-008.

## Integration.usp_RefreshAggregateDeliveryPerformance

ID: sql-wwi-dw:procedure:integration.usp_refreshaggregatedeliveryperformance. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L124](../../exports/discovery/sql-wwi-dw-git.jsonl#L124), [sql-wwi-dw-objects.jsonl#L253](../../exports/discovery/sql-wwi-dw-objects.jsonl#L253), [sql-wwi-dw-objects.csv#L254](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L254).
Resolved: reads → sql-wwi-dw:table:fact.shipment; writes → sql-wwi-dw:table:aggregate.delivery%20performance%20summary. Unresolved: 16 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-082. Questions: Q-005, Q-008.

## Integration.usp_RefreshAggregateFinanceClose

ID: sql-wwi-dw:procedure:integration.usp_refreshaggregatefinanceclose. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L125](../../exports/discovery/sql-wwi-dw-git.jsonl#L125), [sql-wwi-dw-objects.jsonl#L254](../../exports/discovery/sql-wwi-dw-objects.jsonl#L254), [sql-wwi-dw-objects.csv#L255](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L255).
Resolved: reads → sql-wwi-dw:table:aggregate.finance%20close%20summary; reads → sql-wwi-dw:table:dimension.gl%20account; reads → sql-wwi-dw:table:fact.gl%20posting; reads → sql-wwi-dw:table:fact.monthly%20ap%20aging; reads → sql-wwi-dw:table:fact.monthly%20ar%20aging; writes → sql-wwi-dw:table:aggregate.finance%20close%20summary. Unresolved: 18 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-086. Questions: Q-005, Q-008.

## Integration.usp_RefreshAggregateInventoryHealth

ID: sql-wwi-dw:procedure:integration.usp_refreshaggregateinventoryhealth. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L126](../../exports/discovery/sql-wwi-dw-git.jsonl#L126), [sql-wwi-dw-objects.jsonl#L255](../../exports/discovery/sql-wwi-dw-objects.jsonl#L255), [sql-wwi-dw-objects.csv#L256](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L256).
Resolved: reads → sql-wwi-dw:table:dimension.stock%20item; reads → sql-wwi-dw:table:fact.daily%20inventory%20snapshot; reads → sql-wwi-dw:table:fact.movement; writes → sql-wwi-dw:table:aggregate.daily%20inventory%20health. Unresolved: 16 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-082. Questions: Q-005, Q-008.

## Integration.usp_RefreshAggregateMarginAnalysis

ID: sql-wwi-dw:procedure:integration.usp_refreshaggregatemarginanalysis. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L127](../../exports/discovery/sql-wwi-dw-git.jsonl#L127), [sql-wwi-dw-objects.jsonl#L256](../../exports/discovery/sql-wwi-dw-objects.jsonl#L256), [sql-wwi-dw-objects.csv#L257](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L257).
Resolved: reads → sql-wwi-dw:table:aggregate.monthly%20margin%20analysis; reads → sql-wwi-dw:table:dimension.date; reads → sql-wwi-dw:table:fact.sales%20margin; writes → sql-wwi-dw:table:aggregate.monthly%20margin%20analysis. Unresolved: 18 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-085. Questions: Q-005, Q-008.

## Integration.usp_RefreshAggregateMonthlySales

ID: sql-wwi-dw:procedure:integration.usp_refreshaggregatemonthlysales. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L128](../../exports/discovery/sql-wwi-dw-git.jsonl#L128), [sql-wwi-dw-objects.jsonl#L257](../../exports/discovery/sql-wwi-dw-objects.jsonl#L257), [sql-wwi-dw-objects.csv#L258](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L258).
Resolved: reads → sql-wwi-dw:table:aggregate.monthly%20sales%20summary; reads → sql-wwi-dw:table:dimension.date; reads → sql-wwi-dw:table:fact.credit%20note; reads → sql-wwi-dw:table:fact.return; reads → sql-wwi-dw:table:fact.sale; writes → sql-wwi-dw:table:aggregate.monthly%20sales%20summary. Unresolved: 17 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-097. Questions: Q-005, Q-008.

## Integration.usp_RefreshAggregateProductPerformance

ID: sql-wwi-dw:procedure:integration.usp_refreshaggregateproductperformance. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L129](../../exports/discovery/sql-wwi-dw-git.jsonl#L129), [sql-wwi-dw-objects.jsonl#L258](../../exports/discovery/sql-wwi-dw-objects.jsonl#L258), [sql-wwi-dw-objects.csv#L259](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L259).
Resolved: reads → sql-wwi-dw:table:aggregate.product%20performance; reads → sql-wwi-dw:table:dimension.stock%20item; reads → sql-wwi-dw:table:fact.daily%20inventory%20snapshot; reads → sql-wwi-dw:table:fact.return; reads → sql-wwi-dw:table:fact.sale; writes → sql-wwi-dw:table:aggregate.product%20performance. Unresolved: 20 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-084. Questions: Q-005, Q-008.

## Integration.usp_RefreshAggregatePromotionEffectiveness

ID: sql-wwi-dw:procedure:integration.usp_refreshaggregatepromotioneffectiveness. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L130](../../exports/discovery/sql-wwi-dw-git.jsonl#L130), [sql-wwi-dw-objects.jsonl#L259](../../exports/discovery/sql-wwi-dw-objects.jsonl#L259), [sql-wwi-dw-objects.csv#L260](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L260).
Resolved: reads → sql-wwi-dw:table:dimension.promotion; reads → sql-wwi-dw:table:dimension.stock%20item; reads → sql-wwi-dw:table:fact.loyalty%20points; reads → sql-wwi-dw:table:fact.promotion%20eligibility; reads → sql-wwi-dw:table:fact.sale; writes → sql-wwi-dw:table:aggregate.promotion%20effectiveness. Unresolved: 19 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-082. Questions: Q-005, Q-008.

## Integration.usp_RefreshAggregateRegionalSales

ID: sql-wwi-dw:procedure:integration.usp_refreshaggregateregionalsales. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L131](../../exports/discovery/sql-wwi-dw-git.jsonl#L131), [sql-wwi-dw-objects.jsonl#L260](../../exports/discovery/sql-wwi-dw-objects.jsonl#L260), [sql-wwi-dw-objects.csv#L261](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L261).
Resolved: writes → sql-wwi-dw:table:aggregate.regional%20sales%20performance. Unresolved: 5 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-008. Questions: Q-005, Q-008.

## Integration.usp_RefreshAggregateSupplierPerformance

ID: sql-wwi-dw:procedure:integration.usp_refreshaggregatesupplierperformance. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L132](../../exports/discovery/sql-wwi-dw-git.jsonl#L132), [sql-wwi-dw-objects.jsonl#L261](../../exports/discovery/sql-wwi-dw-objects.jsonl#L261), [sql-wwi-dw-objects.csv#L262](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L262).
Resolved: reads → sql-wwi-dw:table:aggregate.supplier%20performance; reads → sql-wwi-dw:table:dimension.stock%20item; reads → sql-wwi-dw:table:fact.purchase; reads → sql-wwi-dw:table:fact.purchase%20receipt; reads → sql-wwi-dw:table:fact.supplier%20payment; writes → sql-wwi-dw:table:aggregate.supplier%20performance. Unresolved: 19 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-083. Questions: Q-005, Q-008.

## Integration.usp_RekeyLateArrivingDimensions

ID: sql-wwi-dw:procedure:integration.usp_rekeylatearrivingdimensions. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Refactor — High risk or temporal row-by-row procedure; set-oriented refactor for owner review. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L133](../../exports/discovery/sql-wwi-dw-git.jsonl#L133), [sql-wwi-dw-objects.jsonl#L262](../../exports/discovery/sql-wwi-dw-objects.jsonl#L262), [sql-wwi-dw-objects.csv#L263](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L263).
Resolved: none. Unresolved: 5 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-008. Questions: Q-005, Q-008.

## Sequences.ReseedAllSequences

ID: sql-wwi-dw:procedure:sequences.reseedallsequences. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L306](../../exports/discovery/sql-wwi-dw-git.jsonl#L306), [sql-wwi-dw-objects.jsonl#L301](../../exports/discovery/sql-wwi-dw-objects.jsonl#L301), [sql-wwi-dw-objects.csv#L302](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L302).
Resolved: none. Unresolved: 9 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-008. Questions: Q-005, Q-008.

## Sequences.ReseedSequenceBeyondTableValues

ID: sql-wwi-dw:procedure:sequences.reseedsequencebeyondtablevalues. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-dw-git.jsonl#L307](../../exports/discovery/sql-wwi-dw-git.jsonl#L307), [sql-wwi-dw-objects.jsonl#L302](../../exports/discovery/sql-wwi-dw-objects.jsonl#L302), [sql-wwi-dw-objects.csv#L303](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L303).
Resolved: none. Unresolved: 9 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-008. Questions: Q-005, Q-008.

## public

ID: sql-wwi-dw:role:public. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-dw-role_grants.jsonl#L1](../../exports/discovery/sql-wwi-dw-role_grants.jsonl#L1).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_FinanceReader

ID: sql-wwi-dw:role:wwi_financereader. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-dw-git.jsonl#L136](../../exports/discovery/sql-wwi-dw-git.jsonl#L136).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_RegionalReader_APAC

ID: sql-wwi-dw:role:wwi_regionalreader_apac. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-dw-git.jsonl#L139](../../exports/discovery/sql-wwi-dw-git.jsonl#L139).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_RegionalReader_EU

ID: sql-wwi-dw:role:wwi_regionalreader_eu. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-dw-git.jsonl#L137](../../exports/discovery/sql-wwi-dw-git.jsonl#L137).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_RegionalReader_NA

ID: sql-wwi-dw:role:wwi_regionalreader_na. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-dw-git.jsonl#L138](../../exports/discovery/sql-wwi-dw-git.jsonl#L138).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_WarehouseLoader

ID: sql-wwi-dw:role:wwi_warehouseloader. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-dw-git.jsonl#L134](../../exports/discovery/sql-wwi-dw-git.jsonl#L134).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_WarehouseReader

ID: sql-wwi-dw:role:wwi_warehousereader. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-dw-git.jsonl#L135](../../exports/discovery/sql-wwi-dw-git.jsonl#L135).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Application

ID: sql-wwi-dw:schema:application. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-dw-git.jsonl#L290](../../exports/discovery/sql-wwi-dw-git.jsonl#L290).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Dimension

ID: sql-wwi-dw:schema:dimension. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-dw-git.jsonl#L291](../../exports/discovery/sql-wwi-dw-git.jsonl#L291).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Fact

ID: sql-wwi-dw:schema:fact. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-dw-git.jsonl#L292](../../exports/discovery/sql-wwi-dw-git.jsonl#L292).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Integration

ID: sql-wwi-dw:schema:integration. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-dw-git.jsonl#L293](../../exports/discovery/sql-wwi-dw-git.jsonl#L293).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## PowerBI

ID: sql-wwi-dw:schema:powerbi. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-dw-git.jsonl#L294](../../exports/discovery/sql-wwi-dw-git.jsonl#L294).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Reports

ID: sql-wwi-dw:schema:reports. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-dw-git.jsonl#L295](../../exports/discovery/sql-wwi-dw-git.jsonl#L295).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Sequences

ID: sql-wwi-dw:schema:sequences. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-dw-git.jsonl#L296](../../exports/discovery/sql-wwi-dw-git.jsonl#L296).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Website

ID: sql-wwi-dw:schema:website. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-dw-git.jsonl#L297](../../exports/discovery/sql-wwi-dw-git.jsonl#L297).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Sequences.BuyingGroupKey

ID: sql-wwi-dw:sequence:sequences.buyinggroupkey. Depth: inventory. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-dw-objects.jsonl#L279](../../exports/discovery/sql-wwi-dw-objects.jsonl#L279), [sql-wwi-dw-objects.csv#L280](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L280).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-007. Questions: Q-005, Q-008.

## Sequences.CarrierKey

ID: sql-wwi-dw:sequence:sequences.carrierkey. Depth: inventory. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-dw-objects.jsonl#L280](../../exports/discovery/sql-wwi-dw-objects.jsonl#L280), [sql-wwi-dw-objects.csv#L281](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L281).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-007. Questions: Q-005, Q-008.

## Sequences.CityKey

ID: sql-wwi-dw:sequence:sequences.citykey. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-dw-git.jsonl#L298](../../exports/discovery/sql-wwi-dw-git.jsonl#L298), [sql-wwi-dw-objects.jsonl#L281](../../exports/discovery/sql-wwi-dw-objects.jsonl#L281), [sql-wwi-dw-objects.csv#L282](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L282).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-007. Questions: Q-005, Q-008.

## Sequences.CostCenterKey

ID: sql-wwi-dw:sequence:sequences.costcenterkey. Depth: inventory. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-dw-objects.jsonl#L282](../../exports/discovery/sql-wwi-dw-objects.jsonl#L282), [sql-wwi-dw-objects.csv#L283](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L283).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-007. Questions: Q-005, Q-008.

## Sequences.CountryKey

ID: sql-wwi-dw:sequence:sequences.countrykey. Depth: inventory. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-dw-objects.jsonl#L283](../../exports/discovery/sql-wwi-dw-objects.jsonl#L283), [sql-wwi-dw-objects.csv#L284](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L284).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-007. Questions: Q-005, Q-008.

## Sequences.CurrencyKey

ID: sql-wwi-dw:sequence:sequences.currencykey. Depth: inventory. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-dw-objects.jsonl#L284](../../exports/discovery/sql-wwi-dw-objects.jsonl#L284), [sql-wwi-dw-objects.csv#L285](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L285).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-007. Questions: Q-005, Q-008.

## Sequences.CustomerCategoryKey

ID: sql-wwi-dw:sequence:sequences.customercategorykey. Depth: inventory. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-dw-objects.jsonl#L285](../../exports/discovery/sql-wwi-dw-objects.jsonl#L285), [sql-wwi-dw-objects.csv#L286](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L286).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-007. Questions: Q-005, Q-008.

## Sequences.CustomerDemographicKey

ID: sql-wwi-dw:sequence:sequences.customerdemographickey. Depth: inventory. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-dw-objects.jsonl#L286](../../exports/discovery/sql-wwi-dw-objects.jsonl#L286), [sql-wwi-dw-objects.csv#L287](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L287).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-007. Questions: Q-005, Q-008.

## Sequences.CustomerKey

ID: sql-wwi-dw:sequence:sequences.customerkey. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-dw-git.jsonl#L299](../../exports/discovery/sql-wwi-dw-git.jsonl#L299), [sql-wwi-dw-objects.jsonl#L287](../../exports/discovery/sql-wwi-dw-objects.jsonl#L287), [sql-wwi-dw-objects.csv#L288](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L288).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-007. Questions: Q-005, Q-008.

## Sequences.CustomerSegmentKey

ID: sql-wwi-dw:sequence:sequences.customersegmentkey. Depth: inventory. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-dw-objects.jsonl#L288](../../exports/discovery/sql-wwi-dw-objects.jsonl#L288), [sql-wwi-dw-objects.csv#L289](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L289).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-007. Questions: Q-005, Q-008.

## Sequences.EmployeeKey

ID: sql-wwi-dw:sequence:sequences.employeekey. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-dw-git.jsonl#L300](../../exports/discovery/sql-wwi-dw-git.jsonl#L300), [sql-wwi-dw-objects.jsonl#L289](../../exports/discovery/sql-wwi-dw-objects.jsonl#L289), [sql-wwi-dw-objects.csv#L290](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L290).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-007. Questions: Q-005, Q-008.

## Sequences.GeographyKey

ID: sql-wwi-dw:sequence:sequences.geographykey. Depth: inventory. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-dw-objects.jsonl#L290](../../exports/discovery/sql-wwi-dw-objects.jsonl#L290), [sql-wwi-dw-objects.csv#L291](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L291).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-007. Questions: Q-005, Q-008.

## Sequences.GlAccountKey

ID: sql-wwi-dw:sequence:sequences.glaccountkey. Depth: inventory. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-dw-objects.jsonl#L291](../../exports/discovery/sql-wwi-dw-objects.jsonl#L291), [sql-wwi-dw-objects.csv#L292](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L292).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-007. Questions: Q-005, Q-008.

## Sequences.LineageKey

ID: sql-wwi-dw:sequence:sequences.lineagekey. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-dw-git.jsonl#L301](../../exports/discovery/sql-wwi-dw-git.jsonl#L301), [sql-wwi-dw-objects.jsonl#L292](../../exports/discovery/sql-wwi-dw-objects.jsonl#L292), [sql-wwi-dw-objects.csv#L293](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L293).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-007. Questions: Q-005, Q-008.

## Sequences.LoyaltyTierKey

ID: sql-wwi-dw:sequence:sequences.loyaltytierkey. Depth: inventory. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-dw-objects.jsonl#L293](../../exports/discovery/sql-wwi-dw-objects.jsonl#L293), [sql-wwi-dw-objects.csv#L294](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L294).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-007. Questions: Q-005, Q-008.

## Sequences.OrderStatusJunkKey

ID: sql-wwi-dw:sequence:sequences.orderstatusjunkkey. Depth: inventory. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-dw-objects.jsonl#L294](../../exports/discovery/sql-wwi-dw-objects.jsonl#L294), [sql-wwi-dw-objects.csv#L295](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L295).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-007. Questions: Q-005, Q-008.

## Sequences.PaymentMethodKey

ID: sql-wwi-dw:sequence:sequences.paymentmethodkey. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-dw-git.jsonl#L302](../../exports/discovery/sql-wwi-dw-git.jsonl#L302), [sql-wwi-dw-objects.jsonl#L295](../../exports/discovery/sql-wwi-dw-objects.jsonl#L295), [sql-wwi-dw-objects.csv#L296](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L296).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-007. Questions: Q-005, Q-008.

## Sequences.PaymentTermsKey

ID: sql-wwi-dw:sequence:sequences.paymenttermskey. Depth: inventory. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-dw-objects.jsonl#L296](../../exports/discovery/sql-wwi-dw-objects.jsonl#L296), [sql-wwi-dw-objects.csv#L297](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L297).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-007. Questions: Q-005, Q-008.

## Sequences.ProductCategoryKey

ID: sql-wwi-dw:sequence:sequences.productcategorykey. Depth: inventory. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-dw-objects.jsonl#L297](../../exports/discovery/sql-wwi-dw-objects.jsonl#L297), [sql-wwi-dw-objects.csv#L298](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L298).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-007. Questions: Q-005, Q-008.

## Sequences.ProductHierarchyKey

ID: sql-wwi-dw:sequence:sequences.producthierarchykey. Depth: inventory. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-dw-objects.jsonl#L298](../../exports/discovery/sql-wwi-dw-objects.jsonl#L298), [sql-wwi-dw-objects.csv#L299](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L299).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-007. Questions: Q-005, Q-008.

## Sequences.PromotionKey

ID: sql-wwi-dw:sequence:sequences.promotionkey. Depth: inventory. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-dw-objects.jsonl#L299](../../exports/discovery/sql-wwi-dw-objects.jsonl#L299), [sql-wwi-dw-objects.csv#L300](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L300).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-006. Questions: Q-005, Q-008.

## Sequences.RegionKey

ID: sql-wwi-dw:sequence:sequences.regionkey. Depth: inventory. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-dw-objects.jsonl#L300](../../exports/discovery/sql-wwi-dw-objects.jsonl#L300), [sql-wwi-dw-objects.csv#L301](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L301).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-006. Questions: Q-005, Q-008.

## Sequences.ReturnReasonKey

ID: sql-wwi-dw:sequence:sequences.returnreasonkey. Depth: inventory. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-dw-objects.jsonl#L303](../../exports/discovery/sql-wwi-dw-objects.jsonl#L303), [sql-wwi-dw-objects.csv#L304](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L304).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-006. Questions: Q-005, Q-008.

## Sequences.SalesChannelKey

ID: sql-wwi-dw:sequence:sequences.saleschannelkey. Depth: inventory. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-dw-objects.jsonl#L304](../../exports/discovery/sql-wwi-dw-objects.jsonl#L304), [sql-wwi-dw-objects.csv#L305](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L305).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-006. Questions: Q-005, Q-008.

## Sequences.SalespersonKey

ID: sql-wwi-dw:sequence:sequences.salespersonkey. Depth: inventory. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-dw-objects.jsonl#L305](../../exports/discovery/sql-wwi-dw-objects.jsonl#L305), [sql-wwi-dw-objects.csv#L306](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L306).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-006. Questions: Q-005, Q-008.

## Sequences.SalesTerritoryKey

ID: sql-wwi-dw:sequence:sequences.salesterritorykey. Depth: inventory. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-dw-objects.jsonl#L306](../../exports/discovery/sql-wwi-dw-objects.jsonl#L306), [sql-wwi-dw-objects.csv#L307](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L307).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-006. Questions: Q-005, Q-008.

## Sequences.StockItemKey

ID: sql-wwi-dw:sequence:sequences.stockitemkey. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-dw-git.jsonl#L303](../../exports/discovery/sql-wwi-dw-git.jsonl#L303), [sql-wwi-dw-objects.jsonl#L307](../../exports/discovery/sql-wwi-dw-objects.jsonl#L307), [sql-wwi-dw-objects.csv#L308](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L308).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-006. Questions: Q-005, Q-008.

## Sequences.SupplierCategoryKey

ID: sql-wwi-dw:sequence:sequences.suppliercategorykey. Depth: inventory. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-dw-objects.jsonl#L308](../../exports/discovery/sql-wwi-dw-objects.jsonl#L308), [sql-wwi-dw-objects.csv#L309](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L309).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-006. Questions: Q-005, Q-008.

## Sequences.SupplierKey

ID: sql-wwi-dw:sequence:sequences.supplierkey. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-dw-git.jsonl#L304](../../exports/discovery/sql-wwi-dw-git.jsonl#L304), [sql-wwi-dw-objects.jsonl#L309](../../exports/discovery/sql-wwi-dw-objects.jsonl#L309), [sql-wwi-dw-objects.csv#L310](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L310).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-006. Questions: Q-005, Q-008.

## Sequences.TransactionTypeKey

ID: sql-wwi-dw:sequence:sequences.transactiontypekey. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-dw-git.jsonl#L305](../../exports/discovery/sql-wwi-dw-git.jsonl#L305), [sql-wwi-dw-objects.jsonl#L310](../../exports/discovery/sql-wwi-dw-objects.jsonl#L310), [sql-wwi-dw-objects.csv#L311](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L311).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-006. Questions: Q-005, Q-008.

## Sequences.VendorContractKey

ID: sql-wwi-dw:sequence:sequences.vendorcontractkey. Depth: inventory. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-dw-objects.jsonl#L311](../../exports/discovery/sql-wwi-dw-objects.jsonl#L311), [sql-wwi-dw-objects.csv#L312](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L312).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-006. Questions: Q-005, Q-008.

## Sequences.WarehouseSiteKey

ID: sql-wwi-dw:sequence:sequences.warehousesitekey. Depth: inventory. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-dw-objects.jsonl#L312](../../exports/discovery/sql-wwi-dw-objects.jsonl#L312), [sql-wwi-dw-objects.csv#L313](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L313).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-006. Questions: Q-005, Q-008.

## Aggregate.Customer 360

ID: sql-wwi-dw:table:aggregate.customer%20360. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L156](../../exports/discovery/sql-wwi-dw-git.jsonl#L156), [sql-wwi-dw-objects.jsonl#L1](../../exports/discovery/sql-wwi-dw-objects.jsonl#L1), [sql-wwi-dw-row_estimates.jsonl#L1](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L1), [sql-wwi-dw-objects.csv#L2](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L2).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-096. Questions: Q-005, Q-008.

## Aggregate.Customer Rolling 12 Month

ID: sql-wwi-dw:table:aggregate.customer%20rolling%2012%20month. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L157](../../exports/discovery/sql-wwi-dw-git.jsonl#L157), [sql-wwi-dw-objects.jsonl#L2](../../exports/discovery/sql-wwi-dw-objects.jsonl#L2), [sql-wwi-dw-row_estimates.jsonl#L2](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L2), [sql-wwi-dw-objects.csv#L3](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L3).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-088. Questions: Q-005, Q-008.

## Aggregate.Daily Inventory Health

ID: sql-wwi-dw:table:aggregate.daily%20inventory%20health. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L159](../../exports/discovery/sql-wwi-dw-git.jsonl#L159), [sql-wwi-dw-objects.jsonl#L3](../../exports/discovery/sql-wwi-dw-objects.jsonl#L3), [sql-wwi-dw-row_estimates.jsonl#L3](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L3), [sql-wwi-dw-objects.csv#L4](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L4).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-096. Questions: Q-005, Q-008.

## Aggregate.Daily Sales Summary

ID: sql-wwi-dw:table:aggregate.daily%20sales%20summary. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L158](../../exports/discovery/sql-wwi-dw-git.jsonl#L158), [sql-wwi-dw-objects.jsonl#L4](../../exports/discovery/sql-wwi-dw-objects.jsonl#L4), [sql-wwi-dw-row_estimates.jsonl#L4](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L4), [sql-wwi-dw-objects.csv#L5](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L5).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-087. Questions: Q-005, Q-008.

## Aggregate.Delivery Performance Summary

ID: sql-wwi-dw:table:aggregate.delivery%20performance%20summary. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L160](../../exports/discovery/sql-wwi-dw-git.jsonl#L160), [sql-wwi-dw-objects.jsonl#L5](../../exports/discovery/sql-wwi-dw-objects.jsonl#L5), [sql-wwi-dw-row_estimates.jsonl#L5](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L5), [sql-wwi-dw-objects.csv#L6](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L6).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-096. Questions: Q-005, Q-008.

## Aggregate.Finance Close Summary

ID: sql-wwi-dw:table:aggregate.finance%20close%20summary. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L161](../../exports/discovery/sql-wwi-dw-git.jsonl#L161), [sql-wwi-dw-objects.jsonl#L6](../../exports/discovery/sql-wwi-dw-objects.jsonl#L6), [sql-wwi-dw-row_estimates.jsonl#L6](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L6), [sql-wwi-dw-objects.csv#L7](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L7).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-086. Questions: Q-005, Q-008.

## Aggregate.Monthly Margin Analysis

ID: sql-wwi-dw:table:aggregate.monthly%20margin%20analysis. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L163](../../exports/discovery/sql-wwi-dw-git.jsonl#L163), [sql-wwi-dw-objects.jsonl#L7](../../exports/discovery/sql-wwi-dw-objects.jsonl#L7), [sql-wwi-dw-row_estimates.jsonl#L7](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L7), [sql-wwi-dw-objects.csv#L8](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L8).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-085. Questions: Q-005, Q-008.

## Aggregate.Monthly Sales Summary

ID: sql-wwi-dw:table:aggregate.monthly%20sales%20summary. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L162](../../exports/discovery/sql-wwi-dw-git.jsonl#L162), [sql-wwi-dw-objects.jsonl#L8](../../exports/discovery/sql-wwi-dw-objects.jsonl#L8), [sql-wwi-dw-row_estimates.jsonl#L8](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L8), [sql-wwi-dw-objects.csv#L9](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L9).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-097. Questions: Q-005, Q-008.

## Aggregate.Product Performance

ID: sql-wwi-dw:table:aggregate.product%20performance. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L164](../../exports/discovery/sql-wwi-dw-git.jsonl#L164), [sql-wwi-dw-objects.jsonl#L9](../../exports/discovery/sql-wwi-dw-objects.jsonl#L9), [sql-wwi-dw-row_estimates.jsonl#L9](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L9), [sql-wwi-dw-objects.csv#L10](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L10).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-084. Questions: Q-005, Q-008.

## Aggregate.Promotion Effectiveness

ID: sql-wwi-dw:table:aggregate.promotion%20effectiveness. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L165](../../exports/discovery/sql-wwi-dw-git.jsonl#L165), [sql-wwi-dw-objects.jsonl#L10](../../exports/discovery/sql-wwi-dw-objects.jsonl#L10), [sql-wwi-dw-row_estimates.jsonl#L10](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L10), [sql-wwi-dw-objects.csv#L11](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L11).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-096. Questions: Q-005, Q-008.

## Aggregate.Regional Sales Performance

ID: sql-wwi-dw:table:aggregate.regional%20sales%20performance. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L166](../../exports/discovery/sql-wwi-dw-git.jsonl#L166), [sql-wwi-dw-objects.jsonl#L11](../../exports/discovery/sql-wwi-dw-objects.jsonl#L11), [sql-wwi-dw-row_estimates.jsonl#L11](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L11), [sql-wwi-dw-objects.csv#L12](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L12).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-032. Questions: Q-005, Q-008.

## Aggregate.Supplier Performance

ID: sql-wwi-dw:table:aggregate.supplier%20performance. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L167](../../exports/discovery/sql-wwi-dw-git.jsonl#L167), [sql-wwi-dw-objects.jsonl#L12](../../exports/discovery/sql-wwi-dw-objects.jsonl#L12), [sql-wwi-dw-row_estimates.jsonl#L12](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L12), [sql-wwi-dw-objects.csv#L13](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L13).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-083. Questions: Q-005, Q-008.

## dbo.SampleVersion

ID: sql-wwi-dw:table:dbo.sampleversion. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-dw-git.jsonl#L310](../../exports/discovery/sql-wwi-dw-git.jsonl#L310).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Dimension.Buying Group

ID: sql-wwi-dw:table:dimension.buying%20group. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L180](../../exports/discovery/sql-wwi-dw-git.jsonl#L180), [sql-wwi-dw-objects.jsonl#L19](../../exports/discovery/sql-wwi-dw-objects.jsonl#L19), [sql-wwi-dw-row_estimates.jsonl#L13](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L13), [sql-wwi-dw-objects.csv#L20](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L20).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-018. Questions: Q-005, Q-008.

## Dimension.Carrier

ID: sql-wwi-dw:table:dimension.carrier. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L181](../../exports/discovery/sql-wwi-dw-git.jsonl#L181), [sql-wwi-dw-objects.jsonl#L20](../../exports/discovery/sql-wwi-dw-objects.jsonl#L20), [sql-wwi-dw-row_estimates.jsonl#L14](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L14), [sql-wwi-dw-objects.csv#L21](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L21).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-017. Questions: Q-005, Q-008.

## Dimension.City

ID: sql-wwi-dw:table:dimension.city. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L182](../../exports/discovery/sql-wwi-dw-git.jsonl#L182), [sql-wwi-dw-git.jsonl#L244](../../exports/discovery/sql-wwi-dw-git.jsonl#L244), [sql-wwi-dw-objects.jsonl#L21](../../exports/discovery/sql-wwi-dw-objects.jsonl#L21), [sql-wwi-dw-row_estimates.jsonl#L15](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L15), [sql-wwi-dw-objects.csv#L22](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L22).
Resolved: none. Unresolved: 23 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-054. Questions: Q-005, Q-008.

## Dimension.Cost Center

ID: sql-wwi-dw:table:dimension.cost%20center. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L183](../../exports/discovery/sql-wwi-dw-git.jsonl#L183), [sql-wwi-dw-objects.jsonl#L22](../../exports/discovery/sql-wwi-dw-objects.jsonl#L22), [sql-wwi-dw-row_estimates.jsonl#L16](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L16), [sql-wwi-dw-objects.csv#L23](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L23).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-010. Questions: Q-005, Q-008.

## Dimension.Country

ID: sql-wwi-dw:table:dimension.country. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L184](../../exports/discovery/sql-wwi-dw-git.jsonl#L184), [sql-wwi-dw-objects.jsonl#L23](../../exports/discovery/sql-wwi-dw-objects.jsonl#L23), [sql-wwi-dw-row_estimates.jsonl#L17](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L17), [sql-wwi-dw-objects.csv#L24](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L24).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-009. Questions: Q-005, Q-008.

## Dimension.Currency

ID: sql-wwi-dw:table:dimension.currency. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L185](../../exports/discovery/sql-wwi-dw-git.jsonl#L185), [sql-wwi-dw-objects.jsonl#L24](../../exports/discovery/sql-wwi-dw-objects.jsonl#L24), [sql-wwi-dw-row_estimates.jsonl#L18](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L18), [sql-wwi-dw-objects.csv#L25](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L25).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-016. Questions: Q-005, Q-008.

## Dimension.Customer

ID: sql-wwi-dw:table:dimension.customer. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L190](../../exports/discovery/sql-wwi-dw-git.jsonl#L190), [sql-wwi-dw-git.jsonl#L245](../../exports/discovery/sql-wwi-dw-git.jsonl#L245), [sql-wwi-dw-objects.jsonl#L25](../../exports/discovery/sql-wwi-dw-objects.jsonl#L25), [sql-wwi-dw-row_estimates.jsonl#L19](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L19), [sql-wwi-dw-objects.csv#L26](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L26).
Resolved: none. Unresolved: 24 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-054. Questions: Q-005, Q-008.

## Dimension.Customer Buying Group Bridge

ID: sql-wwi-dw:table:dimension.customer%20buying%20group%20bridge. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L186](../../exports/discovery/sql-wwi-dw-git.jsonl#L186), [sql-wwi-dw-objects.jsonl#L26](../../exports/discovery/sql-wwi-dw-objects.jsonl#L26), [sql-wwi-dw-row_estimates.jsonl#L20](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L20), [sql-wwi-dw-objects.csv#L27](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L27).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-006. Questions: Q-005, Q-008.

## Dimension.Customer Category

ID: sql-wwi-dw:table:dimension.customer%20category. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L187](../../exports/discovery/sql-wwi-dw-git.jsonl#L187), [sql-wwi-dw-objects.jsonl#L27](../../exports/discovery/sql-wwi-dw-objects.jsonl#L27), [sql-wwi-dw-row_estimates.jsonl#L21](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L21), [sql-wwi-dw-objects.csv#L28](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L28).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-006. Questions: Q-005, Q-008.

## Dimension.Customer Demographic

ID: sql-wwi-dw:table:dimension.customer%20demographic. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L188](../../exports/discovery/sql-wwi-dw-git.jsonl#L188), [sql-wwi-dw-objects.jsonl#L28](../../exports/discovery/sql-wwi-dw-objects.jsonl#L28), [sql-wwi-dw-row_estimates.jsonl#L22](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L22), [sql-wwi-dw-objects.csv#L29](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L29).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-006. Questions: Q-005, Q-008.

## Dimension.Customer Segment

ID: sql-wwi-dw:table:dimension.customer%20segment. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L189](../../exports/discovery/sql-wwi-dw-git.jsonl#L189), [sql-wwi-dw-objects.jsonl#L29](../../exports/discovery/sql-wwi-dw-objects.jsonl#L29), [sql-wwi-dw-row_estimates.jsonl#L23](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L23), [sql-wwi-dw-objects.csv#L30](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L30).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-054. Questions: Q-005, Q-008.

## Dimension.Date

ID: sql-wwi-dw:table:dimension.date. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L191](../../exports/discovery/sql-wwi-dw-git.jsonl#L191), [sql-wwi-dw-git.jsonl#L246](../../exports/discovery/sql-wwi-dw-git.jsonl#L246), [sql-wwi-dw-objects.jsonl#L30](../../exports/discovery/sql-wwi-dw-objects.jsonl#L30), [sql-wwi-dw-row_estimates.jsonl#L24](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L24), [sql-wwi-dw-objects.csv#L31](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L31).
Resolved: none. Unresolved: 71 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-033. Questions: Q-005, Q-008.

## Dimension.Employee

ID: sql-wwi-dw:table:dimension.employee. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L193](../../exports/discovery/sql-wwi-dw-git.jsonl#L193), [sql-wwi-dw-git.jsonl#L247](../../exports/discovery/sql-wwi-dw-git.jsonl#L247), [sql-wwi-dw-objects.jsonl#L31](../../exports/discovery/sql-wwi-dw-objects.jsonl#L31), [sql-wwi-dw-row_estimates.jsonl#L25](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L25), [sql-wwi-dw-objects.csv#L32](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L32).
Resolved: none. Unresolved: 19 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-054. Questions: Q-005, Q-008.

## Dimension.Employee Territory Bridge

ID: sql-wwi-dw:table:dimension.employee%20territory%20bridge. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L192](../../exports/discovery/sql-wwi-dw-git.jsonl#L192), [sql-wwi-dw-objects.jsonl#L32](../../exports/discovery/sql-wwi-dw-objects.jsonl#L32), [sql-wwi-dw-row_estimates.jsonl#L26](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L26), [sql-wwi-dw-objects.csv#L33](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L33).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-010. Questions: Q-005, Q-008.

## Dimension.Fiscal Calendar

ID: sql-wwi-dw:table:dimension.fiscal%20calendar. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L194](../../exports/discovery/sql-wwi-dw-git.jsonl#L194), [sql-wwi-dw-objects.jsonl#L33](../../exports/discovery/sql-wwi-dw-objects.jsonl#L33), [sql-wwi-dw-row_estimates.jsonl#L27](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L27), [sql-wwi-dw-objects.csv#L34](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L34).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-006. Questions: Q-005, Q-008.

## Dimension.Geography

ID: sql-wwi-dw:table:dimension.geography. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L196](../../exports/discovery/sql-wwi-dw-git.jsonl#L196), [sql-wwi-dw-objects.jsonl#L34](../../exports/discovery/sql-wwi-dw-objects.jsonl#L34), [sql-wwi-dw-row_estimates.jsonl#L28](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L28), [sql-wwi-dw-objects.csv#L35](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L35).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-054. Questions: Q-005, Q-008.

## Dimension.GL Account

ID: sql-wwi-dw:table:dimension.gl%20account. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L195](../../exports/discovery/sql-wwi-dw-git.jsonl#L195), [sql-wwi-dw-objects.jsonl#L35](../../exports/discovery/sql-wwi-dw-objects.jsonl#L35), [sql-wwi-dw-row_estimates.jsonl#L29](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L29), [sql-wwi-dw-objects.csv#L36](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L36).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-008. Questions: Q-005, Q-008.

## Dimension.Loyalty Tier

ID: sql-wwi-dw:table:dimension.loyalty%20tier. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L197](../../exports/discovery/sql-wwi-dw-git.jsonl#L197), [sql-wwi-dw-objects.jsonl#L36](../../exports/discovery/sql-wwi-dw-objects.jsonl#L36), [sql-wwi-dw-row_estimates.jsonl#L30](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L30), [sql-wwi-dw-objects.csv#L37](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L37).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-015. Questions: Q-005, Q-008.

## Dimension.Order Status Junk

ID: sql-wwi-dw:table:dimension.order%20status%20junk. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L198](../../exports/discovery/sql-wwi-dw-git.jsonl#L198), [sql-wwi-dw-objects.jsonl#L37](../../exports/discovery/sql-wwi-dw-objects.jsonl#L37), [sql-wwi-dw-row_estimates.jsonl#L31](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L31), [sql-wwi-dw-objects.csv#L38](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L38).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-012. Questions: Q-005, Q-008.

## Dimension.Payment Method

ID: sql-wwi-dw:table:dimension.payment%20method. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L199](../../exports/discovery/sql-wwi-dw-git.jsonl#L199), [sql-wwi-dw-git.jsonl#L248](../../exports/discovery/sql-wwi-dw-git.jsonl#L248), [sql-wwi-dw-objects.jsonl#L38](../../exports/discovery/sql-wwi-dw-objects.jsonl#L38), [sql-wwi-dw-row_estimates.jsonl#L32](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L32), [sql-wwi-dw-objects.csv#L39](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L39).
Resolved: none. Unresolved: 10 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-054. Questions: Q-005, Q-008.

## Dimension.Payment Terms

ID: sql-wwi-dw:table:dimension.payment%20terms. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L200](../../exports/discovery/sql-wwi-dw-git.jsonl#L200), [sql-wwi-dw-objects.jsonl#L39](../../exports/discovery/sql-wwi-dw-objects.jsonl#L39), [sql-wwi-dw-row_estimates.jsonl#L33](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L33), [sql-wwi-dw-objects.csv#L40](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L40).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-008. Questions: Q-005, Q-008.

## Dimension.Product Category

ID: sql-wwi-dw:table:dimension.product%20category. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L201](../../exports/discovery/sql-wwi-dw-git.jsonl#L201), [sql-wwi-dw-objects.jsonl#L40](../../exports/discovery/sql-wwi-dw-objects.jsonl#L40), [sql-wwi-dw-row_estimates.jsonl#L34](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L34), [sql-wwi-dw-objects.csv#L41](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L41).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-019. Questions: Q-005, Q-008.

## Dimension.Product Hierarchy

ID: sql-wwi-dw:table:dimension.product%20hierarchy. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L202](../../exports/discovery/sql-wwi-dw-git.jsonl#L202), [sql-wwi-dw-objects.jsonl#L41](../../exports/discovery/sql-wwi-dw-objects.jsonl#L41), [sql-wwi-dw-row_estimates.jsonl#L35](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L35), [sql-wwi-dw-objects.csv#L42](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L42).
Resolved: depends_on → sql-wwi-dw:table:dimension.product%20hierarchy. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-035. Questions: Q-005, Q-008.

## Dimension.Promotion

ID: sql-wwi-dw:table:dimension.promotion. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L203](../../exports/discovery/sql-wwi-dw-git.jsonl#L203), [sql-wwi-dw-objects.jsonl#L42](../../exports/discovery/sql-wwi-dw-objects.jsonl#L42), [sql-wwi-dw-row_estimates.jsonl#L36](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L36), [sql-wwi-dw-objects.csv#L43](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L43).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-054. Questions: Q-005, Q-008.

## Dimension.Region

ID: sql-wwi-dw:table:dimension.region. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L204](../../exports/discovery/sql-wwi-dw-git.jsonl#L204), [sql-wwi-dw-objects.jsonl#L43](../../exports/discovery/sql-wwi-dw-objects.jsonl#L43), [sql-wwi-dw-row_estimates.jsonl#L37](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L37), [sql-wwi-dw-objects.csv#L44](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L44).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-010. Questions: Q-005, Q-008.

## Dimension.Return Reason

ID: sql-wwi-dw:table:dimension.return%20reason. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L205](../../exports/discovery/sql-wwi-dw-git.jsonl#L205), [sql-wwi-dw-objects.jsonl#L44](../../exports/discovery/sql-wwi-dw-objects.jsonl#L44), [sql-wwi-dw-row_estimates.jsonl#L38](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L38), [sql-wwi-dw-objects.csv#L45](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L45).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-013. Questions: Q-005, Q-008.

## Dimension.Sales Channel

ID: sql-wwi-dw:table:dimension.sales%20channel. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L206](../../exports/discovery/sql-wwi-dw-git.jsonl#L206), [sql-wwi-dw-objects.jsonl#L45](../../exports/discovery/sql-wwi-dw-objects.jsonl#L45), [sql-wwi-dw-row_estimates.jsonl#L39](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L39), [sql-wwi-dw-objects.csv#L46](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L46).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-014. Questions: Q-005, Q-008.

## Dimension.Sales Territory

ID: sql-wwi-dw:table:dimension.sales%20territory. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L207](../../exports/discovery/sql-wwi-dw-git.jsonl#L207), [sql-wwi-dw-objects.jsonl#L46](../../exports/discovery/sql-wwi-dw-objects.jsonl#L46), [sql-wwi-dw-row_estimates.jsonl#L40](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L40), [sql-wwi-dw-objects.csv#L47](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L47).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-036. Questions: Q-005, Q-008.

## Dimension.Salesperson

ID: sql-wwi-dw:table:dimension.salesperson. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L208](../../exports/discovery/sql-wwi-dw-git.jsonl#L208), [sql-wwi-dw-objects.jsonl#L47](../../exports/discovery/sql-wwi-dw-objects.jsonl#L47), [sql-wwi-dw-row_estimates.jsonl#L41](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L41), [sql-wwi-dw-objects.csv#L48](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L48).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-054. Questions: Q-005, Q-008.

## Dimension.Stock Item

ID: sql-wwi-dw:table:dimension.stock%20item. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L209](../../exports/discovery/sql-wwi-dw-git.jsonl#L209), [sql-wwi-dw-git.jsonl#L249](../../exports/discovery/sql-wwi-dw-git.jsonl#L249), [sql-wwi-dw-objects.jsonl#L48](../../exports/discovery/sql-wwi-dw-objects.jsonl#L48), [sql-wwi-dw-row_estimates.jsonl#L42](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L42), [sql-wwi-dw-objects.csv#L49](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L49).
Resolved: none. Unresolved: 29 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-054. Questions: Q-005, Q-008.

## Dimension.Supplier

ID: sql-wwi-dw:table:dimension.supplier. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L211](../../exports/discovery/sql-wwi-dw-git.jsonl#L211), [sql-wwi-dw-git.jsonl#L250](../../exports/discovery/sql-wwi-dw-git.jsonl#L250), [sql-wwi-dw-objects.jsonl#L49](../../exports/discovery/sql-wwi-dw-objects.jsonl#L49), [sql-wwi-dw-row_estimates.jsonl#L43](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L43), [sql-wwi-dw-objects.csv#L50](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L50).
Resolved: none. Unresolved: 21 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-054. Questions: Q-005, Q-008.

## Dimension.Supplier Category

ID: sql-wwi-dw:table:dimension.supplier%20category. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L210](../../exports/discovery/sql-wwi-dw-git.jsonl#L210), [sql-wwi-dw-objects.jsonl#L50](../../exports/discovery/sql-wwi-dw-objects.jsonl#L50), [sql-wwi-dw-row_estimates.jsonl#L44](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L44), [sql-wwi-dw-objects.csv#L51](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L51).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-032. Questions: Q-005, Q-008.

## Dimension.Tax Jurisdiction

ID: sql-wwi-dw:table:dimension.tax%20jurisdiction. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L212](../../exports/discovery/sql-wwi-dw-git.jsonl#L212), [sql-wwi-dw-objects.jsonl#L51](../../exports/discovery/sql-wwi-dw-objects.jsonl#L51), [sql-wwi-dw-row_estimates.jsonl#L45](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L45), [sql-wwi-dw-objects.csv#L52](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L52).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-009. Questions: Q-005, Q-008.

## Dimension.Time

ID: sql-wwi-dw:table:dimension.time. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L213](../../exports/discovery/sql-wwi-dw-git.jsonl#L213), [sql-wwi-dw-objects.jsonl#L52](../../exports/discovery/sql-wwi-dw-objects.jsonl#L52), [sql-wwi-dw-row_estimates.jsonl#L46](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L46), [sql-wwi-dw-objects.csv#L53](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L53).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-011. Questions: Q-005, Q-008.

## Dimension.Transaction Type

ID: sql-wwi-dw:table:dimension.transaction%20type. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L214](../../exports/discovery/sql-wwi-dw-git.jsonl#L214), [sql-wwi-dw-git.jsonl#L251](../../exports/discovery/sql-wwi-dw-git.jsonl#L251), [sql-wwi-dw-objects.jsonl#L53](../../exports/discovery/sql-wwi-dw-objects.jsonl#L53), [sql-wwi-dw-row_estimates.jsonl#L47](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L47), [sql-wwi-dw-objects.csv#L54](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L54).
Resolved: none. Unresolved: 11 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-054. Questions: Q-005, Q-008.

## Dimension.Vendor Contract

ID: sql-wwi-dw:table:dimension.vendor%20contract. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L215](../../exports/discovery/sql-wwi-dw-git.jsonl#L215), [sql-wwi-dw-objects.jsonl#L54](../../exports/discovery/sql-wwi-dw-objects.jsonl#L54), [sql-wwi-dw-row_estimates.jsonl#L48](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L48), [sql-wwi-dw-objects.csv#L55](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L55).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-054. Questions: Q-005, Q-008.

## Dimension.Warehouse Site

ID: sql-wwi-dw:table:dimension.warehouse%20site. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L216](../../exports/discovery/sql-wwi-dw-git.jsonl#L216), [sql-wwi-dw-objects.jsonl#L64](../../exports/discovery/sql-wwi-dw-objects.jsonl#L64), [sql-wwi-dw-row_estimates.jsonl#L49](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L49), [sql-wwi-dw-objects.csv#L65](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L65).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-054. Questions: Q-005, Q-008.

## etl.ArchiveExpiryList

ID: sql-wwi-dw:table:etl.archiveexpirylist. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L27](../../exports/discovery/sql-wwi-dw-git.jsonl#L27), [sql-wwi-dw-objects.jsonl#L65](../../exports/discovery/sql-wwi-dw-objects.jsonl#L65), [sql-wwi-dw-row_estimates.jsonl#L50](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L50), [sql-wwi-dw-objects.csv#L66](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L66).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-006. Questions: Q-005, Q-008.

## etl.Batch

ID: sql-wwi-dw:table:etl.batch. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L2](../../exports/discovery/sql-wwi-dw-git.jsonl#L2), [sql-wwi-dw-objects.jsonl#L66](../../exports/discovery/sql-wwi-dw-objects.jsonl#L66), [sql-wwi-dw-row_estimates.jsonl#L51](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L51), [sql-wwi-dw-objects.csv#L67](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L67).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-054. Questions: Q-005, Q-008.

## etl.BatchArchive

ID: sql-wwi-dw:table:etl.batcharchive. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L19](../../exports/discovery/sql-wwi-dw-git.jsonl#L19), [sql-wwi-dw-objects.jsonl#L67](../../exports/discovery/sql-wwi-dw-objects.jsonl#L67), [sql-wwi-dw-row_estimates.jsonl#L52](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L52), [sql-wwi-dw-objects.csv#L68](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L68).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-006. Questions: Q-005, Q-008.

## etl.BatchHold

ID: sql-wwi-dw:table:etl.batchhold. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L17](../../exports/discovery/sql-wwi-dw-git.jsonl#L17), [sql-wwi-dw-objects.jsonl#L68](../../exports/discovery/sql-wwi-dw-objects.jsonl#L68), [sql-wwi-dw-row_estimates.jsonl#L53](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L53), [sql-wwi-dw-objects.csv#L69](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L69).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-006. Questions: Q-005, Q-008.

## etl.BatchStep

ID: sql-wwi-dw:table:etl.batchstep. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L3](../../exports/discovery/sql-wwi-dw-git.jsonl#L3), [sql-wwi-dw-objects.jsonl#L69](../../exports/discovery/sql-wwi-dw-objects.jsonl#L69), [sql-wwi-dw-row_estimates.jsonl#L54](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L54), [sql-wwi-dw-objects.csv#L70](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L70).
Resolved: depends_on → sql-wwi-dw:table:etl.batch; reads → sql-wwi-dw:table:etl.batch. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-054. Questions: Q-005, Q-008.

## etl.BatchStepRerunRequest

ID: sql-wwi-dw:table:etl.batchsteprerunrequest. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L18](../../exports/discovery/sql-wwi-dw-git.jsonl#L18), [sql-wwi-dw-objects.jsonl#L70](../../exports/discovery/sql-wwi-dw-objects.jsonl#L70), [sql-wwi-dw-row_estimates.jsonl#L55](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L55), [sql-wwi-dw-objects.csv#L71](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L71).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-006. Questions: Q-005, Q-008.

## etl.Configuration

ID: sql-wwi-dw:table:etl.configuration. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L9](../../exports/discovery/sql-wwi-dw-git.jsonl#L9), [sql-wwi-dw-objects.jsonl#L71](../../exports/discovery/sql-wwi-dw-objects.jsonl#L71), [sql-wwi-dw-row_estimates.jsonl#L56](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L56), [sql-wwi-dw-objects.csv#L72](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L72).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-010. Questions: Q-005, Q-008.

## etl.ControlPurgeAudit

ID: sql-wwi-dw:table:etl.controlpurgeaudit. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L50](../../exports/discovery/sql-wwi-dw-git.jsonl#L50), [sql-wwi-dw-objects.jsonl#L72](../../exports/discovery/sql-wwi-dw-objects.jsonl#L72), [sql-wwi-dw-row_estimates.jsonl#L57](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L57), [sql-wwi-dw-objects.csv#L73](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L73).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-054. Questions: Q-005, Q-008.

## etl.DataQualityResult

ID: sql-wwi-dw:table:etl.dataqualityresult. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L13](../../exports/discovery/sql-wwi-dw-git.jsonl#L13), [sql-wwi-dw-objects.jsonl#L73](../../exports/discovery/sql-wwi-dw-objects.jsonl#L73), [sql-wwi-dw-row_estimates.jsonl#L58](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L58), [sql-wwi-dw-objects.csv#L74](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L74).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-054. Questions: Q-005, Q-008.

## etl.DataQualityRule

ID: sql-wwi-dw:table:etl.dataqualityrule. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L12](../../exports/discovery/sql-wwi-dw-git.jsonl#L12), [sql-wwi-dw-objects.jsonl#L74](../../exports/discovery/sql-wwi-dw-objects.jsonl#L74), [sql-wwi-dw-row_estimates.jsonl#L59](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L59), [sql-wwi-dw-objects.csv#L75](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L75).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-009. Questions: Q-005, Q-008.

## etl.DataQualityRuleException

ID: sql-wwi-dw:table:etl.dataqualityruleexception. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L14](../../exports/discovery/sql-wwi-dw-git.jsonl#L14), [sql-wwi-dw-objects.jsonl#L75](../../exports/discovery/sql-wwi-dw-objects.jsonl#L75), [sql-wwi-dw-row_estimates.jsonl#L60](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L60), [sql-wwi-dw-objects.csv#L76](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L76).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-005. Questions: Q-005, Q-008.

## etl.ErrorLog

ID: sql-wwi-dw:table:etl.errorlog. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L7](../../exports/discovery/sql-wwi-dw-git.jsonl#L7), [sql-wwi-dw-objects.jsonl#L76](../../exports/discovery/sql-wwi-dw-objects.jsonl#L76), [sql-wwi-dw-row_estimates.jsonl#L61](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L61), [sql-wwi-dw-objects.csv#L77](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L77).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-054. Questions: Q-005, Q-008.

## etl.FactRekeyQueue

ID: sql-wwi-dw:table:etl.factrekeyqueue. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L34](../../exports/discovery/sql-wwi-dw-git.jsonl#L34), [sql-wwi-dw-objects.jsonl#L77](../../exports/discovery/sql-wwi-dw-objects.jsonl#L77), [sql-wwi-dw-row_estimates.jsonl#L62](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L62), [sql-wwi-dw-objects.csv#L78](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L78).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-005. Questions: Q-005, Q-008.

## etl.FileControlTotal

ID: sql-wwi-dw:table:etl.filecontroltotal. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L26](../../exports/discovery/sql-wwi-dw-git.jsonl#L26), [sql-wwi-dw-objects.jsonl#L78](../../exports/discovery/sql-wwi-dw-objects.jsonl#L78), [sql-wwi-dw-row_estimates.jsonl#L63](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L63), [sql-wwi-dw-objects.csv#L79](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L79).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-005. Questions: Q-005, Q-008.

## etl.FileIngestionLog

ID: sql-wwi-dw:table:etl.fileingestionlog. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L25](../../exports/discovery/sql-wwi-dw-git.jsonl#L25), [sql-wwi-dw-objects.jsonl#L79](../../exports/discovery/sql-wwi-dw-objects.jsonl#L79), [sql-wwi-dw-row_estimates.jsonl#L64](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L64), [sql-wwi-dw-objects.csv#L80](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L80).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-005. Questions: Q-005, Q-008.

## etl.FxRateAvailability

ID: sql-wwi-dw:table:etl.fxrateavailability. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L32](../../exports/discovery/sql-wwi-dw-git.jsonl#L32), [sql-wwi-dw-objects.jsonl#L80](../../exports/discovery/sql-wwi-dw-objects.jsonl#L80), [sql-wwi-dw-row_estimates.jsonl#L65](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L65), [sql-wwi-dw-objects.csv#L81](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L81).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-005. Questions: Q-005, Q-008.

## etl.InboundFileRegister

ID: sql-wwi-dw:table:etl.inboundfileregister. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L24](../../exports/discovery/sql-wwi-dw-git.jsonl#L24), [sql-wwi-dw-objects.jsonl#L81](../../exports/discovery/sql-wwi-dw-objects.jsonl#L81), [sql-wwi-dw-row_estimates.jsonl#L66](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L66), [sql-wwi-dw-objects.csv#L82](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L82).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-005. Questions: Q-005, Q-008.

## etl.LoadVolumeHistory

ID: sql-wwi-dw:table:etl.loadvolumehistory. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L23](../../exports/discovery/sql-wwi-dw-git.jsonl#L23), [sql-wwi-dw-objects.jsonl#L82](../../exports/discovery/sql-wwi-dw-objects.jsonl#L82), [sql-wwi-dw-row_estimates.jsonl#L67](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L67), [sql-wwi-dw-objects.csv#L83](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L83).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-005. Questions: Q-005, Q-008.

## etl.MaintenanceLog

ID: sql-wwi-dw:table:etl.maintenancelog. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L20](../../exports/discovery/sql-wwi-dw-git.jsonl#L20), [sql-wwi-dw-objects.jsonl#L83](../../exports/discovery/sql-wwi-dw-objects.jsonl#L83), [sql-wwi-dw-row_estimates.jsonl#L68](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L68), [sql-wwi-dw-objects.csv#L84](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L84).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-005. Questions: Q-005, Q-008.

## etl.OperatorNotification

ID: sql-wwi-dw:table:etl.operatornotification. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L16](../../exports/discovery/sql-wwi-dw-git.jsonl#L16), [sql-wwi-dw-objects.jsonl#L84](../../exports/discovery/sql-wwi-dw-objects.jsonl#L84), [sql-wwi-dw-row_estimates.jsonl#L69](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L69), [sql-wwi-dw-objects.csv#L85](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L85).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-005. Questions: Q-005, Q-008.

## etl.PackageDependency

ID: sql-wwi-dw:table:etl.packagedependency. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L11](../../exports/discovery/sql-wwi-dw-git.jsonl#L11), [sql-wwi-dw-objects.jsonl#L85](../../exports/discovery/sql-wwi-dw-objects.jsonl#L85), [sql-wwi-dw-row_estimates.jsonl#L70](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L70), [sql-wwi-dw-objects.csv#L86](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L86).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-005. Questions: Q-005, Q-008.

## etl.PackageExecution

ID: sql-wwi-dw:table:etl.packageexecution. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L4](../../exports/discovery/sql-wwi-dw-git.jsonl#L4), [sql-wwi-dw-objects.jsonl#L86](../../exports/discovery/sql-wwi-dw-objects.jsonl#L86), [sql-wwi-dw-row_estimates.jsonl#L71](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L71), [sql-wwi-dw-objects.csv#L87](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L87).
Resolved: depends_on → sql-wwi-dw:table:etl.batch; depends_on → sql-wwi-dw:table:etl.batchstep; reads → sql-wwi-dw:table:etl.batch; reads → sql-wwi-dw:table:etl.batchstep. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-054. Questions: Q-005, Q-008.

## etl.PreflightResult

ID: sql-wwi-dw:table:etl.preflightresult. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L22](../../exports/discovery/sql-wwi-dw-git.jsonl#L22), [sql-wwi-dw-objects.jsonl#L87](../../exports/discovery/sql-wwi-dw-objects.jsonl#L87), [sql-wwi-dw-row_estimates.jsonl#L72](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L72), [sql-wwi-dw-objects.csv#L88](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L88).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-005. Questions: Q-005, Q-008.

## etl.PurgeAudit

ID: sql-wwi-dw:table:etl.purgeaudit. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L21](../../exports/discovery/sql-wwi-dw-git.jsonl#L21), [sql-wwi-dw-objects.jsonl#L88](../../exports/discovery/sql-wwi-dw-objects.jsonl#L88), [sql-wwi-dw-row_estimates.jsonl#L73](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L73), [sql-wwi-dw-objects.csv#L89](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L89).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-005. Questions: Q-005, Q-008.

## etl.ReconciliationExemption

ID: sql-wwi-dw:table:etl.reconciliationexemption. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L10](../../exports/discovery/sql-wwi-dw-git.jsonl#L10), [sql-wwi-dw-objects.jsonl#L89](../../exports/discovery/sql-wwi-dw-objects.jsonl#L89), [sql-wwi-dw-row_estimates.jsonl#L74](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L74), [sql-wwi-dw-objects.csv#L90](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L90).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-009. Questions: Q-005, Q-008.

## etl.ReconciliationResult

ID: sql-wwi-dw:table:etl.reconciliationresult. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L15](../../exports/discovery/sql-wwi-dw-git.jsonl#L15), [sql-wwi-dw-objects.jsonl#L90](../../exports/discovery/sql-wwi-dw-objects.jsonl#L90), [sql-wwi-dw-row_estimates.jsonl#L75](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L75), [sql-wwi-dw-objects.csv#L91](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L91).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-005. Questions: Q-005, Q-008.

## etl.RegionPeriodStatus

ID: sql-wwi-dw:table:etl.regionperiodstatus. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L31](../../exports/discovery/sql-wwi-dw-git.jsonl#L31), [sql-wwi-dw-objects.jsonl#L91](../../exports/discovery/sql-wwi-dw-objects.jsonl#L91), [sql-wwi-dw-row_estimates.jsonl#L76](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L76), [sql-wwi-dw-objects.csv#L92](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L92).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-005. Questions: Q-005, Q-008.

## etl.RejectedRecord

ID: sql-wwi-dw:table:etl.rejectedrecord. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L8](../../exports/discovery/sql-wwi-dw-git.jsonl#L8), [sql-wwi-dw-objects.jsonl#L92](../../exports/discovery/sql-wwi-dw-objects.jsonl#L92), [sql-wwi-dw-row_estimates.jsonl#L77](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L77), [sql-wwi-dw-objects.csv#L93](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L93).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-055. Questions: Q-005, Q-008.

## etl.RejectedRecordStaging

ID: sql-wwi-dw:table:etl.rejectedrecordstaging. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L47](../../exports/discovery/sql-wwi-dw-git.jsonl#L47), [sql-wwi-dw-objects.jsonl#L93](../../exports/discovery/sql-wwi-dw-objects.jsonl#L93), [sql-wwi-dw-row_estimates.jsonl#L78](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L78), [sql-wwi-dw-objects.csv#L94](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L94).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-055. Questions: Q-005, Q-008.

## etl.RequiredConfigurationKey

ID: sql-wwi-dw:table:etl.requiredconfigurationkey. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L30](../../exports/discovery/sql-wwi-dw-git.jsonl#L30), [sql-wwi-dw-objects.jsonl#L94](../../exports/discovery/sql-wwi-dw-objects.jsonl#L94), [sql-wwi-dw-row_estimates.jsonl#L79](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L79), [sql-wwi-dw-objects.csv#L95](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L95).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-005. Questions: Q-005, Q-008.

## etl.RowCountAudit

ID: sql-wwi-dw:table:etl.rowcountaudit. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L6](../../exports/discovery/sql-wwi-dw-git.jsonl#L6), [sql-wwi-dw-objects.jsonl#L95](../../exports/discovery/sql-wwi-dw-objects.jsonl#L95), [sql-wwi-dw-row_estimates.jsonl#L80](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L80), [sql-wwi-dw-objects.csv#L96](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L96).
Resolved: depends_on → sql-wwi-dw:table:etl.packageexecution; reads → sql-wwi-dw:table:etl.packageexecution. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-055. Questions: Q-005, Q-008.

## etl.RowCountTolerance

ID: sql-wwi-dw:table:etl.rowcounttolerance. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L29](../../exports/discovery/sql-wwi-dw-git.jsonl#L29), [sql-wwi-dw-objects.jsonl#L96](../../exports/discovery/sql-wwi-dw-objects.jsonl#L96), [sql-wwi-dw-row_estimates.jsonl#L81](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L81), [sql-wwi-dw-objects.csv#L97](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L97).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-005. Questions: Q-005, Q-008.

## etl.SourceSystem

ID: sql-wwi-dw:table:etl.sourcesystem. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L1](../../exports/discovery/sql-wwi-dw-git.jsonl#L1), [sql-wwi-dw-objects.jsonl#L97](../../exports/discovery/sql-wwi-dw-objects.jsonl#L97), [sql-wwi-dw-row_estimates.jsonl#L82](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L82), [sql-wwi-dw-objects.csv#L98](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L98).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-005. Questions: Q-005, Q-008.

## etl.StagingTableRegister

ID: sql-wwi-dw:table:etl.stagingtableregister. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L28](../../exports/discovery/sql-wwi-dw-git.jsonl#L28), [sql-wwi-dw-objects.jsonl#L98](../../exports/discovery/sql-wwi-dw-objects.jsonl#L98), [sql-wwi-dw-row_estimates.jsonl#L83](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L83), [sql-wwi-dw-objects.csv#L99](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L99).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-005. Questions: Q-005, Q-008.

## etl.SupplierScoringWeight

ID: sql-wwi-dw:table:etl.supplierscoringweight. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L33](../../exports/discovery/sql-wwi-dw-git.jsonl#L33), [sql-wwi-dw-objects.jsonl#L99](../../exports/discovery/sql-wwi-dw-objects.jsonl#L99), [sql-wwi-dw-row_estimates.jsonl#L84](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L84), [sql-wwi-dw-objects.csv#L100](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L100).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-005. Questions: Q-005, Q-008.

## etl.Watermark

ID: sql-wwi-dw:table:etl.watermark. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L5](../../exports/discovery/sql-wwi-dw-git.jsonl#L5), [sql-wwi-dw-objects.jsonl#L126](../../exports/discovery/sql-wwi-dw-objects.jsonl#L126), [sql-wwi-dw-row_estimates.jsonl#L85](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L85), [sql-wwi-dw-objects.csv#L127](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L127).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-034. Questions: Q-005, Q-008.

## Fact.Credit Note

ID: sql-wwi-dw:table:fact.credit%20note. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L217](../../exports/discovery/sql-wwi-dw-git.jsonl#L217), [sql-wwi-dw-objects.jsonl#L127](../../exports/discovery/sql-wwi-dw-objects.jsonl#L127), [sql-wwi-dw-row_estimates.jsonl#L86](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L86), [sql-wwi-dw-objects.csv#L128](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L128).
Resolved: depends_on → sql-wwi-dw:table:dimension.customer; depends_on → sql-wwi-dw:table:dimension.date. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-090. Questions: Q-005, Q-008.

## Fact.Customer Transaction

ID: sql-wwi-dw:table:fact.customer%20transaction. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L218](../../exports/discovery/sql-wwi-dw-git.jsonl#L218), [sql-wwi-dw-objects.jsonl#L128](../../exports/discovery/sql-wwi-dw-objects.jsonl#L128), [sql-wwi-dw-row_estimates.jsonl#L87](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L87), [sql-wwi-dw-objects.csv#L129](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L129).
Resolved: depends_on → sql-wwi-dw:table:dimension.customer; depends_on → sql-wwi-dw:table:dimension.date; depends_on → sql-wwi-dw:table:dimension.transaction%20type. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-066. Questions: Q-005, Q-008.

## Fact.Daily Backlog

ID: sql-wwi-dw:table:fact.daily%20backlog. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L221](../../exports/discovery/sql-wwi-dw-git.jsonl#L221), [sql-wwi-dw-objects.jsonl#L129](../../exports/discovery/sql-wwi-dw-objects.jsonl#L129), [sql-wwi-dw-row_estimates.jsonl#L88](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L88), [sql-wwi-dw-objects.csv#L130](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L130).
Resolved: depends_on → sql-wwi-dw:table:dimension.date; depends_on → sql-wwi-dw:table:dimension.stock%20item. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-066. Questions: Q-005, Q-008.

## Fact.Daily Inventory Snapshot

ID: sql-wwi-dw:table:fact.daily%20inventory%20snapshot. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L219](../../exports/discovery/sql-wwi-dw-git.jsonl#L219), [sql-wwi-dw-objects.jsonl#L130](../../exports/discovery/sql-wwi-dw-objects.jsonl#L130), [sql-wwi-dw-row_estimates.jsonl#L89](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L89), [sql-wwi-dw-objects.csv#L131](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L131).
Resolved: depends_on → sql-wwi-dw:table:dimension.date; depends_on → sql-wwi-dw:table:dimension.stock%20item. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-074. Questions: Q-005, Q-008.

## Fact.Daily Sales Snapshot

ID: sql-wwi-dw:table:fact.daily%20sales%20snapshot. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L220](../../exports/discovery/sql-wwi-dw-git.jsonl#L220), [sql-wwi-dw-objects.jsonl#L131](../../exports/discovery/sql-wwi-dw-objects.jsonl#L131), [sql-wwi-dw-row_estimates.jsonl#L90](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L90), [sql-wwi-dw-objects.csv#L132](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L132).
Resolved: depends_on → sql-wwi-dw:table:dimension.date; depends_on → sql-wwi-dw:table:dimension.salesperson. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-102. Questions: Q-005, Q-008.

## Fact.Fact Load Hold

ID: sql-wwi-dw:table:fact.fact%20load%20hold. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L222](../../exports/discovery/sql-wwi-dw-git.jsonl#L222), [sql-wwi-dw-objects.jsonl#L132](../../exports/discovery/sql-wwi-dw-objects.jsonl#L132), [sql-wwi-dw-row_estimates.jsonl#L91](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L91), [sql-wwi-dw-objects.csv#L133](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L133).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-005. Questions: Q-005, Q-008.

## Fact.GL Posting

ID: sql-wwi-dw:table:fact.gl%20posting. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L223](../../exports/discovery/sql-wwi-dw-git.jsonl#L223), [sql-wwi-dw-objects.jsonl#L133](../../exports/discovery/sql-wwi-dw-objects.jsonl#L133), [sql-wwi-dw-row_estimates.jsonl#L92](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L92), [sql-wwi-dw-objects.csv#L134](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L134).
Resolved: depends_on → sql-wwi-dw:table:dimension.cost%20center; depends_on → sql-wwi-dw:table:dimension.date. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-073. Questions: Q-005, Q-008.

## Fact.Loyalty Points

ID: sql-wwi-dw:table:fact.loyalty%20points. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L224](../../exports/discovery/sql-wwi-dw-git.jsonl#L224), [sql-wwi-dw-objects.jsonl#L134](../../exports/discovery/sql-wwi-dw-objects.jsonl#L134), [sql-wwi-dw-row_estimates.jsonl#L93](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L93), [sql-wwi-dw-objects.csv#L135](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L135).
Resolved: depends_on → sql-wwi-dw:table:dimension.customer; depends_on → sql-wwi-dw:table:dimension.date; depends_on → sql-wwi-dw:table:dimension.loyalty%20tier. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-072. Questions: Q-005, Q-008.

## Fact.Monthly Ap Aging

ID: sql-wwi-dw:table:fact.monthly%20ap%20aging. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L226](../../exports/discovery/sql-wwi-dw-git.jsonl#L226), [sql-wwi-dw-objects.jsonl#L135](../../exports/discovery/sql-wwi-dw-objects.jsonl#L135), [sql-wwi-dw-row_estimates.jsonl#L94](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L94), [sql-wwi-dw-objects.csv#L136](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L136).
Resolved: depends_on → sql-wwi-dw:table:dimension.date; depends_on → sql-wwi-dw:table:dimension.supplier. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-066. Questions: Q-005, Q-008.

## Fact.Monthly Ar Aging

ID: sql-wwi-dw:table:fact.monthly%20ar%20aging. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L225](../../exports/discovery/sql-wwi-dw-git.jsonl#L225), [sql-wwi-dw-objects.jsonl#L136](../../exports/discovery/sql-wwi-dw-objects.jsonl#L136), [sql-wwi-dw-row_estimates.jsonl#L95](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L95), [sql-wwi-dw-objects.csv#L137](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L137).
Resolved: depends_on → sql-wwi-dw:table:dimension.customer; depends_on → sql-wwi-dw:table:dimension.date. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-066. Questions: Q-005, Q-008.

## Fact.Monthly Customer Balance

ID: sql-wwi-dw:table:fact.monthly%20customer%20balance. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L227](../../exports/discovery/sql-wwi-dw-git.jsonl#L227), [sql-wwi-dw-objects.jsonl#L137](../../exports/discovery/sql-wwi-dw-objects.jsonl#L137), [sql-wwi-dw-row_estimates.jsonl#L96](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L96), [sql-wwi-dw-objects.csv#L138](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L138).
Resolved: depends_on → sql-wwi-dw:table:dimension.customer; depends_on → sql-wwi-dw:table:dimension.date. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-066. Questions: Q-005, Q-008.

## Fact.Monthly Salesperson Performance

ID: sql-wwi-dw:table:fact.monthly%20salesperson%20performance. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L228](../../exports/discovery/sql-wwi-dw-git.jsonl#L228), [sql-wwi-dw-objects.jsonl#L138](../../exports/discovery/sql-wwi-dw-objects.jsonl#L138), [sql-wwi-dw-row_estimates.jsonl#L97](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L97), [sql-wwi-dw-objects.csv#L139](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L139).
Resolved: depends_on → sql-wwi-dw:table:dimension.date; depends_on → sql-wwi-dw:table:dimension.salesperson. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-066. Questions: Q-005, Q-008.

## Fact.Movement

ID: sql-wwi-dw:table:fact.movement. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L252](../../exports/discovery/sql-wwi-dw-git.jsonl#L252), [sql-wwi-dw-objects.jsonl#L139](../../exports/discovery/sql-wwi-dw-objects.jsonl#L139), [sql-wwi-dw-row_estimates.jsonl#L98](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L98), [sql-wwi-dw-objects.csv#L140](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L140).
Resolved: depends_on → sql-wwi-dw:table:dimension.customer; depends_on → sql-wwi-dw:table:dimension.date; depends_on → sql-wwi-dw:table:dimension.stock%20item; depends_on → sql-wwi-dw:table:dimension.supplier; depends_on → sql-wwi-dw:table:dimension.transaction%20type. Unresolved: 13 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-055. Questions: Q-005, Q-008.

## Fact.Order

ID: sql-wwi-dw:table:fact.order. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L253](../../exports/discovery/sql-wwi-dw-git.jsonl#L253), [sql-wwi-dw-objects.jsonl#L140](../../exports/discovery/sql-wwi-dw-objects.jsonl#L140), [sql-wwi-dw-row_estimates.jsonl#L99](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L99), [sql-wwi-dw-objects.csv#L141](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L141).
Resolved: depends_on → sql-wwi-dw:table:dimension.city; depends_on → sql-wwi-dw:table:dimension.customer; depends_on → sql-wwi-dw:table:dimension.date; depends_on → sql-wwi-dw:table:dimension.employee; depends_on → sql-wwi-dw:table:dimension.stock%20item. Unresolved: 21 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-055. Questions: Q-005, Q-008.

## Fact.Order Fulfilment

ID: sql-wwi-dw:table:fact.order%20fulfilment. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L229](../../exports/discovery/sql-wwi-dw-git.jsonl#L229), [sql-wwi-dw-objects.jsonl#L141](../../exports/discovery/sql-wwi-dw-objects.jsonl#L141), [sql-wwi-dw-row_estimates.jsonl#L100](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L100), [sql-wwi-dw-objects.csv#L142](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L142).
Resolved: depends_on → sql-wwi-dw:table:dimension.customer; depends_on → sql-wwi-dw:table:dimension.date; depends_on → sql-wwi-dw:table:dimension.stock%20item. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-089. Questions: Q-005, Q-008.

## Fact.Payment

ID: sql-wwi-dw:table:fact.payment. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L230](../../exports/discovery/sql-wwi-dw-git.jsonl#L230), [sql-wwi-dw-objects.jsonl#L142](../../exports/discovery/sql-wwi-dw-objects.jsonl#L142), [sql-wwi-dw-row_estimates.jsonl#L101](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L101), [sql-wwi-dw-objects.csv#L143](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L143).
Resolved: depends_on → sql-wwi-dw:table:dimension.customer; depends_on → sql-wwi-dw:table:dimension.date; depends_on → sql-wwi-dw:table:dimension.payment%20method. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-071. Questions: Q-005, Q-008.

## Fact.Procure To Pay

ID: sql-wwi-dw:table:fact.procure%20to%20pay. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L231](../../exports/discovery/sql-wwi-dw-git.jsonl#L231), [sql-wwi-dw-objects.jsonl#L143](../../exports/discovery/sql-wwi-dw-objects.jsonl#L143), [sql-wwi-dw-row_estimates.jsonl#L102](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L102), [sql-wwi-dw-objects.csv#L144](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L144).
Resolved: depends_on → sql-wwi-dw:table:dimension.date; depends_on → sql-wwi-dw:table:dimension.supplier. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-066. Questions: Q-005, Q-008.

## Fact.Promotion Eligibility

ID: sql-wwi-dw:table:fact.promotion%20eligibility. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L232](../../exports/discovery/sql-wwi-dw-git.jsonl#L232), [sql-wwi-dw-objects.jsonl#L144](../../exports/discovery/sql-wwi-dw-objects.jsonl#L144), [sql-wwi-dw-row_estimates.jsonl#L103](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L103), [sql-wwi-dw-objects.csv#L145](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L145).
Resolved: depends_on → sql-wwi-dw:table:dimension.customer; depends_on → sql-wwi-dw:table:dimension.date; depends_on → sql-wwi-dw:table:dimension.promotion. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-066. Questions: Q-005, Q-008.

## Fact.Purchase

ID: sql-wwi-dw:table:fact.purchase. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L254](../../exports/discovery/sql-wwi-dw-git.jsonl#L254), [sql-wwi-dw-objects.jsonl#L145](../../exports/discovery/sql-wwi-dw-objects.jsonl#L145), [sql-wwi-dw-row_estimates.jsonl#L104](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L104), [sql-wwi-dw-objects.csv#L146](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L146).
Resolved: depends_on → sql-wwi-dw:table:dimension.date; depends_on → sql-wwi-dw:table:dimension.stock%20item; depends_on → sql-wwi-dw:table:dimension.supplier. Unresolved: 13 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-055. Questions: Q-005, Q-008.

## Fact.Purchase Receipt

ID: sql-wwi-dw:table:fact.purchase%20receipt. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L233](../../exports/discovery/sql-wwi-dw-git.jsonl#L233), [sql-wwi-dw-objects.jsonl#L146](../../exports/discovery/sql-wwi-dw-objects.jsonl#L146), [sql-wwi-dw-row_estimates.jsonl#L105](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L105), [sql-wwi-dw-objects.csv#L147](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L147).
Resolved: depends_on → sql-wwi-dw:table:dimension.date; depends_on → sql-wwi-dw:table:dimension.stock%20item; depends_on → sql-wwi-dw:table:dimension.supplier. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-069. Questions: Q-005, Q-008.

## Fact.Return

ID: sql-wwi-dw:table:fact.return. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L234](../../exports/discovery/sql-wwi-dw-git.jsonl#L234), [sql-wwi-dw-objects.jsonl#L147](../../exports/discovery/sql-wwi-dw-objects.jsonl#L147), [sql-wwi-dw-row_estimates.jsonl#L106](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L106), [sql-wwi-dw-objects.csv#L148](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L148).
Resolved: depends_on → sql-wwi-dw:table:dimension.customer; depends_on → sql-wwi-dw:table:dimension.date; depends_on → sql-wwi-dw:table:dimension.return%20reason; depends_on → sql-wwi-dw:table:dimension.stock%20item. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-075. Questions: Q-005, Q-008.

## Fact.Sale

ID: sql-wwi-dw:table:fact.sale. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: devin_dev.e1_wwi_pass1_s02.sale.
Evidence: [sql-wwi-dw-git.jsonl#L255](../../exports/discovery/sql-wwi-dw-git.jsonl#L255), [sql-wwi-dw-objects.jsonl#L148](../../exports/discovery/sql-wwi-dw-objects.jsonl#L148), [sql-wwi-dw-row_estimates.jsonl#L107](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L107), [sql-wwi-dw-objects.csv#L149](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L149).
Resolved: depends_on → sql-wwi-dw:table:dimension.city; depends_on → sql-wwi-dw:table:dimension.customer; depends_on → sql-wwi-dw:table:dimension.date; depends_on → sql-wwi-dw:table:dimension.employee; depends_on → sql-wwi-dw:table:dimension.stock%20item. Unresolved: 23 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-002, WP-055. Questions: Q-002, Q-004, Q-005, Q-008. [Verification](../../evidence/samples/results.md#wp-002): not_run.

## Fact.Sales Margin

ID: sql-wwi-dw:table:fact.sales%20margin. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L235](../../exports/discovery/sql-wwi-dw-git.jsonl#L235), [sql-wwi-dw-objects.jsonl#L149](../../exports/discovery/sql-wwi-dw-objects.jsonl#L149), [sql-wwi-dw-row_estimates.jsonl#L108](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L108), [sql-wwi-dw-objects.csv#L150](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L150).
Resolved: depends_on → sql-wwi-dw:table:dimension.customer; depends_on → sql-wwi-dw:table:dimension.date; depends_on → sql-wwi-dw:table:dimension.stock%20item. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-066. Questions: Q-005, Q-008.

## Fact.Salesperson Territory Coverage

ID: sql-wwi-dw:table:fact.salesperson%20territory%20coverage. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L236](../../exports/discovery/sql-wwi-dw-git.jsonl#L236), [sql-wwi-dw-objects.jsonl#L150](../../exports/discovery/sql-wwi-dw-objects.jsonl#L150), [sql-wwi-dw-row_estimates.jsonl#L109](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L109), [sql-wwi-dw-objects.csv#L151](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L151).
Resolved: depends_on → sql-wwi-dw:table:dimension.date; depends_on → sql-wwi-dw:table:dimension.sales%20territory; depends_on → sql-wwi-dw:table:dimension.salesperson. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-066. Questions: Q-005, Q-008.

## Fact.Shipment

ID: sql-wwi-dw:table:fact.shipment. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L237](../../exports/discovery/sql-wwi-dw-git.jsonl#L237), [sql-wwi-dw-objects.jsonl#L151](../../exports/discovery/sql-wwi-dw-objects.jsonl#L151), [sql-wwi-dw-row_estimates.jsonl#L110](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L110), [sql-wwi-dw-objects.csv#L152](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L152).
Resolved: depends_on → sql-wwi-dw:table:dimension.carrier; depends_on → sql-wwi-dw:table:dimension.customer; depends_on → sql-wwi-dw:table:dimension.date. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-070. Questions: Q-005, Q-008.

## Fact.Stock Holding

ID: sql-wwi-dw:table:fact.stock%20holding. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L256](../../exports/discovery/sql-wwi-dw-git.jsonl#L256), [sql-wwi-dw-objects.jsonl#L152](../../exports/discovery/sql-wwi-dw-objects.jsonl#L152), [sql-wwi-dw-row_estimates.jsonl#L111](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L111), [sql-wwi-dw-objects.csv#L153](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L153).
Resolved: depends_on → sql-wwi-dw:table:dimension.stock%20item; reads → sql-wwi-dw:table:dimension.stock%20item. Unresolved: 11 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-055. Questions: Q-005, Q-008.

## Fact.Supplier Payment

ID: sql-wwi-dw:table:fact.supplier%20payment. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L239](../../exports/discovery/sql-wwi-dw-git.jsonl#L239), [sql-wwi-dw-objects.jsonl#L153](../../exports/discovery/sql-wwi-dw-objects.jsonl#L153), [sql-wwi-dw-row_estimates.jsonl#L112](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L112), [sql-wwi-dw-objects.csv#L154](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L154).
Resolved: depends_on → sql-wwi-dw:table:dimension.date; depends_on → sql-wwi-dw:table:dimension.payment%20method; depends_on → sql-wwi-dw:table:dimension.supplier. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-068. Questions: Q-005, Q-008.

## Fact.Supplier Transaction

ID: sql-wwi-dw:table:fact.supplier%20transaction. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L238](../../exports/discovery/sql-wwi-dw-git.jsonl#L238), [sql-wwi-dw-objects.jsonl#L154](../../exports/discovery/sql-wwi-dw-objects.jsonl#L154), [sql-wwi-dw-row_estimates.jsonl#L113](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L113), [sql-wwi-dw-objects.csv#L155](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L155).
Resolved: depends_on → sql-wwi-dw:table:dimension.date; depends_on → sql-wwi-dw:table:dimension.supplier; depends_on → sql-wwi-dw:table:dimension.transaction%20type. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-066. Questions: Q-005, Q-008.

## Fact.Transaction

ID: sql-wwi-dw:table:fact.transaction. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L257](../../exports/discovery/sql-wwi-dw-git.jsonl#L257), [sql-wwi-dw-objects.jsonl#L155](../../exports/discovery/sql-wwi-dw-objects.jsonl#L155), [sql-wwi-dw-row_estimates.jsonl#L114](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L114), [sql-wwi-dw-objects.csv#L156](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L156).
Resolved: depends_on → sql-wwi-dw:table:dimension.customer; depends_on → sql-wwi-dw:table:dimension.date; depends_on → sql-wwi-dw:table:dimension.payment%20method; depends_on → sql-wwi-dw:table:dimension.supplier; depends_on → sql-wwi-dw:table:dimension.transaction%20type. Unresolved: 20 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-055. Questions: Q-005, Q-008.

## Fact.Web Session

ID: sql-wwi-dw:table:fact.web%20session. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L240](../../exports/discovery/sql-wwi-dw-git.jsonl#L240), [sql-wwi-dw-objects.jsonl#L156](../../exports/discovery/sql-wwi-dw-objects.jsonl#L156), [sql-wwi-dw-row_estimates.jsonl#L115](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L115), [sql-wwi-dw-objects.csv#L157](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L157).
Resolved: depends_on → sql-wwi-dw:table:dimension.customer; depends_on → sql-wwi-dw:table:dimension.date. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-067. Questions: Q-005, Q-008.

## Integration.City_Staging

ID: sql-wwi-dw:table:integration.city_staging. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L275](../../exports/discovery/sql-wwi-dw-git.jsonl#L275), [sql-wwi-dw-objects.jsonl#L157](../../exports/discovery/sql-wwi-dw-objects.jsonl#L157), [sql-wwi-dw-row_estimates.jsonl#L116](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L116), [sql-wwi-dw-objects.csv#L158](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L158).
Resolved: none. Unresolved: 15 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-010. Questions: Q-005, Q-008.

## Integration.Customer_Staging

ID: sql-wwi-dw:table:integration.customer_staging. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L276](../../exports/discovery/sql-wwi-dw-git.jsonl#L276), [sql-wwi-dw-objects.jsonl#L158](../../exports/discovery/sql-wwi-dw-objects.jsonl#L158), [sql-wwi-dw-row_estimates.jsonl#L117](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L117), [sql-wwi-dw-objects.csv#L159](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L159).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-010. Questions: Q-005, Q-008.

## Integration.DimensionKeyRegistry

ID: sql-wwi-dw:table:integration.dimensionkeyregistry. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L168](../../exports/discovery/sql-wwi-dw-git.jsonl#L168), [sql-wwi-dw-objects.jsonl#L159](../../exports/discovery/sql-wwi-dw-objects.jsonl#L159), [sql-wwi-dw-row_estimates.jsonl#L118](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L118), [sql-wwi-dw-objects.csv#L160](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L160).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-020. Questions: Q-005, Q-008.

## Integration.DimensionLoadAudit

ID: sql-wwi-dw:table:integration.dimensionloadaudit. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L169](../../exports/discovery/sql-wwi-dw-git.jsonl#L169), [sql-wwi-dw-objects.jsonl#L160](../../exports/discovery/sql-wwi-dw-objects.jsonl#L160), [sql-wwi-dw-row_estimates.jsonl#L119](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L119), [sql-wwi-dw-objects.csv#L161](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L161).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-066. Questions: Q-005, Q-008.

## Integration.Employee_Staging

ID: sql-wwi-dw:table:integration.employee_staging. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L278](../../exports/discovery/sql-wwi-dw-git.jsonl#L278), [sql-wwi-dw-objects.jsonl#L161](../../exports/discovery/sql-wwi-dw-objects.jsonl#L161), [sql-wwi-dw-row_estimates.jsonl#L120](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L120), [sql-wwi-dw-objects.csv#L162](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L162).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-009. Questions: Q-005, Q-008.

## Integration.ETL Cutoff

ID: sql-wwi-dw:table:integration.etl%20cutoff. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L277](../../exports/discovery/sql-wwi-dw-git.jsonl#L277), [sql-wwi-dw-objects.jsonl#L162](../../exports/discovery/sql-wwi-dw-objects.jsonl#L162), [sql-wwi-dw-row_estimates.jsonl#L121](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L121), [sql-wwi-dw-objects.csv#L163](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L163).
Resolved: none. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-055. Questions: Q-005, Q-008.

## Integration.InferredMemberQueue

ID: sql-wwi-dw:table:integration.inferredmemberqueue. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L170](../../exports/discovery/sql-wwi-dw-git.jsonl#L170), [sql-wwi-dw-objects.jsonl#L166](../../exports/discovery/sql-wwi-dw-objects.jsonl#L166), [sql-wwi-dw-row_estimates.jsonl#L122](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L122), [sql-wwi-dw-objects.csv#L167](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L167).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-055. Questions: Q-005, Q-008.

## Integration.Lineage

ID: sql-wwi-dw:table:integration.lineage. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L279](../../exports/discovery/sql-wwi-dw-git.jsonl#L279), [sql-wwi-dw-objects.jsonl#L167](../../exports/discovery/sql-wwi-dw-objects.jsonl#L167), [sql-wwi-dw-row_estimates.jsonl#L123](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L123), [sql-wwi-dw-objects.csv#L168](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L168).
Resolved: none. Unresolved: 7 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-055. Questions: Q-005, Q-008.

## Integration.Movement_Staging

ID: sql-wwi-dw:table:integration.movement_staging. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L280](../../exports/discovery/sql-wwi-dw-git.jsonl#L280), [sql-wwi-dw-objects.jsonl#L181](../../exports/discovery/sql-wwi-dw-objects.jsonl#L181), [sql-wwi-dw-row_estimates.jsonl#L124](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L124), [sql-wwi-dw-objects.csv#L182](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L182).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-009. Questions: Q-005, Q-008.

## Integration.Order_Staging

ID: sql-wwi-dw:table:integration.order_staging. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L281](../../exports/discovery/sql-wwi-dw-git.jsonl#L281), [sql-wwi-dw-objects.jsonl#L182](../../exports/discovery/sql-wwi-dw-objects.jsonl#L182), [sql-wwi-dw-row_estimates.jsonl#L125](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L125), [sql-wwi-dw-objects.csv#L183](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L183).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-009. Questions: Q-005, Q-008.

## Integration.PaymentMethod_Staging

ID: sql-wwi-dw:table:integration.paymentmethod_staging. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L282](../../exports/discovery/sql-wwi-dw-git.jsonl#L282), [sql-wwi-dw-objects.jsonl#L183](../../exports/discovery/sql-wwi-dw-objects.jsonl#L183), [sql-wwi-dw-row_estimates.jsonl#L126](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L126), [sql-wwi-dw-objects.csv#L184](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L184).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-009. Questions: Q-005, Q-008.

## Integration.Purchase_Staging

ID: sql-wwi-dw:table:integration.purchase_staging. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L283](../../exports/discovery/sql-wwi-dw-git.jsonl#L283), [sql-wwi-dw-objects.jsonl#L185](../../exports/discovery/sql-wwi-dw-objects.jsonl#L185), [sql-wwi-dw-row_estimates.jsonl#L127](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L127), [sql-wwi-dw-objects.csv#L186](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L186).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-009. Questions: Q-005, Q-008.

## Integration.Sale_Staging

ID: sql-wwi-dw:table:integration.sale_staging. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L284](../../exports/discovery/sql-wwi-dw-git.jsonl#L284), [sql-wwi-dw-objects.jsonl#L186](../../exports/discovery/sql-wwi-dw-objects.jsonl#L186), [sql-wwi-dw-row_estimates.jsonl#L128](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L128), [sql-wwi-dw-objects.csv#L187](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L187).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-008. Questions: Q-005, Q-008.

## Integration.StockHolding_Staging

ID: sql-wwi-dw:table:integration.stockholding_staging. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L285](../../exports/discovery/sql-wwi-dw-git.jsonl#L285), [sql-wwi-dw-objects.jsonl#L187](../../exports/discovery/sql-wwi-dw-objects.jsonl#L187), [sql-wwi-dw-row_estimates.jsonl#L129](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L129), [sql-wwi-dw-objects.csv#L188](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L188).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-009. Questions: Q-005, Q-008.

## Integration.StockItem_Staging

ID: sql-wwi-dw:table:integration.stockitem_staging. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L286](../../exports/discovery/sql-wwi-dw-git.jsonl#L286), [sql-wwi-dw-objects.jsonl#L188](../../exports/discovery/sql-wwi-dw-objects.jsonl#L188), [sql-wwi-dw-row_estimates.jsonl#L130](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L130), [sql-wwi-dw-objects.csv#L189](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L189).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-009. Questions: Q-005, Q-008.

## Integration.Supplier_Staging

ID: sql-wwi-dw:table:integration.supplier_staging. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L287](../../exports/discovery/sql-wwi-dw-git.jsonl#L287), [sql-wwi-dw-objects.jsonl#L189](../../exports/discovery/sql-wwi-dw-objects.jsonl#L189), [sql-wwi-dw-row_estimates.jsonl#L131](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L131), [sql-wwi-dw-objects.csv#L190](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L190).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-009. Questions: Q-005, Q-008.

## Integration.Transaction_Staging

ID: sql-wwi-dw:table:integration.transaction_staging. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L289](../../exports/discovery/sql-wwi-dw-git.jsonl#L289), [sql-wwi-dw-objects.jsonl#L190](../../exports/discovery/sql-wwi-dw-objects.jsonl#L190), [sql-wwi-dw-row_estimates.jsonl#L132](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L132), [sql-wwi-dw-objects.csv#L191](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L191).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-009. Questions: Q-005, Q-008.

## Integration.TransactionType_Staging

ID: sql-wwi-dw:table:integration.transactiontype_staging. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-dw-git.jsonl#L288](../../exports/discovery/sql-wwi-dw-git.jsonl#L288), [sql-wwi-dw-objects.jsonl#L191](../../exports/discovery/sql-wwi-dw-objects.jsonl#L191), [sql-wwi-dw-row_estimates.jsonl#L133](../../exports/discovery/sql-wwi-dw-row_estimates.jsonl#L133), [sql-wwi-dw-objects.csv#L192](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L192).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-009. Questions: Q-005, Q-008.

## Dimension.vw_DeliveryDate

ID: sql-wwi-dw:view:dimension.vw_deliverydate. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-dw-git.jsonl#L175](../../exports/discovery/sql-wwi-dw-git.jsonl#L175), [sql-wwi-dw-objects.jsonl#L55](../../exports/discovery/sql-wwi-dw-objects.jsonl#L55), [sql-wwi-dw-objects.csv#L56](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L56).
Resolved: reads → sql-wwi-dw:table:dimension.date. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-051. Questions: Q-005, Q-008.

## Dimension.vw_DueDate

ID: sql-wwi-dw:view:dimension.vw_duedate. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-dw-git.jsonl#L173](../../exports/discovery/sql-wwi-dw-git.jsonl#L173), [sql-wwi-dw-objects.jsonl#L56](../../exports/discovery/sql-wwi-dw-objects.jsonl#L56), [sql-wwi-dw-objects.csv#L57](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L57).
Resolved: reads → sql-wwi-dw:table:dimension.date. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-051. Questions: Q-005, Q-008.

## Dimension.vw_InvoiceDate

ID: sql-wwi-dw:view:dimension.vw_invoicedate. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-dw-git.jsonl#L172](../../exports/discovery/sql-wwi-dw-git.jsonl#L172), [sql-wwi-dw-objects.jsonl#L57](../../exports/discovery/sql-wwi-dw-objects.jsonl#L57), [sql-wwi-dw-objects.csv#L58](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L58).
Resolved: reads → sql-wwi-dw:table:dimension.date. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-051. Questions: Q-005, Q-008.

## Dimension.vw_OrderDate

ID: sql-wwi-dw:view:dimension.vw_orderdate. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-dw-git.jsonl#L171](../../exports/discovery/sql-wwi-dw-git.jsonl#L171), [sql-wwi-dw-objects.jsonl#L58](../../exports/discovery/sql-wwi-dw-objects.jsonl#L58), [sql-wwi-dw-objects.csv#L59](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L59).
Resolved: reads → sql-wwi-dw:table:dimension.date. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-051. Questions: Q-005, Q-008.

## Dimension.vw_OrderTime

ID: sql-wwi-dw:view:dimension.vw_ordertime. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-dw-git.jsonl#L178](../../exports/discovery/sql-wwi-dw-git.jsonl#L178), [sql-wwi-dw-objects.jsonl#L59](../../exports/discovery/sql-wwi-dw-objects.jsonl#L59), [sql-wwi-dw-objects.csv#L60](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L60).
Resolved: reads → sql-wwi-dw:table:dimension.time. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-032. Questions: Q-005, Q-008.

## Dimension.vw_PaymentDate

ID: sql-wwi-dw:view:dimension.vw_paymentdate. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-dw-git.jsonl#L176](../../exports/discovery/sql-wwi-dw-git.jsonl#L176), [sql-wwi-dw-objects.jsonl#L60](../../exports/discovery/sql-wwi-dw-objects.jsonl#L60), [sql-wwi-dw-objects.csv#L61](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L61).
Resolved: reads → sql-wwi-dw:table:dimension.date. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-051. Questions: Q-005, Q-008.

## Dimension.vw_ReceivedDate

ID: sql-wwi-dw:view:dimension.vw_receiveddate. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-dw-git.jsonl#L177](../../exports/discovery/sql-wwi-dw-git.jsonl#L177), [sql-wwi-dw-objects.jsonl#L61](../../exports/discovery/sql-wwi-dw-objects.jsonl#L61), [sql-wwi-dw-objects.csv#L62](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L62).
Resolved: reads → sql-wwi-dw:table:dimension.date. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-051. Questions: Q-005, Q-008.

## Dimension.vw_ShipDate

ID: sql-wwi-dw:view:dimension.vw_shipdate. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-dw-git.jsonl#L174](../../exports/discovery/sql-wwi-dw-git.jsonl#L174), [sql-wwi-dw-objects.jsonl#L62](../../exports/discovery/sql-wwi-dw-objects.jsonl#L62), [sql-wwi-dw-objects.csv#L63](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L63).
Resolved: reads → sql-wwi-dw:table:dimension.date. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-051. Questions: Q-005, Q-008.

## Dimension.vw_ShipTime

ID: sql-wwi-dw:view:dimension.vw_shiptime. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-dw-git.jsonl#L179](../../exports/discovery/sql-wwi-dw-git.jsonl#L179), [sql-wwi-dw-objects.jsonl#L63](../../exports/discovery/sql-wwi-dw-objects.jsonl#L63), [sql-wwi-dw-objects.csv#L64](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L64).
Resolved: reads → sql-wwi-dw:table:dimension.time. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-032. Questions: Q-005, Q-008.

## etl.vw_BatchStatus

ID: sql-wwi-dw:view:etl.vw_batchstatus. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-dw-git.jsonl#L56](../../exports/discovery/sql-wwi-dw-git.jsonl#L56), [sql-wwi-dw-objects.jsonl#L119](../../exports/discovery/sql-wwi-dw-objects.jsonl#L119), [sql-wwi-dw-objects.csv#L120](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L120).
Resolved: reads → sql-wwi-dw:table:etl.batch; reads → sql-wwi-dw:table:etl.packageexecution; reads → sql-wwi-dw:view:etl.vw_packageexecutionhistory. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-118. Questions: Q-005, Q-008.

## etl.vw_PackageExecutionHistory

ID: sql-wwi-dw:view:etl.vw_packageexecutionhistory. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-dw-git.jsonl#L57](../../exports/discovery/sql-wwi-dw-git.jsonl#L57), [sql-wwi-dw-objects.jsonl#L120](../../exports/discovery/sql-wwi-dw-objects.jsonl#L120), [sql-wwi-dw-objects.csv#L121](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L121).
Resolved: reads → sql-wwi-dw:table:etl.batch; reads → sql-wwi-dw:table:etl.packageexecution; reads → sql-wwi-dw:view:etl.vw_slowpackages. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-109. Questions: Q-005, Q-008.

## etl.vw_RecentErrors

ID: sql-wwi-dw:view:etl.vw_recenterrors. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-dw-git.jsonl#L62](../../exports/discovery/sql-wwi-dw-git.jsonl#L62), [sql-wwi-dw-objects.jsonl#L121](../../exports/discovery/sql-wwi-dw-objects.jsonl#L121), [sql-wwi-dw-objects.csv#L122](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L122).
Resolved: reads → sql-wwi-dw:table:etl.errorlog; reads → sql-wwi-dw:table:etl.packageexecution. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-066. Questions: Q-005, Q-008.

## etl.vw_RejectSummary

ID: sql-wwi-dw:view:etl.vw_rejectsummary. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-dw-git.jsonl#L60](../../exports/discovery/sql-wwi-dw-git.jsonl#L60), [sql-wwi-dw-objects.jsonl#L122](../../exports/discovery/sql-wwi-dw-objects.jsonl#L122), [sql-wwi-dw-objects.csv#L123](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L123).
Resolved: reads → sql-wwi-dw:table:etl.rejectedrecord; reads → sql-wwi-dw:view:etl.vw_watermarkstatus. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-096. Questions: Q-005, Q-008.

## etl.vw_RowCountReconciliation

ID: sql-wwi-dw:view:etl.vw_rowcountreconciliation. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-dw-git.jsonl#L59](../../exports/discovery/sql-wwi-dw-git.jsonl#L59), [sql-wwi-dw-objects.jsonl#L123](../../exports/discovery/sql-wwi-dw-objects.jsonl#L123), [sql-wwi-dw-objects.csv#L124](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L124).
Resolved: reads → sql-wwi-dw:table:etl.batch; reads → sql-wwi-dw:table:etl.packageexecution; reads → sql-wwi-dw:table:etl.reconciliationexemption; reads → sql-wwi-dw:table:etl.rowcountaudit; reads → sql-wwi-dw:view:etl.vw_rejectsummary. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-102. Questions: Q-005, Q-008.

## etl.vw_SlowPackages

ID: sql-wwi-dw:view:etl.vw_slowpackages. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-dw-git.jsonl#L58](../../exports/discovery/sql-wwi-dw-git.jsonl#L58), [sql-wwi-dw-objects.jsonl#L124](../../exports/discovery/sql-wwi-dw-objects.jsonl#L124), [sql-wwi-dw-objects.csv#L125](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L125).
Resolved: reads → sql-wwi-dw:view:etl.vw_packageexecutionhistory; reads → sql-wwi-dw:view:etl.vw_rowcountreconciliation. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-109. Questions: Q-005, Q-008.

## etl.vw_WatermarkStatus

ID: sql-wwi-dw:view:etl.vw_watermarkstatus. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-dw-git.jsonl#L61](../../exports/discovery/sql-wwi-dw-git.jsonl#L61), [sql-wwi-dw-objects.jsonl#L125](../../exports/discovery/sql-wwi-dw-objects.jsonl#L125), [sql-wwi-dw-objects.csv#L126](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L126).
Resolved: reads → sql-wwi-dw:table:etl.sourcesystem; reads → sql-wwi-dw:table:etl.watermark; reads → sql-wwi-dw:view:etl.vw_recenterrors. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-082. Questions: Q-005, Q-008.

## Report.vw_ApAgingCurrent

ID: sql-wwi-dw:view:report.vw_apagingcurrent. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-dw-git.jsonl#L140](../../exports/discovery/sql-wwi-dw-git.jsonl#L140), [sql-wwi-dw-objects.jsonl#L263](../../exports/discovery/sql-wwi-dw-objects.jsonl#L263), [sql-wwi-dw-objects.csv#L264](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L264).
Resolved: reads → sql-wwi-dw:table:dimension.supplier; reads → sql-wwi-dw:table:fact.monthly%20ap%20aging. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-082. Questions: Q-005, Q-008.

## Report.vw_Customer360

ID: sql-wwi-dw:view:report.vw_customer360. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-dw-git.jsonl#L141](../../exports/discovery/sql-wwi-dw-git.jsonl#L141), [sql-wwi-dw-objects.jsonl#L264](../../exports/discovery/sql-wwi-dw-objects.jsonl#L264), [sql-wwi-dw-objects.csv#L265](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L265).
Resolved: reads → sql-wwi-dw:table:aggregate.customer%20360; reads → sql-wwi-dw:table:aggregate.customer%20rolling%2012%20month; reads → sql-wwi-dw:table:dimension.customer%20segment; reads → sql-wwi-dw:table:dimension.loyalty%20tier. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-102. Questions: Q-005, Q-008.

## Report.vw_CustomerChurnRisk

ID: sql-wwi-dw:view:report.vw_customerchurnrisk. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-dw-git.jsonl#L142](../../exports/discovery/sql-wwi-dw-git.jsonl#L142), [sql-wwi-dw-objects.jsonl#L265](../../exports/discovery/sql-wwi-dw-objects.jsonl#L265), [sql-wwi-dw-objects.csv#L266](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L266).
Resolved: reads → sql-wwi-dw:table:aggregate.customer%20360; reads → sql-wwi-dw:table:aggregate.customer%20rolling%2012%20month. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-102. Questions: Q-005, Q-008.

## Report.vw_DailySalesTrend

ID: sql-wwi-dw:view:report.vw_dailysalestrend. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-dw-git.jsonl#L143](../../exports/discovery/sql-wwi-dw-git.jsonl#L143), [sql-wwi-dw-objects.jsonl#L266](../../exports/discovery/sql-wwi-dw-objects.jsonl#L266), [sql-wwi-dw-objects.csv#L267](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L267).
Resolved: reads → sql-wwi-dw:table:aggregate.daily%20sales%20summary; reads → sql-wwi-dw:table:dimension.sales%20channel; reads → sql-wwi-dw:table:dimension.sales%20territory. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-096. Questions: Q-005, Q-008.

## Report.vw_FinanceCloseStatus

ID: sql-wwi-dw:view:report.vw_financeclosestatus. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-dw-git.jsonl#L144](../../exports/discovery/sql-wwi-dw-git.jsonl#L144), [sql-wwi-dw-objects.jsonl#L267](../../exports/discovery/sql-wwi-dw-objects.jsonl#L267), [sql-wwi-dw-objects.csv#L268](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L268).
Resolved: reads → sql-wwi-dw:table:aggregate.finance%20close%20summary. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-096. Questions: Q-005, Q-008.

## Report.vw_InventoryHealthCurrent

ID: sql-wwi-dw:view:report.vw_inventoryhealthcurrent. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-dw-git.jsonl#L145](../../exports/discovery/sql-wwi-dw-git.jsonl#L145), [sql-wwi-dw-objects.jsonl#L268](../../exports/discovery/sql-wwi-dw-objects.jsonl#L268), [sql-wwi-dw-objects.csv#L269](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L269).
Resolved: reads → sql-wwi-dw:table:aggregate.daily%20inventory%20health; reads → sql-wwi-dw:table:dimension.product%20category; reads → sql-wwi-dw:table:dimension.warehouse%20site. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-102. Questions: Q-005, Q-008.

## Report.vw_LoyaltyProgramSummary

ID: sql-wwi-dw:view:report.vw_loyaltyprogramsummary. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-dw-git.jsonl#L146](../../exports/discovery/sql-wwi-dw-git.jsonl#L146), [sql-wwi-dw-objects.jsonl#L269](../../exports/discovery/sql-wwi-dw-objects.jsonl#L269), [sql-wwi-dw-objects.csv#L270](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L270).
Resolved: reads → sql-wwi-dw:table:dimension.loyalty%20tier; reads → sql-wwi-dw:table:fact.loyalty%20points. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-082. Questions: Q-005, Q-008.

## Report.vw_MarginByProductCategory

ID: sql-wwi-dw:view:report.vw_marginbyproductcategory. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-dw-git.jsonl#L147](../../exports/discovery/sql-wwi-dw-git.jsonl#L147), [sql-wwi-dw-objects.jsonl#L270](../../exports/discovery/sql-wwi-dw-objects.jsonl#L270), [sql-wwi-dw-objects.csv#L271](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L271).
Resolved: reads → sql-wwi-dw:table:aggregate.monthly%20margin%20analysis; reads → sql-wwi-dw:table:dimension.product%20category; reads → sql-wwi-dw:table:dimension.sales%20territory. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-096. Questions: Q-005, Q-008.

## Report.vw_OrderToCashCycle

ID: sql-wwi-dw:view:report.vw_ordertocashcycle. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-dw-git.jsonl#L148](../../exports/discovery/sql-wwi-dw-git.jsonl#L148), [sql-wwi-dw-objects.jsonl#L271](../../exports/discovery/sql-wwi-dw-objects.jsonl#L271), [sql-wwi-dw-objects.csv#L272](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L272).
Resolved: reads → sql-wwi-dw:table:dimension.customer; reads → sql-wwi-dw:table:dimension.sales%20territory; reads → sql-wwi-dw:table:dimension.warehouse%20site; reads → sql-wwi-dw:table:fact.order%20fulfilment. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-096. Questions: Q-005, Q-008.

## Report.vw_PromotionRoi

ID: sql-wwi-dw:view:report.vw_promotionroi. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-dw-git.jsonl#L149](../../exports/discovery/sql-wwi-dw-git.jsonl#L149), [sql-wwi-dw-objects.jsonl#L272](../../exports/discovery/sql-wwi-dw-objects.jsonl#L272), [sql-wwi-dw-objects.csv#L273](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L273).
Resolved: reads → sql-wwi-dw:table:aggregate.promotion%20effectiveness; reads → sql-wwi-dw:table:dimension.product%20category; reads → sql-wwi-dw:table:dimension.promotion; reads → sql-wwi-dw:table:dimension.sales%20channel. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-102. Questions: Q-005, Q-008.

## Report.vw_ReturnsRateByCategory

ID: sql-wwi-dw:view:report.vw_returnsratebycategory. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-dw-git.jsonl#L150](../../exports/discovery/sql-wwi-dw-git.jsonl#L150), [sql-wwi-dw-objects.jsonl#L273](../../exports/discovery/sql-wwi-dw-objects.jsonl#L273), [sql-wwi-dw-objects.csv#L274](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L274).
Resolved: reads → sql-wwi-dw:table:aggregate.product%20performance; reads → sql-wwi-dw:table:dimension.product%20category; reads → sql-wwi-dw:table:dimension.stock%20item; reads → sql-wwi-dw:table:fact.return. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-096. Questions: Q-005, Q-008.

## Report.vw_SalesByCustomerMonth

ID: sql-wwi-dw:view:report.vw_salesbycustomermonth. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-dw-git.jsonl#L151](../../exports/discovery/sql-wwi-dw-git.jsonl#L151), [sql-wwi-dw-objects.jsonl#L274](../../exports/discovery/sql-wwi-dw-objects.jsonl#L274), [sql-wwi-dw-objects.csv#L275](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L275).
Resolved: reads → sql-wwi-dw:table:aggregate.monthly%20sales%20summary; reads → sql-wwi-dw:table:dimension.customer. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-102. Questions: Q-005, Q-008.

## Report.vw_SalesByProductMonth

ID: sql-wwi-dw:view:report.vw_salesbyproductmonth. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-dw-git.jsonl#L152](../../exports/discovery/sql-wwi-dw-git.jsonl#L152), [sql-wwi-dw-objects.jsonl#L275](../../exports/discovery/sql-wwi-dw-objects.jsonl#L275), [sql-wwi-dw-objects.csv#L276](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L276).
Resolved: reads → sql-wwi-dw:table:aggregate.product%20performance; reads → sql-wwi-dw:table:dimension.product%20category; reads → sql-wwi-dw:table:dimension.stock%20item. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-096. Questions: Q-005, Q-008.

## Report.vw_SalesByTerritoryMonth

ID: sql-wwi-dw:view:report.vw_salesbyterritorymonth. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-dw-git.jsonl#L153](../../exports/discovery/sql-wwi-dw-git.jsonl#L153), [sql-wwi-dw-objects.jsonl#L276](../../exports/discovery/sql-wwi-dw-objects.jsonl#L276), [sql-wwi-dw-objects.csv#L277](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L277).
Resolved: reads → sql-wwi-dw:table:aggregate.regional%20sales%20performance; reads → sql-wwi-dw:table:dimension.sales%20channel; reads → sql-wwi-dw:table:dimension.sales%20territory. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-051. Questions: Q-005, Q-008.

## Report.vw_SupplierOnTimeDelivery

ID: sql-wwi-dw:view:report.vw_supplierontimedelivery. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-dw-git.jsonl#L154](../../exports/discovery/sql-wwi-dw-git.jsonl#L154), [sql-wwi-dw-objects.jsonl#L277](../../exports/discovery/sql-wwi-dw-objects.jsonl#L277), [sql-wwi-dw-objects.csv#L278](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L278).
Resolved: reads → sql-wwi-dw:table:dimension.supplier; reads → sql-wwi-dw:table:fact.purchase%20receipt. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-082. Questions: Q-005, Q-008.

## Report.vw_SupplierSpendYtd

ID: sql-wwi-dw:view:report.vw_supplierspendytd. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-dw-git.jsonl#L155](../../exports/discovery/sql-wwi-dw-git.jsonl#L155), [sql-wwi-dw-objects.jsonl#L278](../../exports/discovery/sql-wwi-dw-objects.jsonl#L278), [sql-wwi-dw-objects.csv#L279](../../exports/prod-pack/accepted/observed/sql-wwi-dw-objects.csv#L279).
Resolved: reads → sql-wwi-dw:table:aggregate.supplier%20performance; reads → sql-wwi-dw:table:dimension.supplier. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-096. Questions: Q-005, Q-008.
