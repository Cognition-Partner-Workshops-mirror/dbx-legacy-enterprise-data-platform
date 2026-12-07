# Domain appendix: sql-wwi-staging

Run e1-wwi-pass1 · legacy input 137c0c044ae9f19e3e29f16dabe02a7a863d2fce

Records: 265. Owner role: technical owner. Scope, runtime evidence and unresolved relationships vary by asset.

## etl.ufn_GetConfigurationValue

ID: sql-wwi-staging:function:etl.ufn_getconfigurationvalue. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_function.
Evidence: [sql-wwi-staging-git.jsonl#L39](../../exports/discovery/sql-wwi-staging-git.jsonl#L39), [sql-wwi-staging-objects.jsonl#L50](../../exports/discovery/sql-wwi-staging-objects.jsonl#L50), [sql-wwi-staging-objects.csv#L51](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L51).
Resolved: reads → sql-wwi-staging:table:etl.configuration. Unresolved: 4 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-040. Questions: Q-005, Q-008.

## stg.ufn_CleanString

ID: sql-wwi-staging:function:stg.ufn_cleanstring. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_function.
Evidence: [sql-wwi-staging-git.jsonl#L81](../../exports/discovery/sql-wwi-staging-git.jsonl#L81), [sql-wwi-staging-objects.jsonl#L194](../../exports/discovery/sql-wwi-staging-objects.jsonl#L194), [sql-wwi-staging-objects.csv#L195](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L195).
Resolved: none. Unresolved: 9 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-031. Questions: Q-005, Q-008.

## stg.ufn_SafeDate

ID: sql-wwi-staging:function:stg.ufn_safedate. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_function.
Evidence: [sql-wwi-staging-git.jsonl#L83](../../exports/discovery/sql-wwi-staging-git.jsonl#L83), [sql-wwi-staging-objects.jsonl#L195](../../exports/discovery/sql-wwi-staging-objects.jsonl#L195), [sql-wwi-staging-objects.csv#L196](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L196).
Resolved: none. Unresolved: 13 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-031. Questions: Q-005, Q-008.

## stg.ufn_SafeDecimal

ID: sql-wwi-staging:function:stg.ufn_safedecimal. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_function.
Evidence: [sql-wwi-staging-git.jsonl#L85](../../exports/discovery/sql-wwi-staging-git.jsonl#L85), [sql-wwi-staging-objects.jsonl#L196](../../exports/discovery/sql-wwi-staging-objects.jsonl#L196), [sql-wwi-staging-objects.csv#L197](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L197).
Resolved: none. Unresolved: 18 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-031. Questions: Q-005, Q-008.

## stg.ufn_SourceSystemKey

ID: sql-wwi-staging:function:stg.ufn_sourcesystemkey. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_function.
Evidence: [sql-wwi-staging-git.jsonl#L87](../../exports/discovery/sql-wwi-staging-git.jsonl#L87), [sql-wwi-staging-objects.jsonl#L197](../../exports/discovery/sql-wwi-staging-objects.jsonl#L197), [sql-wwi-staging-objects.csv#L198](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L198).
Resolved: none. Unresolved: 10 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-031. Questions: Q-005, Q-008.

## stg.ufn_StandardizePhone

ID: sql-wwi-staging:function:stg.ufn_standardizephone. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_function.
Evidence: [sql-wwi-staging-git.jsonl#L89](../../exports/discovery/sql-wwi-staging-git.jsonl#L89), [sql-wwi-staging-objects.jsonl#L198](../../exports/discovery/sql-wwi-staging-objects.jsonl#L198), [sql-wwi-staging-objects.csv#L199](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L199).
Resolved: none. Unresolved: 16 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-031. Questions: Q-005, Q-008.

## stg.ufn_StandardizePostalCode

ID: sql-wwi-staging:function:stg.ufn_standardizepostalcode. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_function.
Evidence: [sql-wwi-staging-git.jsonl#L91](../../exports/discovery/sql-wwi-staging-git.jsonl#L91), [sql-wwi-staging-objects.jsonl#L199](../../exports/discovery/sql-wwi-staging-objects.jsonl#L199), [sql-wwi-staging-objects.csv#L200](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L200).
Resolved: none. Unresolved: 44 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-031. Questions: Q-005, Q-008.

## stg.fn_CleanString

ID: sql-wwi-staging:other:stg.fn_cleanstring. Depth: inventory. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-staging-git.jsonl#L82](../../exports/discovery/sql-wwi-staging-git.jsonl#L82), [sql-wwi-staging-objects.jsonl#L152](../../exports/discovery/sql-wwi-staging-objects.jsonl#L152), [sql-wwi-staging-objects.csv#L153](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L153).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-031. Questions: Q-005, Q-008.

## stg.fn_SafeDate

ID: sql-wwi-staging:other:stg.fn_safedate. Depth: inventory. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-staging-git.jsonl#L84](../../exports/discovery/sql-wwi-staging-git.jsonl#L84), [sql-wwi-staging-objects.jsonl#L153](../../exports/discovery/sql-wwi-staging-objects.jsonl#L153), [sql-wwi-staging-objects.csv#L154](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L154).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-031. Questions: Q-005, Q-008.

## stg.fn_SafeDecimal

ID: sql-wwi-staging:other:stg.fn_safedecimal. Depth: inventory. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-staging-git.jsonl#L86](../../exports/discovery/sql-wwi-staging-git.jsonl#L86), [sql-wwi-staging-objects.jsonl#L154](../../exports/discovery/sql-wwi-staging-objects.jsonl#L154), [sql-wwi-staging-objects.csv#L155](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L155).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-030. Questions: Q-005, Q-008.

## stg.fn_SourceSystemKey

ID: sql-wwi-staging:other:stg.fn_sourcesystemkey. Depth: inventory. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-staging-git.jsonl#L88](../../exports/discovery/sql-wwi-staging-git.jsonl#L88), [sql-wwi-staging-objects.jsonl#L155](../../exports/discovery/sql-wwi-staging-objects.jsonl#L155), [sql-wwi-staging-objects.csv#L156](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L156).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-030. Questions: Q-005, Q-008.

## stg.fn_StandardizePhone

ID: sql-wwi-staging:other:stg.fn_standardizephone. Depth: inventory. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-staging-git.jsonl#L90](../../exports/discovery/sql-wwi-staging-git.jsonl#L90), [sql-wwi-staging-objects.jsonl#L156](../../exports/discovery/sql-wwi-staging-objects.jsonl#L156), [sql-wwi-staging-objects.csv#L157](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L157).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-030. Questions: Q-005, Q-008.

## stg.fn_StandardizePostalCode

ID: sql-wwi-staging:other:stg.fn_standardizepostalcode. Depth: inventory. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-staging-git.jsonl#L92](../../exports/discovery/sql-wwi-staging-git.jsonl#L92), [sql-wwi-staging-objects.jsonl#L157](../../exports/discovery/sql-wwi-staging-objects.jsonl#L157), [sql-wwi-staging-objects.csv#L158](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L158).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-030. Questions: Q-005, Q-008.

## err.usp_LogRejectedRows

ID: sql-wwi-staging:procedure:err.usp_logrejectedrows. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Refactor — High risk or temporal row-by-row procedure; set-oriented refactor for owner review. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L93](../../exports/discovery/sql-wwi-staging-git.jsonl#L93), [sql-wwi-staging-objects.jsonl#L11](../../exports/discovery/sql-wwi-staging-objects.jsonl#L11), [sql-wwi-staging-objects.csv#L12](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L12).
Resolved: none. Unresolved: 28 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-030. Questions: Q-005, Q-008.

## err.usp_PurgeRejectedRows

ID: sql-wwi-staging:procedure:err.usp_purgerejectedrows. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Refactor — High risk or temporal row-by-row procedure; set-oriented refactor for owner review. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L94](../../exports/discovery/sql-wwi-staging-git.jsonl#L94), [sql-wwi-staging-objects.jsonl#L12](../../exports/discovery/sql-wwi-staging-objects.jsonl#L12), [sql-wwi-staging-objects.csv#L13](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L13).
Resolved: reads → sql-wwi-staging:table:etl.configuration. Unresolved: 30 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-040. Questions: Q-005, Q-008.

## etl.usp_AssertRowCountReconciliation

ID: sql-wwi-staging:procedure:etl.usp_assertrowcountreconciliation. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L35](../../exports/discovery/sql-wwi-staging-git.jsonl#L35), [sql-wwi-staging-objects.jsonl#L51](../../exports/discovery/sql-wwi-staging-objects.jsonl#L51), [sql-wwi-staging-objects.csv#L52](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L52).
Resolved: reads → sql-wwi-staging:table:etl.reconciliationexemption; writes → sql-wwi-staging:table:etl.errorlog. Unresolved: 13 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-040. Questions: Q-005, Q-008.

## etl.usp_AssertRowCountTolerance

ID: sql-wwi-staging:procedure:etl.usp_assertrowcounttolerance. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L36](../../exports/discovery/sql-wwi-staging-git.jsonl#L36), [sql-wwi-staging-objects.jsonl#L52](../../exports/discovery/sql-wwi-staging-objects.jsonl#L52), [sql-wwi-staging-objects.csv#L53](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L53).
Resolved: reads → sql-wwi-staging:table:etl.packageexecution; reads → sql-wwi-staging:table:etl.reconciliationexemption; reads → sql-wwi-staging:table:etl.rowcountaudit. Unresolved: 21 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-077. Questions: Q-005, Q-008.

## etl.usp_EndBatch

ID: sql-wwi-staging:procedure:etl.usp_endbatch. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L37](../../exports/discovery/sql-wwi-staging-git.jsonl#L37), [sql-wwi-staging-objects.jsonl#L53](../../exports/discovery/sql-wwi-staging-objects.jsonl#L53), [sql-wwi-staging-objects.csv#L54](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L54).
Resolved: reads → sql-wwi-staging:table:etl.errorlog; reads → sql-wwi-staging:table:etl.packageexecution; writes → sql-wwi-staging:table:etl.batch; writes → sql-wwi-staging:table:etl.batchstep. Unresolved: 4 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-065. Questions: Q-005, Q-008.

## etl.usp_EndBatchStep

ID: sql-wwi-staging:procedure:etl.usp_endbatchstep. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L55](../../exports/discovery/sql-wwi-staging-git.jsonl#L55), [sql-wwi-staging-objects.jsonl#L54](../../exports/discovery/sql-wwi-staging-objects.jsonl#L54), [sql-wwi-staging-objects.csv#L55](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L55).
Resolved: writes → sql-wwi-staging:table:etl.batchstep. Unresolved: 4 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-030. Questions: Q-005, Q-008.

## etl.usp_EvaluateDataQualityRules

ID: sql-wwi-staging:procedure:etl.usp_evaluatedataqualityrules. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Refactor — High risk or temporal row-by-row procedure; set-oriented refactor for owner review. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L38](../../exports/discovery/sql-wwi-staging-git.jsonl#L38), [sql-wwi-staging-objects.jsonl#L55](../../exports/discovery/sql-wwi-staging-objects.jsonl#L55), [sql-wwi-staging-objects.csv#L56](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L56).
Resolved: reads → sql-wwi-staging:table:etl.dataqualityrule; writes → sql-wwi-staging:table:etl.dataqualityresult. Unresolved: 22 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-040. Questions: Q-005, Q-008.

## etl.usp_GetConfiguration

ID: sql-wwi-staging:procedure:etl.usp_getconfiguration. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L40](../../exports/discovery/sql-wwi-staging-git.jsonl#L40), [sql-wwi-staging-objects.jsonl#L56](../../exports/discovery/sql-wwi-staging-objects.jsonl#L56), [sql-wwi-staging-objects.csv#L57](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L57).
Resolved: none. Unresolved: 6 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-030. Questions: Q-005, Q-008.

## etl.usp_GetWatermark

ID: sql-wwi-staging:procedure:etl.usp_getwatermark. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L41](../../exports/discovery/sql-wwi-staging-git.jsonl#L41), [sql-wwi-staging-objects.jsonl#L57](../../exports/discovery/sql-wwi-staging-objects.jsonl#L57), [sql-wwi-staging-objects.csv#L58](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L58).
Resolved: reads → sql-wwi-staging:table:etl.configuration; reads → sql-wwi-staging:table:etl.watermark; writes → sql-wwi-staging:table:etl.watermark. Unresolved: 13 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-050. Questions: Q-005, Q-008.

## etl.usp_LogError

ID: sql-wwi-staging:procedure:etl.usp_logerror. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L42](../../exports/discovery/sql-wwi-staging-git.jsonl#L42), [sql-wwi-staging-objects.jsonl#L58](../../exports/discovery/sql-wwi-staging-objects.jsonl#L58), [sql-wwi-staging-objects.csv#L59](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L59).
Resolved: reads → sql-wwi-staging:table:etl.packageexecution; writes → sql-wwi-staging:table:etl.errorlog. Unresolved: 10 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-065. Questions: Q-005, Q-008.

## etl.usp_LogPackageEnd

ID: sql-wwi-staging:procedure:etl.usp_logpackageend. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L43](../../exports/discovery/sql-wwi-staging-git.jsonl#L43), [sql-wwi-staging-objects.jsonl#L59](../../exports/discovery/sql-wwi-staging-objects.jsonl#L59), [sql-wwi-staging-objects.csv#L60](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L60).
Resolved: reads → sql-wwi-staging:table:etl.configuration; reads → sql-wwi-staging:table:etl.packageexecution; writes → sql-wwi-staging:table:etl.errorlog; writes → sql-wwi-staging:table:etl.packageexecution. Unresolved: 5 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-065. Questions: Q-005, Q-008.

## etl.usp_LogPackageStart

ID: sql-wwi-staging:procedure:etl.usp_logpackagestart. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L44](../../exports/discovery/sql-wwi-staging-git.jsonl#L44), [sql-wwi-staging-objects.jsonl#L60](../../exports/discovery/sql-wwi-staging-objects.jsonl#L60), [sql-wwi-staging-objects.csv#L61](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L61).
Resolved: reads → sql-wwi-staging:table:etl.batchstep; reads → sql-wwi-staging:table:etl.packageexecution; writes → sql-wwi-staging:table:etl.packageexecution. Unresolved: 5 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-065. Questions: Q-005, Q-008.

## etl.usp_LogReject

ID: sql-wwi-staging:procedure:etl.usp_logreject. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L45](../../exports/discovery/sql-wwi-staging-git.jsonl#L45), [sql-wwi-staging-objects.jsonl#L61](../../exports/discovery/sql-wwi-staging-objects.jsonl#L61), [sql-wwi-staging-objects.csv#L62](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L62).
Resolved: none. Unresolved: 4 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-030. Questions: Q-005, Q-008.

## etl.usp_LogRejectedRecord

ID: sql-wwi-staging:procedure:etl.usp_logrejectedrecord. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L46](../../exports/discovery/sql-wwi-staging-git.jsonl#L46), [sql-wwi-staging-objects.jsonl#L62](../../exports/discovery/sql-wwi-staging-objects.jsonl#L62), [sql-wwi-staging-objects.csv#L63](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L63).
Resolved: writes → sql-wwi-staging:table:etl.packageexecution; writes → sql-wwi-staging:table:etl.rejectedrecord. Unresolved: 5 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-030. Questions: Q-005, Q-008.

## etl.usp_LogRejectedRecordSet

ID: sql-wwi-staging:procedure:etl.usp_logrejectedrecordset. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L48](../../exports/discovery/sql-wwi-staging-git.jsonl#L48), [sql-wwi-staging-objects.jsonl#L63](../../exports/discovery/sql-wwi-staging-objects.jsonl#L63), [sql-wwi-staging-objects.csv#L64](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L64).
Resolved: reads → sql-wwi-staging:table:etl.packageexecution; reads → sql-wwi-staging:table:etl.rejectedrecordstaging; writes → sql-wwi-staging:table:etl.rejectedrecord; writes → sql-wwi-staging:table:etl.rejectedrecordstaging. Unresolved: 8 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-065. Questions: Q-005, Q-008.

## etl.usp_LogRowCount

ID: sql-wwi-staging:procedure:etl.usp_logrowcount. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L49](../../exports/discovery/sql-wwi-staging-git.jsonl#L49), [sql-wwi-staging-objects.jsonl#L64](../../exports/discovery/sql-wwi-staging-objects.jsonl#L64), [sql-wwi-staging-objects.csv#L65](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L65).
Resolved: reads → sql-wwi-staging:table:etl.packageexecution; writes → sql-wwi-staging:table:etl.rowcountaudit. Unresolved: 4 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-065. Questions: Q-005, Q-008.

## etl.usp_PurgeControlHistory

ID: sql-wwi-staging:procedure:etl.usp_purgecontrolhistory. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L51](../../exports/discovery/sql-wwi-staging-git.jsonl#L51), [sql-wwi-staging-objects.jsonl#L65](../../exports/discovery/sql-wwi-staging-objects.jsonl#L65), [sql-wwi-staging-objects.csv#L66](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L66).
Resolved: reads → sql-wwi-staging:table:etl.batch; reads → sql-wwi-staging:table:etl.batchstep; reads → sql-wwi-staging:table:etl.controlpurgeaudit; reads → sql-wwi-staging:table:etl.dataqualityresult; reads → sql-wwi-staging:table:etl.errorlog; reads → sql-wwi-staging:table:etl.packageexecution; reads → sql-wwi-staging:table:etl.rejectedrecord; reads → sql-wwi-staging:table:etl.rowcountaudit; writes → sql-wwi-staging:table:etl.batch; writes → sql-wwi-staging:table:etl.batchstep; writes → sql-wwi-staging:table:etl.controlpurgeaudit; writes → sql-wwi-staging:table:etl.dataqualityresult; writes → sql-wwi-staging:table:etl.errorlog; writes → sql-wwi-staging:table:etl.rejectedrecord; writes → sql-wwi-staging:table:etl.rejectedrecordstaging. Unresolved: 26 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-065. Questions: Q-005, Q-008.

## etl.usp_SetWatermark

ID: sql-wwi-staging:procedure:etl.usp_setwatermark. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L52](../../exports/discovery/sql-wwi-staging-git.jsonl#L52), [sql-wwi-staging-objects.jsonl#L66](../../exports/discovery/sql-wwi-staging-objects.jsonl#L66), [sql-wwi-staging-objects.csv#L67](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L67).
Resolved: reads → sql-wwi-staging:table:etl.watermark; writes → sql-wwi-staging:table:etl.errorlog; writes → sql-wwi-staging:table:etl.watermark. Unresolved: 11 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-050. Questions: Q-005, Q-008.

## etl.usp_StartBatch

ID: sql-wwi-staging:procedure:etl.usp_startbatch. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L53](../../exports/discovery/sql-wwi-staging-git.jsonl#L53), [sql-wwi-staging-objects.jsonl#L67](../../exports/discovery/sql-wwi-staging-objects.jsonl#L67), [sql-wwi-staging-objects.csv#L68](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L68).
Resolved: reads → sql-wwi-staging:table:etl.batch; reads → sql-wwi-staging:table:etl.configuration; writes → sql-wwi-staging:table:etl.batch. Unresolved: 9 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-065. Questions: Q-005, Q-008.

## etl.usp_StartBatchStep

ID: sql-wwi-staging:procedure:etl.usp_startbatchstep. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L54](../../exports/discovery/sql-wwi-staging-git.jsonl#L54), [sql-wwi-staging-objects.jsonl#L68](../../exports/discovery/sql-wwi-staging-objects.jsonl#L68), [sql-wwi-staging-objects.csv#L69](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L69).
Resolved: reads → sql-wwi-staging:table:etl.batchstep; writes → sql-wwi-staging:table:etl.batchstep. Unresolved: 4 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-065. Questions: Q-005, Q-008.

## ref.usp_LoadCodeCrosswalk

ID: sql-wwi-staging:procedure:ref.usp_loadcodecrosswalk. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L63](../../exports/discovery/sql-wwi-staging-git.jsonl#L63), [sql-wwi-staging-objects.jsonl#L123](../../exports/discovery/sql-wwi-staging-objects.jsonl#L123), [sql-wwi-staging-objects.csv#L124](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L124).
Resolved: reads → sql-wwi-staging:table:ref.codecrosswalk; reads → sql-wwi-staging:table:ref.reasoncode; reads → sql-wwi-staging:table:ref.statuscode; writes → sql-wwi-staging:table:err.rejectedconstraintviolation; writes → sql-wwi-staging:table:ref.codecrosswalk. Unresolved: 21 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-049. Questions: Q-005, Q-008.

## ref.usp_LoadCountry

ID: sql-wwi-staging:procedure:ref.usp_loadcountry. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L64](../../exports/discovery/sql-wwi-staging-git.jsonl#L64), [sql-wwi-staging-objects.jsonl#L124](../../exports/discovery/sql-wwi-staging-objects.jsonl#L124), [sql-wwi-staging-objects.csv#L125](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L125).
Resolved: reads → sql-wwi-staging:table:raw.oraclegeography; reads → sql-wwi-staging:table:ref.codecrosswalk; writes → sql-wwi-staging:table:err.rejectedconstraintviolation. Unresolved: 18 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-058. Questions: Q-005, Q-008.

## ref.usp_LoadCurrency

ID: sql-wwi-staging:procedure:ref.usp_loadcurrency. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L65](../../exports/discovery/sql-wwi-staging-git.jsonl#L65), [sql-wwi-staging-objects.jsonl#L125](../../exports/discovery/sql-wwi-staging-objects.jsonl#L125), [sql-wwi-staging-objects.csv#L126](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L126).
Resolved: reads → sql-wwi-staging:table:raw.oraclecurrency; writes → sql-wwi-staging:table:err.rejectedconstraintviolation. Unresolved: 15 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-040. Questions: Q-005, Q-008.

## ref.usp_LoadFxRateDaily

ID: sql-wwi-staging:procedure:ref.usp_loadfxratedaily. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L66](../../exports/discovery/sql-wwi-staging-git.jsonl#L66), [sql-wwi-staging-objects.jsonl#L126](../../exports/discovery/sql-wwi-staging-objects.jsonl#L126), [sql-wwi-staging-objects.csv#L127](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L127).
Resolved: reads → sql-wwi-staging:table:raw.oraclefxrate; reads → sql-wwi-staging:table:ref.currency; writes → sql-wwi-staging:table:err.rejectedconstraintviolation; writes → sql-wwi-staging:table:err.rejectedlookupfailure; writes → sql-wwi-staging:table:ref.fxratedaily. Unresolved: 24 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-040. Questions: Q-005, Q-008.

## ref.usp_LoadPostalFormatRule

ID: sql-wwi-staging:procedure:ref.usp_loadpostalformatrule. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L67](../../exports/discovery/sql-wwi-staging-git.jsonl#L67), [sql-wwi-staging-objects.jsonl#L127](../../exports/discovery/sql-wwi-staging-objects.jsonl#L127), [sql-wwi-staging-objects.csv#L128](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L128).
Resolved: reads → sql-wwi-staging:table:raw.oraclegeography; reads → sql-wwi-staging:table:ref.country; reads → sql-wwi-staging:table:ref.postalformatrule; reads → sql-wwi-staging:table:ref.region; writes → sql-wwi-staging:table:err.rejectedlookupfailure; writes → sql-wwi-staging:table:ref.postalformatrule. Unresolved: 25 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-048. Questions: Q-005, Q-008.

## ref.usp_LoadReasonCode

ID: sql-wwi-staging:procedure:ref.usp_loadreasoncode. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L68](../../exports/discovery/sql-wwi-staging-git.jsonl#L68), [sql-wwi-staging-objects.jsonl#L128](../../exports/discovery/sql-wwi-staging-objects.jsonl#L128), [sql-wwi-staging-objects.csv#L129](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L129).
Resolved: reads → sql-wwi-staging:table:raw.sqlreturnline; reads → sql-wwi-staging:table:ref.codecrosswalk; writes → sql-wwi-staging:table:err.rejectedlookupfailure. Unresolved: 15 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-058. Questions: Q-005, Q-008.

## ref.usp_LoadRegion

ID: sql-wwi-staging:procedure:ref.usp_loadregion. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L69](../../exports/discovery/sql-wwi-staging-git.jsonl#L69), [sql-wwi-staging-objects.jsonl#L129](../../exports/discovery/sql-wwi-staging-objects.jsonl#L129), [sql-wwi-staging-objects.csv#L130](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L130).
Resolved: reads → sql-wwi-staging:table:raw.oraclegeography; reads → sql-wwi-staging:table:ref.codecrosswalk; reads → sql-wwi-staging:table:ref.region; writes → sql-wwi-staging:table:err.rejectedlookupfailure. Unresolved: 13 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-058. Questions: Q-005, Q-008.

## ref.usp_LoadSourceKeyCrosswalk

ID: sql-wwi-staging:procedure:ref.usp_loadsourcekeycrosswalk. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L70](../../exports/discovery/sql-wwi-staging-git.jsonl#L70), [sql-wwi-staging-objects.jsonl#L130](../../exports/discovery/sql-wwi-staging-objects.jsonl#L130), [sql-wwi-staging-objects.csv#L131](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L131).
Resolved: reads → sql-wwi-staging:table:raw.oraclegeography; reads → sql-wwi-staging:table:raw.oracleproductmaster; reads → sql-wwi-staging:table:ref.country; reads → sql-wwi-staging:table:ref.sourcekeycrosswalk; writes → sql-wwi-staging:table:ref.sourcekeycrosswalk. Unresolved: 10 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-047. Questions: Q-005, Q-008.

## ref.usp_LoadStatusCode

ID: sql-wwi-staging:procedure:ref.usp_loadstatuscode. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L71](../../exports/discovery/sql-wwi-staging-git.jsonl#L71), [sql-wwi-staging-objects.jsonl#L131](../../exports/discovery/sql-wwi-staging-objects.jsonl#L131), [sql-wwi-staging-objects.csv#L132](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L132).
Resolved: reads → sql-wwi-staging:table:ref.statuscode. Unresolved: 17 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-040. Questions: Q-005, Q-008.

## ref.usp_LoadTaxJurisdiction

ID: sql-wwi-staging:procedure:ref.usp_loadtaxjurisdiction. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L72](../../exports/discovery/sql-wwi-staging-git.jsonl#L72), [sql-wwi-staging-objects.jsonl#L132](../../exports/discovery/sql-wwi-staging-objects.jsonl#L132), [sql-wwi-staging-objects.csv#L133](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L133).
Resolved: reads → sql-wwi-staging:table:raw.oraclegeography; reads → sql-wwi-staging:table:raw.oracletaxrate; reads → sql-wwi-staging:table:ref.country; reads → sql-wwi-staging:table:ref.region; reads → sql-wwi-staging:table:ref.taxjurisdiction; writes → sql-wwi-staging:table:err.rejectedconstraintviolation; writes → sql-wwi-staging:table:err.rejectedlookupfailure; writes → sql-wwi-staging:table:ref.taxjurisdiction. Unresolved: 24 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-046. Questions: Q-005, Q-008.

## ref.usp_LoadUnitOfMeasure

ID: sql-wwi-staging:procedure:ref.usp_loadunitofmeasure. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L73](../../exports/discovery/sql-wwi-staging-git.jsonl#L73), [sql-wwi-staging-objects.jsonl#L133](../../exports/discovery/sql-wwi-staging-objects.jsonl#L133), [sql-wwi-staging-objects.csv#L134](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L134).
Resolved: reads → sql-wwi-staging:table:raw.oracleproductmaster; reads → sql-wwi-staging:table:ref.codecrosswalk; reads → sql-wwi-staging:table:ref.unitofmeasure; writes → sql-wwi-staging:table:err.rejectedlookupfailure. Unresolved: 13 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-058. Questions: Q-005, Q-008.

## ref.usp_LoadUomConversion

ID: sql-wwi-staging:procedure:ref.usp_loaduomconversion. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L74](../../exports/discovery/sql-wwi-staging-git.jsonl#L74), [sql-wwi-staging-objects.jsonl#L134](../../exports/discovery/sql-wwi-staging-objects.jsonl#L134), [sql-wwi-staging-objects.csv#L135](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L135).
Resolved: reads → sql-wwi-staging:table:raw.oracleproductmaster; reads → sql-wwi-staging:table:ref.unitofmeasure; reads → sql-wwi-staging:table:ref.uomconversion; writes → sql-wwi-staging:table:err.rejectedconstraintviolation; writes → sql-wwi-staging:table:ref.uomconversion. Unresolved: 17 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-045. Questions: Q-005, Q-008.

## ref.usp_ReportUnmappedCodes

ID: sql-wwi-staging:procedure:ref.usp_reportunmappedcodes. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L75](../../exports/discovery/sql-wwi-staging-git.jsonl#L75), [sql-wwi-staging-objects.jsonl#L135](../../exports/discovery/sql-wwi-staging-objects.jsonl#L135), [sql-wwi-staging-objects.csv#L136](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L136).
Resolved: reads → sql-wwi-staging:table:raw.oracleapinvoicehdr; reads → sql-wwi-staging:table:raw.oraclecustomermaster; reads → sql-wwi-staging:table:raw.oraclegeography; reads → sql-wwi-staging:table:raw.oracleproductmaster; reads → sql-wwi-staging:table:raw.oraclepurchaseorderhdr; reads → sql-wwi-staging:table:raw.oraclereceiptline; reads → sql-wwi-staging:table:raw.oraclesuppliermaster; reads → sql-wwi-staging:table:raw.sqlcreditnote; reads → sql-wwi-staging:table:raw.sqlorder; reads → sql-wwi-staging:table:raw.sqlreturnline; reads → sql-wwi-staging:table:raw.sqlshipment; reads → sql-wwi-staging:table:raw.sqlstockmovement; reads → sql-wwi-staging:table:ref.codecrosswalk; writes → sql-wwi-staging:table:err.rejectedlookupfailure. Unresolved: 43 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-058. Questions: Q-005, Q-008.

## stg.usp_AppendIncremental_OrderLine

ID: sql-wwi-staging:procedure:stg.usp_appendincremental_orderline. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L95](../../exports/discovery/sql-wwi-staging-git.jsonl#L95), [sql-wwi-staging-objects.jsonl#L200](../../exports/discovery/sql-wwi-staging-objects.jsonl#L200), [sql-wwi-staging-objects.csv#L201](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L201).
Resolved: reads → sql-wwi-staging:table:raw.sqlorderline; reads → sql-wwi-staging:table:ref.codecrosswalk; reads → sql-wwi-staging:table:ref.fxratedaily; reads → sql-wwi-staging:table:ref.region; reads → sql-wwi-staging:table:ref.taxjurisdiction; reads → sql-wwi-staging:table:stg.customeraddress; reads → sql-wwi-staging:table:stg.order; reads → sql-wwi-staging:table:stg.stockitem; writes → sql-wwi-staging:table:err.rejectedorderline; writes → sql-wwi-staging:table:stg.orderline; writes → sql-wwi-staging:table:work.latearrivingdimensionqueue. Unresolved: 20 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-099. Questions: Q-005, Q-008.

## stg.usp_AppendIncremental_Payment

ID: sql-wwi-staging:procedure:stg.usp_appendincremental_payment. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L96](../../exports/discovery/sql-wwi-staging-git.jsonl#L96), [sql-wwi-staging-objects.jsonl#L201](../../exports/discovery/sql-wwi-staging-objects.jsonl#L201), [sql-wwi-staging-objects.csv#L202](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L202).
Resolved: reads → sql-wwi-staging:table:raw.oracleappayment; reads → sql-wwi-staging:table:ref.codecrosswalk; reads → sql-wwi-staging:table:ref.fxratedaily; reads → sql-wwi-staging:table:ref.region; reads → sql-wwi-staging:table:stg.supplier; writes → sql-wwi-staging:table:err.rejectedpayment; writes → sql-wwi-staging:table:stg.payment. Unresolved: 19 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-077. Questions: Q-005, Q-008.

## stg.usp_AppendIncremental_SaleLine

ID: sql-wwi-staging:procedure:stg.usp_appendincremental_saleline. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L97](../../exports/discovery/sql-wwi-staging-git.jsonl#L97), [sql-wwi-staging-objects.jsonl#L202](../../exports/discovery/sql-wwi-staging-objects.jsonl#L202), [sql-wwi-staging-objects.csv#L203](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L203).
Resolved: reads → sql-wwi-staging:table:err.rejectedinvoiceline; reads → sql-wwi-staging:table:raw.sqlinvoiceline; reads → sql-wwi-staging:table:ref.fxratedaily; reads → sql-wwi-staging:table:ref.region; reads → sql-wwi-staging:table:ref.uomconversion; reads → sql-wwi-staging:table:stg.sale; reads → sql-wwi-staging:table:stg.stockitem; writes → sql-wwi-staging:table:err.rejectedinvoiceline; writes → sql-wwi-staging:table:stg.saleline. Unresolved: 21 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-081. Questions: Q-005, Q-008.

## stg.usp_AppendIncremental_Shipment

ID: sql-wwi-staging:procedure:stg.usp_appendincremental_shipment. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L98](../../exports/discovery/sql-wwi-staging-git.jsonl#L98), [sql-wwi-staging-objects.jsonl#L203](../../exports/discovery/sql-wwi-staging-objects.jsonl#L203), [sql-wwi-staging-objects.csv#L204](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L204).
Resolved: reads → sql-wwi-staging:table:raw.filecarrierscan; reads → sql-wwi-staging:table:raw.sqlshipment; reads → sql-wwi-staging:table:raw.sqlshipmentline; reads → sql-wwi-staging:table:ref.country; reads → sql-wwi-staging:table:ref.fxratedaily; reads → sql-wwi-staging:table:stg.geography; reads → sql-wwi-staging:table:stg.shipment; reads → sql-wwi-staging:table:stg.shipmentline; writes → sql-wwi-staging:table:err.rejectedshipment; writes → sql-wwi-staging:table:stg.shipment; writes → sql-wwi-staging:table:stg.shipmentline. Unresolved: 36 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-094. Questions: Q-005, Q-008.

## stg.usp_AppendIncremental_StockMovement

ID: sql-wwi-staging:procedure:stg.usp_appendincremental_stockmovement. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L99](../../exports/discovery/sql-wwi-staging-git.jsonl#L99), [sql-wwi-staging-objects.jsonl#L204](../../exports/discovery/sql-wwi-staging-objects.jsonl#L204), [sql-wwi-staging-objects.csv#L205](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L205).
Resolved: reads → sql-wwi-staging:table:raw.sqlstockmovement; reads → sql-wwi-staging:table:ref.reasoncode; reads → sql-wwi-staging:table:stg.stockitem; reads → sql-wwi-staging:table:stg.stockmovement; writes → sql-wwi-staging:table:stg.stockmovement. Unresolved: 12 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-044. Questions: Q-005, Q-008.

## stg.usp_ConformCityForDimension

ID: sql-wwi-staging:procedure:stg.usp_conformcityfordimension. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L100](../../exports/discovery/sql-wwi-staging-git.jsonl#L100), [sql-wwi-staging-objects.jsonl#L205](../../exports/discovery/sql-wwi-staging-objects.jsonl#L205), [sql-wwi-staging-objects.csv#L206](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L206).
Resolved: reads → sql-wwi-staging:table:raw.oraclegeography; reads → sql-wwi-staging:table:ref.country; reads → sql-wwi-staging:table:ref.region; reads → sql-wwi-staging:table:ref.taxjurisdiction; reads → sql-wwi-staging:table:stg.geography; writes → sql-wwi-staging:table:err.rejectedlookupfailure; writes → sql-wwi-staging:table:stg.city. Unresolved: 13 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-092. Questions: Q-005, Q-008.

## stg.usp_ConformCustomerCategoryForDimension

ID: sql-wwi-staging:procedure:stg.usp_conformcustomercategoryfordimension. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L101](../../exports/discovery/sql-wwi-staging-git.jsonl#L101), [sql-wwi-staging-objects.jsonl#L206](../../exports/discovery/sql-wwi-staging-objects.jsonl#L206), [sql-wwi-staging-objects.csv#L207](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L207).
Resolved: reads → sql-wwi-staging:table:raw.oraclecustomermaster; reads → sql-wwi-staging:table:stg.customercategory; writes → sql-wwi-staging:table:stg.customercategory. Unresolved: 11 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-043. Questions: Q-005, Q-008.

## stg.usp_ConformCustomerSegmentForDimension

ID: sql-wwi-staging:procedure:stg.usp_conformcustomersegmentfordimension. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L102](../../exports/discovery/sql-wwi-staging-git.jsonl#L102), [sql-wwi-staging-objects.jsonl#L207](../../exports/discovery/sql-wwi-staging-objects.jsonl#L207), [sql-wwi-staging-objects.csv#L208](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L208).
Resolved: reads → sql-wwi-staging:table:ref.codecrosswalk; reads → sql-wwi-staging:table:stg.customersegment; writes → sql-wwi-staging:table:err.rejectedconstraintviolation; writes → sql-wwi-staging:table:stg.customersegment; writes → sql-wwi-staging:table:stg.customersegmentassignment. Unresolved: 22 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-064. Questions: Q-005, Q-008.

## stg.usp_ConformCustomerTransactionForFact

ID: sql-wwi-staging:procedure:stg.usp_conformcustomertransactionforfact. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L103](../../exports/discovery/sql-wwi-staging-git.jsonl#L103), [sql-wwi-staging-objects.jsonl#L208](../../exports/discovery/sql-wwi-staging-objects.jsonl#L208), [sql-wwi-staging-objects.csv#L209](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L209).
Resolved: reads → sql-wwi-staging:table:stg.sale; writes → sql-wwi-staging:table:err.rejectedlookupfailure; writes → sql-wwi-staging:table:stg.customertransaction. Unresolved: 13 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-040. Questions: Q-005, Q-008.

## stg.usp_ConformDailyInventorySnapshotForFact

ID: sql-wwi-staging:procedure:stg.usp_conformdailyinventorysnapshotforfact. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L104](../../exports/discovery/sql-wwi-staging-git.jsonl#L104), [sql-wwi-staging-objects.jsonl#L209](../../exports/discovery/sql-wwi-staging-objects.jsonl#L209), [sql-wwi-staging-objects.csv#L210](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L210).
Resolved: reads → sql-wwi-staging:table:stg.dailyinventorysnapshot; reads → sql-wwi-staging:table:stg.stockholding; writes → sql-wwi-staging:table:stg.dailyinventorysnapshot. Unresolved: 11 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-122. Questions: Q-005, Q-008.

## stg.usp_ConformDailySalesSnapshotForFact

ID: sql-wwi-staging:procedure:stg.usp_conformdailysalessnapshotforfact. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L105](../../exports/discovery/sql-wwi-staging-git.jsonl#L105), [sql-wwi-staging-objects.jsonl#L210](../../exports/discovery/sql-wwi-staging-objects.jsonl#L210), [sql-wwi-staging-objects.csv#L211](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L211).
Resolved: reads → sql-wwi-staging:table:stg.customer; reads → sql-wwi-staging:table:stg.customeraddress; reads → sql-wwi-staging:table:stg.dailysalessnapshot; reads → sql-wwi-staging:table:stg.orderline; reads → sql-wwi-staging:table:stg.sale; reads → sql-wwi-staging:table:stg.saleline; reads → sql-wwi-staging:table:stg.stockitem; reads → sql-wwi-staging:table:work.salelineenriched; writes → sql-wwi-staging:table:stg.dailysalessnapshot; writes → sql-wwi-staging:table:work.salelineenriched. Unresolved: 10 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-116. Questions: Q-005, Q-008.

## stg.usp_ConformGlPostingForFact

ID: sql-wwi-staging:procedure:stg.usp_conformglpostingforfact. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L106](../../exports/discovery/sql-wwi-staging-git.jsonl#L106), [sql-wwi-staging-objects.jsonl#L211](../../exports/discovery/sql-wwi-staging-objects.jsonl#L211), [sql-wwi-staging-objects.csv#L212](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L212).
Resolved: reads → sql-wwi-staging:table:stg.gljournalline; writes → sql-wwi-staging:table:err.rejectedlookupfailure; writes → sql-wwi-staging:table:stg.glposting. Unresolved: 11 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-040. Questions: Q-005, Q-008.

## stg.usp_ConformLoyaltyPointsForFact

ID: sql-wwi-staging:procedure:stg.usp_conformloyaltypointsforfact. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L107](../../exports/discovery/sql-wwi-staging-git.jsonl#L107), [sql-wwi-staging-objects.jsonl#L212](../../exports/discovery/sql-wwi-staging-objects.jsonl#L212), [sql-wwi-staging-objects.csv#L213](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L213).
Resolved: reads → sql-wwi-staging:table:raw.sqlloyaltyledger; reads → sql-wwi-staging:table:ref.region; reads → sql-wwi-staging:table:stg.customer; reads → sql-wwi-staging:table:stg.sale; writes → sql-wwi-staging:table:err.rejectedlookupfailure; writes → sql-wwi-staging:table:stg.loyaltypoints. Unresolved: 13 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-092. Questions: Q-005, Q-008.

## stg.usp_ConformMovementForFact

ID: sql-wwi-staging:procedure:stg.usp_conformmovementforfact. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L108](../../exports/discovery/sql-wwi-staging-git.jsonl#L108), [sql-wwi-staging-objects.jsonl#L213](../../exports/discovery/sql-wwi-staging-objects.jsonl#L213), [sql-wwi-staging-objects.csv#L214](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L214).
Resolved: reads → sql-wwi-staging:table:ref.reasoncode; reads → sql-wwi-staging:table:stg.movement; reads → sql-wwi-staging:table:stg.stockmovement; writes → sql-wwi-staging:table:stg.movement. Unresolved: 11 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-061. Questions: Q-005, Q-008.

## stg.usp_ConformOrderFulfilmentForFact

ID: sql-wwi-staging:procedure:stg.usp_conformorderfulfilmentforfact. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L109](../../exports/discovery/sql-wwi-staging-git.jsonl#L109), [sql-wwi-staging-objects.jsonl#L214](../../exports/discovery/sql-wwi-staging-objects.jsonl#L214), [sql-wwi-staging-objects.csv#L215](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L215).
Resolved: reads → sql-wwi-staging:table:stg.customeraddress; reads → sql-wwi-staging:table:stg.order; reads → sql-wwi-staging:table:stg.orderfulfilment; reads → sql-wwi-staging:table:stg.orderline; writes → sql-wwi-staging:table:stg.orderfulfilment; writes → sql-wwi-staging:table:work.orderlineenriched. Unresolved: 14 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-115. Questions: Q-005, Q-008.

## stg.usp_ConformProductCategoryForDimension

ID: sql-wwi-staging:procedure:stg.usp_conformproductcategoryfordimension. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L110](../../exports/discovery/sql-wwi-staging-git.jsonl#L110), [sql-wwi-staging-objects.jsonl#L215](../../exports/discovery/sql-wwi-staging-objects.jsonl#L215), [sql-wwi-staging-objects.csv#L216](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L216).
Resolved: reads → sql-wwi-staging:table:raw.oracleproductmaster; reads → sql-wwi-staging:table:ref.codecrosswalk; reads → sql-wwi-staging:table:stg.productcategory; writes → sql-wwi-staging:table:stg.productcategory. Unresolved: 11 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-060. Questions: Q-005, Q-008.

## stg.usp_ConformPurchaseForFact

ID: sql-wwi-staging:procedure:stg.usp_conformpurchaseforfact. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L111](../../exports/discovery/sql-wwi-staging-git.jsonl#L111), [sql-wwi-staging-objects.jsonl#L216](../../exports/discovery/sql-wwi-staging-objects.jsonl#L216), [sql-wwi-staging-objects.csv#L217](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L217).
Resolved: reads → sql-wwi-staging:table:stg.apinvoiceline; reads → sql-wwi-staging:table:stg.purchase; reads → sql-wwi-staging:table:stg.purchaseorder; reads → sql-wwi-staging:table:stg.purchaseorderline; reads → sql-wwi-staging:table:stg.receipt; reads → sql-wwi-staging:table:stg.stockitem; reads → sql-wwi-staging:table:stg.supplier; reads → sql-wwi-staging:table:work.purchaselineenriched; writes → sql-wwi-staging:table:stg.purchase; writes → sql-wwi-staging:table:work.purchaselineenriched. Unresolved: 10 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-093. Questions: Q-005, Q-008.

## stg.usp_ConformPurchaseReceiptForFact

ID: sql-wwi-staging:procedure:stg.usp_conformpurchasereceiptforfact. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L112](../../exports/discovery/sql-wwi-staging-git.jsonl#L112), [sql-wwi-staging-objects.jsonl#L217](../../exports/discovery/sql-wwi-staging-objects.jsonl#L217), [sql-wwi-staging-objects.csv#L218](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L218).
Resolved: reads → sql-wwi-staging:table:stg.apinvoice; reads → sql-wwi-staging:table:stg.apinvoiceline; reads → sql-wwi-staging:table:stg.payment; reads → sql-wwi-staging:table:stg.purchaseorder; reads → sql-wwi-staging:table:stg.purchaseorderline; reads → sql-wwi-staging:table:stg.purchasereceipt; reads → sql-wwi-staging:table:stg.receipt; reads → sql-wwi-staging:table:stg.stockitem; reads → sql-wwi-staging:table:work.paymentmatched; reads → sql-wwi-staging:table:work.purchaselineenriched; writes → sql-wwi-staging:table:stg.purchasereceipt. Unresolved: 9 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-107. Questions: Q-005, Q-008.

## stg.usp_ConformStockHoldingForFact

ID: sql-wwi-staging:procedure:stg.usp_conformstockholdingforfact. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L113](../../exports/discovery/sql-wwi-staging-git.jsonl#L113), [sql-wwi-staging-objects.jsonl#L218](../../exports/discovery/sql-wwi-staging-objects.jsonl#L218), [sql-wwi-staging-objects.csv#L219](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L219).
Resolved: reads → sql-wwi-staging:table:stg.orderline; reads → sql-wwi-staging:table:stg.purchaseorderline; reads → sql-wwi-staging:table:stg.receipt; reads → sql-wwi-staging:table:stg.stockholding; reads → sql-wwi-staging:table:stg.stockitem; reads → sql-wwi-staging:table:work.inventorypositiondaily; writes → sql-wwi-staging:table:stg.stockholding. Unresolved: 9 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-117. Questions: Q-005, Q-008.

## stg.usp_ConformSupplierPaymentForFact

ID: sql-wwi-staging:procedure:stg.usp_conformsupplierpaymentforfact. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L114](../../exports/discovery/sql-wwi-staging-git.jsonl#L114), [sql-wwi-staging-objects.jsonl#L219](../../exports/discovery/sql-wwi-staging-objects.jsonl#L219), [sql-wwi-staging-objects.csv#L220](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L220).
Resolved: reads → sql-wwi-staging:table:stg.apinvoice; reads → sql-wwi-staging:table:stg.payment; reads → sql-wwi-staging:table:stg.supplierpayment; reads → sql-wwi-staging:table:work.paymentmatched; writes → sql-wwi-staging:table:stg.supplierpayment. Unresolved: 9 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-106. Questions: Q-005, Q-008.

## stg.usp_ConformSupplierTransactionForFact

ID: sql-wwi-staging:procedure:stg.usp_conformsuppliertransactionforfact. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L115](../../exports/discovery/sql-wwi-staging-git.jsonl#L115), [sql-wwi-staging-objects.jsonl#L220](../../exports/discovery/sql-wwi-staging-objects.jsonl#L220), [sql-wwi-staging-objects.csv#L221](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L221).
Resolved: reads → sql-wwi-staging:table:stg.apinvoice; reads → sql-wwi-staging:table:stg.suppliertransaction; writes → sql-wwi-staging:table:stg.suppliertransaction. Unresolved: 11 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-042. Questions: Q-005, Q-008.

## stg.usp_ConformTransactionForFact

ID: sql-wwi-staging:procedure:stg.usp_conformtransactionforfact. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L116](../../exports/discovery/sql-wwi-staging-git.jsonl#L116), [sql-wwi-staging-objects.jsonl#L221](../../exports/discovery/sql-wwi-staging-objects.jsonl#L221), [sql-wwi-staging-objects.csv#L222](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L222).
Resolved: reads → sql-wwi-staging:table:stg.customertransaction; reads → sql-wwi-staging:table:stg.suppliertransaction; reads → sql-wwi-staging:table:stg.transaction; writes → sql-wwi-staging:table:stg.transaction. Unresolved: 11 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-079. Questions: Q-005, Q-008.

## stg.usp_ConvertCurrencyAmounts

ID: sql-wwi-staging:procedure:stg.usp_convertcurrencyamounts. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Refactor — High risk or temporal row-by-row procedure; set-oriented refactor for owner review. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L117](../../exports/discovery/sql-wwi-staging-git.jsonl#L117), [sql-wwi-staging-objects.jsonl#L222](../../exports/discovery/sql-wwi-staging-objects.jsonl#L222), [sql-wwi-staging-objects.csv#L223](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L223).
Resolved: reads → sql-wwi-staging:table:ref.currency; reads → sql-wwi-staging:table:ref.fxratedaily; reads → sql-wwi-staging:table:work.currencyconversionscratch; writes → sql-wwi-staging:table:work.currencyconversionscratch. Unresolved: 14 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-078. Questions: Q-005, Q-008.

## stg.usp_DeduplicateCustomer

ID: sql-wwi-staging:procedure:stg.usp_deduplicatecustomer. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L118](../../exports/discovery/sql-wwi-staging-git.jsonl#L118), [sql-wwi-staging-objects.jsonl#L223](../../exports/discovery/sql-wwi-staging-objects.jsonl#L223), [sql-wwi-staging-objects.csv#L224](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L224).
Resolved: reads → sql-wwi-staging:table:stg.customer; reads → sql-wwi-staging:table:stg.customeraddress; reads → sql-wwi-staging:table:work.customerdedup; writes → sql-wwi-staging:table:work.customerdedup. Unresolved: 27 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-100. Questions: Q-005, Q-008.

## stg.usp_DeduplicateOrderLine

ID: sql-wwi-staging:procedure:stg.usp_deduplicateorderline. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L119](../../exports/discovery/sql-wwi-staging-git.jsonl#L119), [sql-wwi-staging-objects.jsonl#L224](../../exports/discovery/sql-wwi-staging-objects.jsonl#L224), [sql-wwi-staging-objects.csv#L225](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L225).
Resolved: reads → sql-wwi-staging:table:stg.orderline; writes → sql-wwi-staging:table:err.rejectedorderline; writes → sql-wwi-staging:table:stg.orderline. Unresolved: 27 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-108. Questions: Q-005, Q-008.

## stg.usp_DeduplicateSupplier

ID: sql-wwi-staging:procedure:stg.usp_deduplicatesupplier. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L120](../../exports/discovery/sql-wwi-staging-git.jsonl#L120), [sql-wwi-staging-objects.jsonl#L225](../../exports/discovery/sql-wwi-staging-objects.jsonl#L225), [sql-wwi-staging-objects.csv#L226](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L226).
Resolved: reads → sql-wwi-staging:table:stg.apinvoice; reads → sql-wwi-staging:table:stg.purchaseorder; reads → sql-wwi-staging:table:stg.supplier; reads → sql-wwi-staging:table:work.supplierdedup; writes → sql-wwi-staging:table:work.supplierdedup. Unresolved: 13 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-041. Questions: Q-005, Q-008.

## stg.usp_NormalizeAddress

ID: sql-wwi-staging:procedure:stg.usp_normalizeaddress. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L121](../../exports/discovery/sql-wwi-staging-git.jsonl#L121), [sql-wwi-staging-objects.jsonl#L226](../../exports/discovery/sql-wwi-staging-objects.jsonl#L226), [sql-wwi-staging-objects.csv#L227](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L227).
Resolved: reads → sql-wwi-staging:table:ref.country; reads → sql-wwi-staging:table:ref.postalformatrule; reads → sql-wwi-staging:table:ref.region; reads → sql-wwi-staging:table:stg.customeraddress; reads → sql-wwi-staging:table:stg.geography; writes → sql-wwi-staging:table:stg.customeraddress; writes → sql-wwi-staging:table:work.customeraddressstandardized. Unresolved: 36 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-095. Questions: Q-005, Q-008.

## stg.usp_NormalizeCustomer

ID: sql-wwi-staging:procedure:stg.usp_normalizecustomer. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L122](../../exports/discovery/sql-wwi-staging-git.jsonl#L122), [sql-wwi-staging-objects.jsonl#L227](../../exports/discovery/sql-wwi-staging-objects.jsonl#L227), [sql-wwi-staging-objects.csv#L228](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L228).
Resolved: reads → sql-wwi-staging:table:ref.region; reads → sql-wwi-staging:table:stg.customer. Unresolved: 11 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-092. Questions: Q-005, Q-008.

## stg.usp_NormalizeSupplier

ID: sql-wwi-staging:procedure:stg.usp_normalizesupplier. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L123](../../exports/discovery/sql-wwi-staging-git.jsonl#L123), [sql-wwi-staging-objects.jsonl#L228](../../exports/discovery/sql-wwi-staging-objects.jsonl#L228), [sql-wwi-staging-objects.csv#L229](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L229).
Resolved: reads → sql-wwi-staging:table:ref.country; reads → sql-wwi-staging:table:ref.region; reads → sql-wwi-staging:table:stg.supplier. Unresolved: 11 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-040. Questions: Q-005, Q-008.

## stg.usp_TranslateSourceCodes

ID: sql-wwi-staging:procedure:stg.usp_translatesourcecodes. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Refactor — High risk or temporal row-by-row procedure; set-oriented refactor for owner review. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L124](../../exports/discovery/sql-wwi-staging-git.jsonl#L124), [sql-wwi-staging-objects.jsonl#L229](../../exports/discovery/sql-wwi-staging-objects.jsonl#L229), [sql-wwi-staging-objects.csv#L230](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L230).
Resolved: none. Unresolved: 16 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-028. Questions: Q-005, Q-008.

## stg.usp_TruncateAndReload_Customer

ID: sql-wwi-staging:procedure:stg.usp_truncateandreload_customer. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L125](../../exports/discovery/sql-wwi-staging-git.jsonl#L125), [sql-wwi-staging-objects.jsonl#L230](../../exports/discovery/sql-wwi-staging-objects.jsonl#L230), [sql-wwi-staging-objects.csv#L231](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L231).
Resolved: reads → sql-wwi-staging:table:err.rejectedcustomer; reads → sql-wwi-staging:table:raw.oraclecustomeraddress; reads → sql-wwi-staging:table:raw.oraclecustomermaster; reads → sql-wwi-staging:table:ref.codecrosswalk; reads → sql-wwi-staging:table:ref.country; reads → sql-wwi-staging:table:ref.region; reads → sql-wwi-staging:table:stg.paymentterms; writes → sql-wwi-staging:table:err.rejectedcustomer; writes → sql-wwi-staging:table:stg.customer. Unresolved: 34 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-062. Questions: Q-005, Q-008.

## stg.usp_TruncateAndReload_Geography

ID: sql-wwi-staging:procedure:stg.usp_truncateandreload_geography. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L126](../../exports/discovery/sql-wwi-staging-git.jsonl#L126), [sql-wwi-staging-objects.jsonl#L231](../../exports/discovery/sql-wwi-staging-objects.jsonl#L231), [sql-wwi-staging-objects.csv#L232](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L232).
Resolved: reads → sql-wwi-staging:table:raw.oraclegeography; reads → sql-wwi-staging:table:ref.country; reads → sql-wwi-staging:table:ref.region; reads → sql-wwi-staging:table:ref.taxjurisdiction; writes → sql-wwi-staging:table:err.rejectedlookupfailure; writes → sql-wwi-staging:table:stg.geography. Unresolved: 12 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-058. Questions: Q-005, Q-008.

## stg.usp_TruncateAndReload_Product

ID: sql-wwi-staging:procedure:stg.usp_truncateandreload_product. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L127](../../exports/discovery/sql-wwi-staging-git.jsonl#L127), [sql-wwi-staging-objects.jsonl#L232](../../exports/discovery/sql-wwi-staging-objects.jsonl#L232), [sql-wwi-staging-objects.csv#L233](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L233).
Resolved: reads → sql-wwi-staging:table:raw.oracleproductmaster; reads → sql-wwi-staging:table:ref.fxratedaily; reads → sql-wwi-staging:table:ref.unitofmeasure; reads → sql-wwi-staging:table:ref.uomconversion; reads → sql-wwi-staging:table:stg.stockitem; reads → sql-wwi-staging:table:work.productcrosswalk; writes → sql-wwi-staging:table:err.rejectedproduct; writes → sql-wwi-staging:table:stg.product. Unresolved: 11 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-077. Questions: Q-005, Q-008.

## stg.usp_TruncateAndReload_Receipt

ID: sql-wwi-staging:procedure:stg.usp_truncateandreload_receipt. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L128](../../exports/discovery/sql-wwi-staging-git.jsonl#L128), [sql-wwi-staging-objects.jsonl#L233](../../exports/discovery/sql-wwi-staging-objects.jsonl#L233), [sql-wwi-staging-objects.csv#L234](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L234).
Resolved: reads → sql-wwi-staging:table:raw.oraclereceiptline; reads → sql-wwi-staging:table:ref.fxratedaily; reads → sql-wwi-staging:table:ref.reasoncode; reads → sql-wwi-staging:table:ref.uomconversion; reads → sql-wwi-staging:table:stg.purchaseorder; reads → sql-wwi-staging:table:stg.purchaseorderline; reads → sql-wwi-staging:table:stg.receipt; writes → sql-wwi-staging:table:err.rejectedlookupfailure; writes → sql-wwi-staging:table:stg.receipt. Unresolved: 13 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-080. Questions: Q-005, Q-008.

## stg.usp_TruncateAndReload_Supplier

ID: sql-wwi-staging:procedure:stg.usp_truncateandreload_supplier. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L129](../../exports/discovery/sql-wwi-staging-git.jsonl#L129), [sql-wwi-staging-objects.jsonl#L234](../../exports/discovery/sql-wwi-staging-objects.jsonl#L234), [sql-wwi-staging-objects.csv#L235](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L235).
Resolved: reads → sql-wwi-staging:table:raw.oraclesuppliermaster; reads → sql-wwi-staging:table:ref.currency; writes → sql-wwi-staging:table:err.rejectedsupplier. Unresolved: 16 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-040. Questions: Q-005, Q-008.

## work.usp_BuildInventoryPositionDaily

ID: sql-wwi-staging:procedure:work.usp_buildinventorypositiondaily. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L130](../../exports/discovery/sql-wwi-staging-git.jsonl#L130), [sql-wwi-staging-objects.jsonl#L257](../../exports/discovery/sql-wwi-staging-objects.jsonl#L257), [sql-wwi-staging-objects.csv#L258](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L258).
Resolved: reads → sql-wwi-staging:table:stg.stockmovement; reads → sql-wwi-staging:table:work.inventorypositiondaily; writes → sql-wwi-staging:table:work.inventorypositiondaily. Unresolved: 15 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-063. Questions: Q-005, Q-008.

## work.usp_BuildProductCrosswalk

ID: sql-wwi-staging:procedure:work.usp_buildproductcrosswalk. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L131](../../exports/discovery/sql-wwi-staging-git.jsonl#L131), [sql-wwi-staging-objects.jsonl#L258](../../exports/discovery/sql-wwi-staging-objects.jsonl#L258), [sql-wwi-staging-objects.csv#L259](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L259).
Resolved: reads → sql-wwi-staging:table:raw.filesuppliercatalog; reads → sql-wwi-staging:table:raw.oracleproductmaster; reads → sql-wwi-staging:table:raw.sqlstockitem; reads → sql-wwi-staging:table:ref.sourcekeycrosswalk; reads → sql-wwi-staging:table:work.productcrosswalk; writes → sql-wwi-staging:table:err.rejectedlookupfailure; writes → sql-wwi-staging:table:work.productcrosswalk. Unresolved: 20 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-059. Questions: Q-005, Q-008.

## work.usp_MatchPaymentsToInvoices

ID: sql-wwi-staging:procedure:work.usp_matchpaymentstoinvoices. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L132](../../exports/discovery/sql-wwi-staging-git.jsonl#L132), [sql-wwi-staging-objects.jsonl#L259](../../exports/discovery/sql-wwi-staging-objects.jsonl#L259), [sql-wwi-staging-objects.csv#L260](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L260).
Resolved: reads → sql-wwi-staging:table:stg.apinvoice; reads → sql-wwi-staging:table:stg.payment; reads → sql-wwi-staging:table:work.paymentmatched; writes → sql-wwi-staging:table:err.rejectedpayment; writes → sql-wwi-staging:table:work.paymentmatched. Unresolved: 34 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-101. Questions: Q-005, Q-008.

## work.usp_QueueLateArrivingDimensions

ID: sql-wwi-staging:procedure:work.usp_queuelatearrivingdimensions. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-staging-git.jsonl#L133](../../exports/discovery/sql-wwi-staging-git.jsonl#L133), [sql-wwi-staging-objects.jsonl#L260](../../exports/discovery/sql-wwi-staging-objects.jsonl#L260), [sql-wwi-staging-objects.csv#L261](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L261).
Resolved: reads → sql-wwi-staging:table:stg.customer; reads → sql-wwi-staging:table:stg.geography; reads → sql-wwi-staging:table:stg.orderline; reads → sql-wwi-staging:table:stg.payment; reads → sql-wwi-staging:table:stg.purchaseorder; reads → sql-wwi-staging:table:stg.saleline; reads → sql-wwi-staging:table:stg.shipment; reads → sql-wwi-staging:table:stg.stockitem; reads → sql-wwi-staging:table:stg.supplier; reads → sql-wwi-staging:table:work.factrekeyqueue; reads → sql-wwi-staging:table:work.latearrivingdimensionqueue; writes → sql-wwi-staging:table:work.factrekeyqueue. Unresolved: 24 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-114. Questions: Q-005, Q-008.

## public

ID: sql-wwi-staging:role:public. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-staging-role_grants.jsonl#L1](../../exports/discovery/sql-wwi-staging-role_grants.jsonl#L1).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_ControlReader

ID: sql-wwi-staging:role:wwi_controlreader. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-staging-git.jsonl#L80](../../exports/discovery/sql-wwi-staging-git.jsonl#L80).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_DataSteward

ID: sql-wwi-staging:role:wwi_datasteward. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-staging-git.jsonl#L79](../../exports/discovery/sql-wwi-staging-git.jsonl#L79).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_StagingLoader

ID: sql-wwi-staging:role:wwi_stagingloader. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-staging-git.jsonl#L77](../../exports/discovery/sql-wwi-staging-git.jsonl#L77).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_StagingReader

ID: sql-wwi-staging:role:wwi_stagingreader. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-staging-git.jsonl#L78](../../exports/discovery/sql-wwi-staging-git.jsonl#L78).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## err.RejectedConstraintViolation

ID: sql-wwi-staging:table:err.rejectedconstraintviolation. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L242](../../exports/discovery/sql-wwi-staging-git.jsonl#L242), [sql-wwi-staging-objects.jsonl#L1](../../exports/discovery/sql-wwi-staging-objects.jsonl#L1), [sql-wwi-staging-row_estimates.jsonl#L1](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L1), [sql-wwi-staging-objects.csv#L2](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L2).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-077. Questions: Q-005, Q-008.

## err.RejectedCustomer

ID: sql-wwi-staging:table:err.rejectedcustomer. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L233](../../exports/discovery/sql-wwi-staging-git.jsonl#L233), [sql-wwi-staging-objects.jsonl#L2](../../exports/discovery/sql-wwi-staging-objects.jsonl#L2), [sql-wwi-staging-row_estimates.jsonl#L2](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L2), [sql-wwi-staging-objects.csv#L3](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L3).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-062. Questions: Q-005, Q-008.

## err.RejectedFileRow

ID: sql-wwi-staging:table:err.rejectedfilerow. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L240](../../exports/discovery/sql-wwi-staging-git.jsonl#L240), [sql-wwi-staging-objects.jsonl#L3](../../exports/discovery/sql-wwi-staging-objects.jsonl#L3), [sql-wwi-staging-row_estimates.jsonl#L3](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L3), [sql-wwi-staging-objects.csv#L4](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L4).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-028. Questions: Q-005, Q-008.

## err.RejectedInvoiceLine

ID: sql-wwi-staging:table:err.rejectedinvoiceline. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L237](../../exports/discovery/sql-wwi-staging-git.jsonl#L237), [sql-wwi-staging-objects.jsonl#L4](../../exports/discovery/sql-wwi-staging-objects.jsonl#L4), [sql-wwi-staging-row_estimates.jsonl#L4](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L4), [sql-wwi-staging-objects.csv#L5](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L5).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-081. Questions: Q-005, Q-008.

## err.RejectedLookupFailure

ID: sql-wwi-staging:table:err.rejectedlookupfailure. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L241](../../exports/discovery/sql-wwi-staging-git.jsonl#L241), [sql-wwi-staging-objects.jsonl#L5](../../exports/discovery/sql-wwi-staging-objects.jsonl#L5), [sql-wwi-staging-row_estimates.jsonl#L5](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L5), [sql-wwi-staging-objects.csv#L6](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L6).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-099. Questions: Q-005, Q-008.

## err.RejectedOrderLine

ID: sql-wwi-staging:table:err.rejectedorderline. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L236](../../exports/discovery/sql-wwi-staging-git.jsonl#L236), [sql-wwi-staging-objects.jsonl#L6](../../exports/discovery/sql-wwi-staging-objects.jsonl#L6), [sql-wwi-staging-row_estimates.jsonl#L6](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L6), [sql-wwi-staging-objects.csv#L7](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L7).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-112. Questions: Q-005, Q-008.

## err.RejectedPayment

ID: sql-wwi-staging:table:err.rejectedpayment. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L238](../../exports/discovery/sql-wwi-staging-git.jsonl#L238), [sql-wwi-staging-objects.jsonl#L7](../../exports/discovery/sql-wwi-staging-objects.jsonl#L7), [sql-wwi-staging-row_estimates.jsonl#L7](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L7), [sql-wwi-staging-objects.csv#L8](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L8).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-105. Questions: Q-005, Q-008.

## err.RejectedProduct

ID: sql-wwi-staging:table:err.rejectedproduct. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L235](../../exports/discovery/sql-wwi-staging-git.jsonl#L235), [sql-wwi-staging-objects.jsonl#L8](../../exports/discovery/sql-wwi-staging-objects.jsonl#L8), [sql-wwi-staging-row_estimates.jsonl#L8](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L8), [sql-wwi-staging-objects.csv#L9](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L9).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-092. Questions: Q-005, Q-008.

## err.RejectedShipment

ID: sql-wwi-staging:table:err.rejectedshipment. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L239](../../exports/discovery/sql-wwi-staging-git.jsonl#L239), [sql-wwi-staging-objects.jsonl#L9](../../exports/discovery/sql-wwi-staging-objects.jsonl#L9), [sql-wwi-staging-row_estimates.jsonl#L9](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L9), [sql-wwi-staging-objects.csv#L10](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L10).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-099. Questions: Q-005, Q-008.

## err.RejectedSupplier

ID: sql-wwi-staging:table:err.rejectedsupplier. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L234](../../exports/discovery/sql-wwi-staging-git.jsonl#L234), [sql-wwi-staging-objects.jsonl#L10](../../exports/discovery/sql-wwi-staging-objects.jsonl#L10), [sql-wwi-staging-row_estimates.jsonl#L10](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L10), [sql-wwi-staging-objects.csv#L11](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L11).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-058. Questions: Q-005, Q-008.

## etl.ArchiveExpiryList

ID: sql-wwi-staging:table:etl.archiveexpirylist. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L27](../../exports/discovery/sql-wwi-staging-git.jsonl#L27), [sql-wwi-staging-objects.jsonl#L15](../../exports/discovery/sql-wwi-staging-objects.jsonl#L15), [sql-wwi-staging-row_estimates.jsonl#L11](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L11), [sql-wwi-staging-objects.csv#L16](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L16).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-028. Questions: Q-005, Q-008.

## etl.Batch

ID: sql-wwi-staging:table:etl.batch. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L2](../../exports/discovery/sql-wwi-staging-git.jsonl#L2), [sql-wwi-staging-objects.jsonl#L16](../../exports/discovery/sql-wwi-staging-objects.jsonl#L16), [sql-wwi-staging-row_estimates.jsonl#L12](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L12), [sql-wwi-staging-objects.csv#L17](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L17).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-065. Questions: Q-005, Q-008.

## etl.BatchArchive

ID: sql-wwi-staging:table:etl.batcharchive. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L19](../../exports/discovery/sql-wwi-staging-git.jsonl#L19), [sql-wwi-staging-objects.jsonl#L17](../../exports/discovery/sql-wwi-staging-objects.jsonl#L17), [sql-wwi-staging-row_estimates.jsonl#L13](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L13), [sql-wwi-staging-objects.csv#L18](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L18).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-028. Questions: Q-005, Q-008.

## etl.BatchHold

ID: sql-wwi-staging:table:etl.batchhold. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L17](../../exports/discovery/sql-wwi-staging-git.jsonl#L17), [sql-wwi-staging-objects.jsonl#L18](../../exports/discovery/sql-wwi-staging-objects.jsonl#L18), [sql-wwi-staging-row_estimates.jsonl#L14](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L14), [sql-wwi-staging-objects.csv#L19](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L19).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-028. Questions: Q-005, Q-008.

## etl.BatchStep

ID: sql-wwi-staging:table:etl.batchstep. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L3](../../exports/discovery/sql-wwi-staging-git.jsonl#L3), [sql-wwi-staging-objects.jsonl#L19](../../exports/discovery/sql-wwi-staging-objects.jsonl#L19), [sql-wwi-staging-row_estimates.jsonl#L15](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L15), [sql-wwi-staging-objects.csv#L20](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L20).
Resolved: depends_on → sql-wwi-staging:table:etl.batch; reads → sql-wwi-staging:table:etl.batch. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-065. Questions: Q-005, Q-008.

## etl.BatchStepRerunRequest

ID: sql-wwi-staging:table:etl.batchsteprerunrequest. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L18](../../exports/discovery/sql-wwi-staging-git.jsonl#L18), [sql-wwi-staging-objects.jsonl#L20](../../exports/discovery/sql-wwi-staging-objects.jsonl#L20), [sql-wwi-staging-row_estimates.jsonl#L16](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L16), [sql-wwi-staging-objects.csv#L21](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L21).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-028. Questions: Q-005, Q-008.

## etl.Configuration

ID: sql-wwi-staging:table:etl.configuration. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L9](../../exports/discovery/sql-wwi-staging-git.jsonl#L9), [sql-wwi-staging-objects.jsonl#L21](../../exports/discovery/sql-wwi-staging-objects.jsonl#L21), [sql-wwi-staging-row_estimates.jsonl#L17](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L17), [sql-wwi-staging-objects.csv#L22](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L22).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-031. Questions: Q-005, Q-008.

## etl.ControlPurgeAudit

ID: sql-wwi-staging:table:etl.controlpurgeaudit. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L50](../../exports/discovery/sql-wwi-staging-git.jsonl#L50), [sql-wwi-staging-objects.jsonl#L22](../../exports/discovery/sql-wwi-staging-objects.jsonl#L22), [sql-wwi-staging-row_estimates.jsonl#L18](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L18), [sql-wwi-staging-objects.csv#L23](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L23).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-065. Questions: Q-005, Q-008.

## etl.DataQualityResult

ID: sql-wwi-staging:table:etl.dataqualityresult. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L13](../../exports/discovery/sql-wwi-staging-git.jsonl#L13), [sql-wwi-staging-objects.jsonl#L23](../../exports/discovery/sql-wwi-staging-objects.jsonl#L23), [sql-wwi-staging-row_estimates.jsonl#L19](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L19), [sql-wwi-staging-objects.csv#L24](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L24).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-065. Questions: Q-005, Q-008.

## etl.DataQualityRule

ID: sql-wwi-staging:table:etl.dataqualityrule. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L12](../../exports/discovery/sql-wwi-staging-git.jsonl#L12), [sql-wwi-staging-objects.jsonl#L24](../../exports/discovery/sql-wwi-staging-objects.jsonl#L24), [sql-wwi-staging-row_estimates.jsonl#L20](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L20), [sql-wwi-staging-objects.csv#L25](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L25).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-030. Questions: Q-005, Q-008.

## etl.DataQualityRuleException

ID: sql-wwi-staging:table:etl.dataqualityruleexception. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L14](../../exports/discovery/sql-wwi-staging-git.jsonl#L14), [sql-wwi-staging-objects.jsonl#L25](../../exports/discovery/sql-wwi-staging-objects.jsonl#L25), [sql-wwi-staging-row_estimates.jsonl#L21](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L21), [sql-wwi-staging-objects.csv#L26](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L26).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-028. Questions: Q-005, Q-008.

## etl.ErrorLog

ID: sql-wwi-staging:table:etl.errorlog. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L7](../../exports/discovery/sql-wwi-staging-git.jsonl#L7), [sql-wwi-staging-objects.jsonl#L26](../../exports/discovery/sql-wwi-staging-objects.jsonl#L26), [sql-wwi-staging-row_estimates.jsonl#L22](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L22), [sql-wwi-staging-objects.csv#L27](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L27).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-065. Questions: Q-005, Q-008.

## etl.FactRekeyQueue

ID: sql-wwi-staging:table:etl.factrekeyqueue. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L34](../../exports/discovery/sql-wwi-staging-git.jsonl#L34), [sql-wwi-staging-objects.jsonl#L27](../../exports/discovery/sql-wwi-staging-objects.jsonl#L27), [sql-wwi-staging-row_estimates.jsonl#L23](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L23), [sql-wwi-staging-objects.csv#L28](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L28).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-028. Questions: Q-005, Q-008.

## etl.FileControlTotal

ID: sql-wwi-staging:table:etl.filecontroltotal. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L26](../../exports/discovery/sql-wwi-staging-git.jsonl#L26), [sql-wwi-staging-objects.jsonl#L28](../../exports/discovery/sql-wwi-staging-objects.jsonl#L28), [sql-wwi-staging-row_estimates.jsonl#L24](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L24), [sql-wwi-staging-objects.csv#L29](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L29).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-028. Questions: Q-005, Q-008.

## etl.FileIngestionLog

ID: sql-wwi-staging:table:etl.fileingestionlog. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L25](../../exports/discovery/sql-wwi-staging-git.jsonl#L25), [sql-wwi-staging-objects.jsonl#L29](../../exports/discovery/sql-wwi-staging-objects.jsonl#L29), [sql-wwi-staging-row_estimates.jsonl#L25](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L25), [sql-wwi-staging-objects.csv#L30](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L30).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-027. Questions: Q-005, Q-008.

## etl.FxRateAvailability

ID: sql-wwi-staging:table:etl.fxrateavailability. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L32](../../exports/discovery/sql-wwi-staging-git.jsonl#L32), [sql-wwi-staging-objects.jsonl#L30](../../exports/discovery/sql-wwi-staging-objects.jsonl#L30), [sql-wwi-staging-row_estimates.jsonl#L26](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L26), [sql-wwi-staging-objects.csv#L31](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L31).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-027. Questions: Q-005, Q-008.

## etl.InboundFileRegister

ID: sql-wwi-staging:table:etl.inboundfileregister. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L24](../../exports/discovery/sql-wwi-staging-git.jsonl#L24), [sql-wwi-staging-objects.jsonl#L31](../../exports/discovery/sql-wwi-staging-objects.jsonl#L31), [sql-wwi-staging-row_estimates.jsonl#L27](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L27), [sql-wwi-staging-objects.csv#L32](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L32).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-027. Questions: Q-005, Q-008.

## etl.LoadVolumeHistory

ID: sql-wwi-staging:table:etl.loadvolumehistory. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L23](../../exports/discovery/sql-wwi-staging-git.jsonl#L23), [sql-wwi-staging-objects.jsonl#L32](../../exports/discovery/sql-wwi-staging-objects.jsonl#L32), [sql-wwi-staging-row_estimates.jsonl#L28](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L28), [sql-wwi-staging-objects.csv#L33](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L33).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-027. Questions: Q-005, Q-008.

## etl.MaintenanceLog

ID: sql-wwi-staging:table:etl.maintenancelog. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L20](../../exports/discovery/sql-wwi-staging-git.jsonl#L20), [sql-wwi-staging-objects.jsonl#L33](../../exports/discovery/sql-wwi-staging-objects.jsonl#L33), [sql-wwi-staging-row_estimates.jsonl#L29](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L29), [sql-wwi-staging-objects.csv#L34](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L34).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-027. Questions: Q-005, Q-008.

## etl.OperatorNotification

ID: sql-wwi-staging:table:etl.operatornotification. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L16](../../exports/discovery/sql-wwi-staging-git.jsonl#L16), [sql-wwi-staging-objects.jsonl#L34](../../exports/discovery/sql-wwi-staging-objects.jsonl#L34), [sql-wwi-staging-row_estimates.jsonl#L30](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L30), [sql-wwi-staging-objects.csv#L35](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L35).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-027. Questions: Q-005, Q-008.

## etl.PackageDependency

ID: sql-wwi-staging:table:etl.packagedependency. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L11](../../exports/discovery/sql-wwi-staging-git.jsonl#L11), [sql-wwi-staging-objects.jsonl#L35](../../exports/discovery/sql-wwi-staging-objects.jsonl#L35), [sql-wwi-staging-row_estimates.jsonl#L31](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L31), [sql-wwi-staging-objects.csv#L36](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L36).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-027. Questions: Q-005, Q-008.

## etl.PackageExecution

ID: sql-wwi-staging:table:etl.packageexecution. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L4](../../exports/discovery/sql-wwi-staging-git.jsonl#L4), [sql-wwi-staging-objects.jsonl#L36](../../exports/discovery/sql-wwi-staging-objects.jsonl#L36), [sql-wwi-staging-row_estimates.jsonl#L32](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L32), [sql-wwi-staging-objects.csv#L37](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L37).
Resolved: depends_on → sql-wwi-staging:table:etl.batch; depends_on → sql-wwi-staging:table:etl.batchstep; reads → sql-wwi-staging:table:etl.batch; reads → sql-wwi-staging:table:etl.batchstep. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-065. Questions: Q-005, Q-008.

## etl.PreflightResult

ID: sql-wwi-staging:table:etl.preflightresult. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L22](../../exports/discovery/sql-wwi-staging-git.jsonl#L22), [sql-wwi-staging-objects.jsonl#L37](../../exports/discovery/sql-wwi-staging-objects.jsonl#L37), [sql-wwi-staging-row_estimates.jsonl#L33](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L33), [sql-wwi-staging-objects.csv#L38](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L38).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-027. Questions: Q-005, Q-008.

## etl.PurgeAudit

ID: sql-wwi-staging:table:etl.purgeaudit. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L21](../../exports/discovery/sql-wwi-staging-git.jsonl#L21), [sql-wwi-staging-objects.jsonl#L38](../../exports/discovery/sql-wwi-staging-objects.jsonl#L38), [sql-wwi-staging-row_estimates.jsonl#L34](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L34), [sql-wwi-staging-objects.csv#L39](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L39).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-027. Questions: Q-005, Q-008.

## etl.ReconciliationExemption

ID: sql-wwi-staging:table:etl.reconciliationexemption. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L10](../../exports/discovery/sql-wwi-staging-git.jsonl#L10), [sql-wwi-staging-objects.jsonl#L39](../../exports/discovery/sql-wwi-staging-objects.jsonl#L39), [sql-wwi-staging-row_estimates.jsonl#L35](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L35), [sql-wwi-staging-objects.csv#L40](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L40).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-030. Questions: Q-005, Q-008.

## etl.ReconciliationResult

ID: sql-wwi-staging:table:etl.reconciliationresult. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L15](../../exports/discovery/sql-wwi-staging-git.jsonl#L15), [sql-wwi-staging-objects.jsonl#L40](../../exports/discovery/sql-wwi-staging-objects.jsonl#L40), [sql-wwi-staging-row_estimates.jsonl#L36](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L36), [sql-wwi-staging-objects.csv#L41](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L41).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-027. Questions: Q-005, Q-008.

## etl.RegionPeriodStatus

ID: sql-wwi-staging:table:etl.regionperiodstatus. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L31](../../exports/discovery/sql-wwi-staging-git.jsonl#L31), [sql-wwi-staging-objects.jsonl#L41](../../exports/discovery/sql-wwi-staging-objects.jsonl#L41), [sql-wwi-staging-row_estimates.jsonl#L37](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L37), [sql-wwi-staging-objects.csv#L42](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L42).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-027. Questions: Q-005, Q-008.

## etl.RejectedRecord

ID: sql-wwi-staging:table:etl.rejectedrecord. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L8](../../exports/discovery/sql-wwi-staging-git.jsonl#L8), [sql-wwi-staging-objects.jsonl#L42](../../exports/discovery/sql-wwi-staging-objects.jsonl#L42), [sql-wwi-staging-row_estimates.jsonl#L38](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L38), [sql-wwi-staging-objects.csv#L43](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L43).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-065. Questions: Q-005, Q-008.

## etl.RejectedRecordStaging

ID: sql-wwi-staging:table:etl.rejectedrecordstaging. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L47](../../exports/discovery/sql-wwi-staging-git.jsonl#L47), [sql-wwi-staging-objects.jsonl#L43](../../exports/discovery/sql-wwi-staging-objects.jsonl#L43), [sql-wwi-staging-row_estimates.jsonl#L39](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L39), [sql-wwi-staging-objects.csv#L44](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L44).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-065. Questions: Q-005, Q-008.

## etl.RequiredConfigurationKey

ID: sql-wwi-staging:table:etl.requiredconfigurationkey. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L30](../../exports/discovery/sql-wwi-staging-git.jsonl#L30), [sql-wwi-staging-objects.jsonl#L44](../../exports/discovery/sql-wwi-staging-objects.jsonl#L44), [sql-wwi-staging-row_estimates.jsonl#L40](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L40), [sql-wwi-staging-objects.csv#L45](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L45).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-027. Questions: Q-005, Q-008.

## etl.RowCountAudit

ID: sql-wwi-staging:table:etl.rowcountaudit. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L6](../../exports/discovery/sql-wwi-staging-git.jsonl#L6), [sql-wwi-staging-objects.jsonl#L45](../../exports/discovery/sql-wwi-staging-objects.jsonl#L45), [sql-wwi-staging-row_estimates.jsonl#L41](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L41), [sql-wwi-staging-objects.csv#L46](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L46).
Resolved: depends_on → sql-wwi-staging:table:etl.packageexecution; reads → sql-wwi-staging:table:etl.packageexecution. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-065. Questions: Q-005, Q-008.

## etl.RowCountTolerance

ID: sql-wwi-staging:table:etl.rowcounttolerance. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L29](../../exports/discovery/sql-wwi-staging-git.jsonl#L29), [sql-wwi-staging-objects.jsonl#L46](../../exports/discovery/sql-wwi-staging-objects.jsonl#L46), [sql-wwi-staging-row_estimates.jsonl#L42](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L42), [sql-wwi-staging-objects.csv#L47](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L47).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-027. Questions: Q-005, Q-008.

## etl.SourceSystem

ID: sql-wwi-staging:table:etl.sourcesystem. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L1](../../exports/discovery/sql-wwi-staging-git.jsonl#L1), [sql-wwi-staging-objects.jsonl#L47](../../exports/discovery/sql-wwi-staging-objects.jsonl#L47), [sql-wwi-staging-row_estimates.jsonl#L43](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L43), [sql-wwi-staging-objects.csv#L48](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L48).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-027. Questions: Q-005, Q-008.

## etl.StagingTableRegister

ID: sql-wwi-staging:table:etl.stagingtableregister. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L28](../../exports/discovery/sql-wwi-staging-git.jsonl#L28), [sql-wwi-staging-objects.jsonl#L48](../../exports/discovery/sql-wwi-staging-objects.jsonl#L48), [sql-wwi-staging-row_estimates.jsonl#L44](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L44), [sql-wwi-staging-objects.csv#L49](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L49).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-027. Questions: Q-005, Q-008.

## etl.SupplierScoringWeight

ID: sql-wwi-staging:table:etl.supplierscoringweight. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L33](../../exports/discovery/sql-wwi-staging-git.jsonl#L33), [sql-wwi-staging-objects.jsonl#L49](../../exports/discovery/sql-wwi-staging-objects.jsonl#L49), [sql-wwi-staging-row_estimates.jsonl#L45](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L45), [sql-wwi-staging-objects.csv#L50](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L50).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-027. Questions: Q-005, Q-008.

## etl.Watermark

ID: sql-wwi-staging:table:etl.watermark. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L5](../../exports/discovery/sql-wwi-staging-git.jsonl#L5), [sql-wwi-staging-objects.jsonl#L76](../../exports/discovery/sql-wwi-staging-objects.jsonl#L76), [sql-wwi-staging-row_estimates.jsonl#L46](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L46), [sql-wwi-staging-objects.csv#L77](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L77).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-050. Questions: Q-005, Q-008.

## raw.FileCarrierScan

ID: sql-wwi-staging:table:raw.filecarrierscan. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L165](../../exports/discovery/sql-wwi-staging-git.jsonl#L165), [sql-wwi-staging-objects.jsonl#L77](../../exports/discovery/sql-wwi-staging-objects.jsonl#L77), [sql-wwi-staging-row_estimates.jsonl#L47](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L47), [sql-wwi-staging-objects.csv#L78](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L78).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-029. Questions: Q-005, Q-008.

## raw.FileFxOverride

ID: sql-wwi-staging:table:raw.filefxoverride. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L167](../../exports/discovery/sql-wwi-staging-git.jsonl#L167), [sql-wwi-staging-objects.jsonl#L78](../../exports/discovery/sql-wwi-staging-objects.jsonl#L78), [sql-wwi-staging-row_estimates.jsonl#L48](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L48), [sql-wwi-staging-objects.csv#L79](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L79).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-027. Questions: Q-005, Q-008.

## raw.FilePartnerSales

ID: sql-wwi-staging:table:raw.filepartnersales. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L164](../../exports/discovery/sql-wwi-staging-git.jsonl#L164), [sql-wwi-staging-objects.jsonl#L79](../../exports/discovery/sql-wwi-staging-objects.jsonl#L79), [sql-wwi-staging-row_estimates.jsonl#L49](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L49), [sql-wwi-staging-objects.csv#L80](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L80).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-027. Questions: Q-005, Q-008.

## raw.FileSupplierCatalog

ID: sql-wwi-staging:table:raw.filesuppliercatalog. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L166](../../exports/discovery/sql-wwi-staging-git.jsonl#L166), [sql-wwi-staging-objects.jsonl#L80](../../exports/discovery/sql-wwi-staging-objects.jsonl#L80), [sql-wwi-staging-row_estimates.jsonl#L50](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L50), [sql-wwi-staging-objects.csv#L81](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L81).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-028. Questions: Q-005, Q-008.

## raw.OracleApInvoiceHdr

ID: sql-wwi-staging:table:raw.oracleapinvoicehdr. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L141](../../exports/discovery/sql-wwi-staging-git.jsonl#L141), [sql-wwi-staging-objects.jsonl#L81](../../exports/discovery/sql-wwi-staging-objects.jsonl#L81), [sql-wwi-staging-row_estimates.jsonl#L51](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L51), [sql-wwi-staging-objects.csv#L82](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L82).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-029. Questions: Q-005, Q-008.

## raw.OracleApInvoiceLine

ID: sql-wwi-staging:table:raw.oracleapinvoiceline. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L142](../../exports/discovery/sql-wwi-staging-git.jsonl#L142), [sql-wwi-staging-objects.jsonl#L82](../../exports/discovery/sql-wwi-staging-objects.jsonl#L82), [sql-wwi-staging-row_estimates.jsonl#L52](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L52), [sql-wwi-staging-objects.csv#L83](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L83).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-027. Questions: Q-005, Q-008.

## raw.OracleApPayment

ID: sql-wwi-staging:table:raw.oracleappayment. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L143](../../exports/discovery/sql-wwi-staging-git.jsonl#L143), [sql-wwi-staging-objects.jsonl#L83](../../exports/discovery/sql-wwi-staging-objects.jsonl#L83), [sql-wwi-staging-row_estimates.jsonl#L53](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L53), [sql-wwi-staging-objects.csv#L84](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L84).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-029. Questions: Q-005, Q-008.

## raw.OracleCostCenter

ID: sql-wwi-staging:table:raw.oraclecostcenter. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L145](../../exports/discovery/sql-wwi-staging-git.jsonl#L145), [sql-wwi-staging-objects.jsonl#L84](../../exports/discovery/sql-wwi-staging-objects.jsonl#L84), [sql-wwi-staging-row_estimates.jsonl#L54](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L54), [sql-wwi-staging-objects.csv#L85](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L85).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-027. Questions: Q-005, Q-008.

## raw.OracleCurrency

ID: sql-wwi-staging:table:raw.oraclecurrency. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L146](../../exports/discovery/sql-wwi-staging-git.jsonl#L146), [sql-wwi-staging-objects.jsonl#L85](../../exports/discovery/sql-wwi-staging-objects.jsonl#L85), [sql-wwi-staging-row_estimates.jsonl#L55](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L55), [sql-wwi-staging-objects.csv#L86](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L86).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-030. Questions: Q-005, Q-008.

## raw.OracleCustomerAddress

ID: sql-wwi-staging:table:raw.oraclecustomeraddress. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L135](../../exports/discovery/sql-wwi-staging-git.jsonl#L135), [sql-wwi-staging-objects.jsonl#L86](../../exports/discovery/sql-wwi-staging-objects.jsonl#L86), [sql-wwi-staging-row_estimates.jsonl#L56](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L56), [sql-wwi-staging-objects.csv#L87](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L87).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-028. Questions: Q-005, Q-008.

## raw.OracleCustomerMaster

ID: sql-wwi-staging:table:raw.oraclecustomermaster. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L134](../../exports/discovery/sql-wwi-staging-git.jsonl#L134), [sql-wwi-staging-objects.jsonl#L87](../../exports/discovery/sql-wwi-staging-objects.jsonl#L87), [sql-wwi-staging-row_estimates.jsonl#L57](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L57), [sql-wwi-staging-objects.csv#L88](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L88).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-029. Questions: Q-005, Q-008.

## raw.OracleFxRate

ID: sql-wwi-staging:table:raw.oraclefxrate. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L147](../../exports/discovery/sql-wwi-staging-git.jsonl#L147), [sql-wwi-staging-objects.jsonl#L88](../../exports/discovery/sql-wwi-staging-objects.jsonl#L88), [sql-wwi-staging-row_estimates.jsonl#L58](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L58), [sql-wwi-staging-objects.csv#L89](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L89).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-030. Questions: Q-005, Q-008.

## raw.OracleGeography

ID: sql-wwi-staging:table:raw.oraclegeography. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L150](../../exports/discovery/sql-wwi-staging-git.jsonl#L150), [sql-wwi-staging-objects.jsonl#L89](../../exports/discovery/sql-wwi-staging-objects.jsonl#L89), [sql-wwi-staging-row_estimates.jsonl#L59](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L59), [sql-wwi-staging-objects.csv#L90](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L90).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-030. Questions: Q-005, Q-008.

## raw.OracleGlJournalLine

ID: sql-wwi-staging:table:raw.oraclegljournalline. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L144](../../exports/discovery/sql-wwi-staging-git.jsonl#L144), [sql-wwi-staging-objects.jsonl#L90](../../exports/discovery/sql-wwi-staging-objects.jsonl#L90), [sql-wwi-staging-row_estimates.jsonl#L60](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L60), [sql-wwi-staging-objects.csv#L91](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L91).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-026. Questions: Q-005, Q-008.

## raw.OraclePaymentTerms

ID: sql-wwi-staging:table:raw.oraclepaymentterms. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L149](../../exports/discovery/sql-wwi-staging-git.jsonl#L149), [sql-wwi-staging-objects.jsonl#L91](../../exports/discovery/sql-wwi-staging-objects.jsonl#L91), [sql-wwi-staging-row_estimates.jsonl#L61](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L61), [sql-wwi-staging-objects.csv#L92](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L92).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-026. Questions: Q-005, Q-008.

## raw.OracleProductMaster

ID: sql-wwi-staging:table:raw.oracleproductmaster. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L137](../../exports/discovery/sql-wwi-staging-git.jsonl#L137), [sql-wwi-staging-objects.jsonl#L92](../../exports/discovery/sql-wwi-staging-objects.jsonl#L92), [sql-wwi-staging-row_estimates.jsonl#L62](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L62), [sql-wwi-staging-objects.csv#L93](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L93).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-029. Questions: Q-005, Q-008.

## raw.OraclePurchaseOrderHdr

ID: sql-wwi-staging:table:raw.oraclepurchaseorderhdr. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L138](../../exports/discovery/sql-wwi-staging-git.jsonl#L138), [sql-wwi-staging-objects.jsonl#L93](../../exports/discovery/sql-wwi-staging-objects.jsonl#L93), [sql-wwi-staging-row_estimates.jsonl#L63](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L63), [sql-wwi-staging-objects.csv#L94](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L94).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-029. Questions: Q-005, Q-008.

## raw.OraclePurchaseOrderLine

ID: sql-wwi-staging:table:raw.oraclepurchaseorderline. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L139](../../exports/discovery/sql-wwi-staging-git.jsonl#L139), [sql-wwi-staging-objects.jsonl#L94](../../exports/discovery/sql-wwi-staging-objects.jsonl#L94), [sql-wwi-staging-row_estimates.jsonl#L64](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L64), [sql-wwi-staging-objects.csv#L95](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L95).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-026. Questions: Q-005, Q-008.

## raw.OracleReceiptLine

ID: sql-wwi-staging:table:raw.oraclereceiptline. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L140](../../exports/discovery/sql-wwi-staging-git.jsonl#L140), [sql-wwi-staging-objects.jsonl#L95](../../exports/discovery/sql-wwi-staging-objects.jsonl#L95), [sql-wwi-staging-row_estimates.jsonl#L65](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L65), [sql-wwi-staging-objects.csv#L96](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L96).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-029. Questions: Q-005, Q-008.

## raw.OracleSupplierMaster

ID: sql-wwi-staging:table:raw.oraclesuppliermaster. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L136](../../exports/discovery/sql-wwi-staging-git.jsonl#L136), [sql-wwi-staging-objects.jsonl#L96](../../exports/discovery/sql-wwi-staging-objects.jsonl#L96), [sql-wwi-staging-row_estimates.jsonl#L66](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L66), [sql-wwi-staging-objects.csv#L97](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L97).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-029. Questions: Q-005, Q-008.

## raw.OracleTaxRate

ID: sql-wwi-staging:table:raw.oracletaxrate. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L148](../../exports/discovery/sql-wwi-staging-git.jsonl#L148), [sql-wwi-staging-objects.jsonl#L97](../../exports/discovery/sql-wwi-staging-objects.jsonl#L97), [sql-wwi-staging-row_estimates.jsonl#L67](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L67), [sql-wwi-staging-objects.csv#L98](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L98).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-029. Questions: Q-005, Q-008.

## raw.OracleVendorContract

ID: sql-wwi-staging:table:raw.oraclevendorcontract. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L151](../../exports/discovery/sql-wwi-staging-git.jsonl#L151), [sql-wwi-staging-objects.jsonl#L98](../../exports/discovery/sql-wwi-staging-objects.jsonl#L98), [sql-wwi-staging-row_estimates.jsonl#L68](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L68), [sql-wwi-staging-objects.csv#L99](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L99).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-026. Questions: Q-005, Q-008.

## raw.SqlCreditNote

ID: sql-wwi-staging:table:raw.sqlcreditnote. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L161](../../exports/discovery/sql-wwi-staging-git.jsonl#L161), [sql-wwi-staging-objects.jsonl#L99](../../exports/discovery/sql-wwi-staging-objects.jsonl#L99), [sql-wwi-staging-row_estimates.jsonl#L69](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L69), [sql-wwi-staging-objects.csv#L100](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L100).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-029. Questions: Q-005, Q-008.

## raw.SqlInvoice

ID: sql-wwi-staging:table:raw.sqlinvoice. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L154](../../exports/discovery/sql-wwi-staging-git.jsonl#L154), [sql-wwi-staging-objects.jsonl#L100](../../exports/discovery/sql-wwi-staging-objects.jsonl#L100), [sql-wwi-staging-row_estimates.jsonl#L70](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L70), [sql-wwi-staging-objects.csv#L101](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L101).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-026. Questions: Q-005, Q-008.

## raw.SqlInvoiceLine

ID: sql-wwi-staging:table:raw.sqlinvoiceline. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L155](../../exports/discovery/sql-wwi-staging-git.jsonl#L155), [sql-wwi-staging-objects.jsonl#L101](../../exports/discovery/sql-wwi-staging-objects.jsonl#L101), [sql-wwi-staging-row_estimates.jsonl#L71](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L71), [sql-wwi-staging-objects.csv#L102](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L102).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-029. Questions: Q-005, Q-008.

## raw.SqlLoyaltyLedger

ID: sql-wwi-staging:table:raw.sqlloyaltyledger. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L162](../../exports/discovery/sql-wwi-staging-git.jsonl#L162), [sql-wwi-staging-objects.jsonl#L102](../../exports/discovery/sql-wwi-staging-objects.jsonl#L102), [sql-wwi-staging-row_estimates.jsonl#L72](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L72), [sql-wwi-staging-objects.csv#L103](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L103).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-028. Questions: Q-005, Q-008.

## raw.SqlOrder

ID: sql-wwi-staging:table:raw.sqlorder. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L152](../../exports/discovery/sql-wwi-staging-git.jsonl#L152), [sql-wwi-staging-objects.jsonl#L103](../../exports/discovery/sql-wwi-staging-objects.jsonl#L103), [sql-wwi-staging-row_estimates.jsonl#L73](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L73), [sql-wwi-staging-objects.csv#L104](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L104).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-029. Questions: Q-005, Q-008.

## raw.SqlOrderLine

ID: sql-wwi-staging:table:raw.sqlorderline. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L153](../../exports/discovery/sql-wwi-staging-git.jsonl#L153), [sql-wwi-staging-objects.jsonl#L104](../../exports/discovery/sql-wwi-staging-objects.jsonl#L104), [sql-wwi-staging-row_estimates.jsonl#L74](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L74), [sql-wwi-staging-objects.csv#L105](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L105).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-029. Questions: Q-005, Q-008.

## raw.SqlReturnLine

ID: sql-wwi-staging:table:raw.sqlreturnline. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L160](../../exports/discovery/sql-wwi-staging-git.jsonl#L160), [sql-wwi-staging-objects.jsonl#L105](../../exports/discovery/sql-wwi-staging-objects.jsonl#L105), [sql-wwi-staging-row_estimates.jsonl#L75](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L75), [sql-wwi-staging-objects.csv#L106](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L106).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-030. Questions: Q-005, Q-008.

## raw.SqlShipment

ID: sql-wwi-staging:table:raw.sqlshipment. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L158](../../exports/discovery/sql-wwi-staging-git.jsonl#L158), [sql-wwi-staging-objects.jsonl#L106](../../exports/discovery/sql-wwi-staging-objects.jsonl#L106), [sql-wwi-staging-row_estimates.jsonl#L76](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L76), [sql-wwi-staging-objects.csv#L107](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L107).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-029. Questions: Q-005, Q-008.

## raw.SqlShipmentLine

ID: sql-wwi-staging:table:raw.sqlshipmentline. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L159](../../exports/discovery/sql-wwi-staging-git.jsonl#L159), [sql-wwi-staging-objects.jsonl#L107](../../exports/discovery/sql-wwi-staging-objects.jsonl#L107), [sql-wwi-staging-row_estimates.jsonl#L77](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L77), [sql-wwi-staging-objects.csv#L108](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L108).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-028. Questions: Q-005, Q-008.

## raw.SqlStockItem

ID: sql-wwi-staging:table:raw.sqlstockitem. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L156](../../exports/discovery/sql-wwi-staging-git.jsonl#L156), [sql-wwi-staging-objects.jsonl#L108](../../exports/discovery/sql-wwi-staging-objects.jsonl#L108), [sql-wwi-staging-row_estimates.jsonl#L78](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L78), [sql-wwi-staging-objects.csv#L109](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L109).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-028. Questions: Q-005, Q-008.

## raw.SqlStockMovement

ID: sql-wwi-staging:table:raw.sqlstockmovement. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L157](../../exports/discovery/sql-wwi-staging-git.jsonl#L157), [sql-wwi-staging-objects.jsonl#L109](../../exports/discovery/sql-wwi-staging-objects.jsonl#L109), [sql-wwi-staging-row_estimates.jsonl#L79](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L79), [sql-wwi-staging-objects.csv#L110](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L110).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-029. Questions: Q-005, Q-008.

## raw.SqlWebSession

ID: sql-wwi-staging:table:raw.sqlwebsession. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L163](../../exports/discovery/sql-wwi-staging-git.jsonl#L163), [sql-wwi-staging-objects.jsonl#L110](../../exports/discovery/sql-wwi-staging-objects.jsonl#L110), [sql-wwi-staging-row_estimates.jsonl#L80](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L80), [sql-wwi-staging-objects.csv#L111](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L111).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-026. Questions: Q-005, Q-008.

## ref.CodeCrosswalk

ID: sql-wwi-staging:table:ref.codecrosswalk. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L252](../../exports/discovery/sql-wwi-staging-git.jsonl#L252), [sql-wwi-staging-objects.jsonl#L111](../../exports/discovery/sql-wwi-staging-objects.jsonl#L111), [sql-wwi-staging-row_estimates.jsonl#L81](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L81), [sql-wwi-staging-objects.csv#L112](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L112).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-049. Questions: Q-005, Q-008.

## ref.Country

ID: sql-wwi-staging:table:ref.country. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L244](../../exports/discovery/sql-wwi-staging-git.jsonl#L244), [sql-wwi-staging-objects.jsonl#L112](../../exports/discovery/sql-wwi-staging-objects.jsonl#L112), [sql-wwi-staging-row_estimates.jsonl#L82](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L82), [sql-wwi-staging-objects.csv#L113](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L113).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-030. Questions: Q-005, Q-008.

## ref.Currency

ID: sql-wwi-staging:table:ref.currency. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L245](../../exports/discovery/sql-wwi-staging-git.jsonl#L245), [sql-wwi-staging-objects.jsonl#L113](../../exports/discovery/sql-wwi-staging-objects.jsonl#L113), [sql-wwi-staging-row_estimates.jsonl#L83](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L83), [sql-wwi-staging-objects.csv#L114](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L114).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-030. Questions: Q-005, Q-008.

## ref.FxRateDaily

ID: sql-wwi-staging:table:ref.fxratedaily. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L246](../../exports/discovery/sql-wwi-staging-git.jsonl#L246), [sql-wwi-staging-objects.jsonl#L114](../../exports/discovery/sql-wwi-staging-objects.jsonl#L114), [sql-wwi-staging-row_estimates.jsonl#L84](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L84), [sql-wwi-staging-objects.csv#L115](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L115).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-058. Questions: Q-005, Q-008.

## ref.PostalFormatRule

ID: sql-wwi-staging:table:ref.postalformatrule. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L254](../../exports/discovery/sql-wwi-staging-git.jsonl#L254), [sql-wwi-staging-objects.jsonl#L115](../../exports/discovery/sql-wwi-staging-objects.jsonl#L115), [sql-wwi-staging-row_estimates.jsonl#L85](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L85), [sql-wwi-staging-objects.csv#L116](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L116).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-048. Questions: Q-005, Q-008.

## ref.ReasonCode

ID: sql-wwi-staging:table:ref.reasoncode. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L250](../../exports/discovery/sql-wwi-staging-git.jsonl#L250), [sql-wwi-staging-objects.jsonl#L116](../../exports/discovery/sql-wwi-staging-objects.jsonl#L116), [sql-wwi-staging-row_estimates.jsonl#L86](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L86), [sql-wwi-staging-objects.csv#L117](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L117).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-030. Questions: Q-005, Q-008.

## ref.Region

ID: sql-wwi-staging:table:ref.region. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L243](../../exports/discovery/sql-wwi-staging-git.jsonl#L243), [sql-wwi-staging-objects.jsonl#L117](../../exports/discovery/sql-wwi-staging-objects.jsonl#L117), [sql-wwi-staging-row_estimates.jsonl#L87](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L87), [sql-wwi-staging-objects.csv#L118](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L118).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-030. Questions: Q-005, Q-008.

## ref.SourceKeyCrosswalk

ID: sql-wwi-staging:table:ref.sourcekeycrosswalk. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L253](../../exports/discovery/sql-wwi-staging-git.jsonl#L253), [sql-wwi-staging-objects.jsonl#L118](../../exports/discovery/sql-wwi-staging-objects.jsonl#L118), [sql-wwi-staging-row_estimates.jsonl#L88](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L88), [sql-wwi-staging-objects.csv#L119](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L119).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-047. Questions: Q-005, Q-008.

## ref.StatusCode

ID: sql-wwi-staging:table:ref.statuscode. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L249](../../exports/discovery/sql-wwi-staging-git.jsonl#L249), [sql-wwi-staging-objects.jsonl#L119](../../exports/discovery/sql-wwi-staging-objects.jsonl#L119), [sql-wwi-staging-row_estimates.jsonl#L89](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L89), [sql-wwi-staging-objects.csv#L120](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L120).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-030. Questions: Q-005, Q-008.

## ref.TaxJurisdiction

ID: sql-wwi-staging:table:ref.taxjurisdiction. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L251](../../exports/discovery/sql-wwi-staging-git.jsonl#L251), [sql-wwi-staging-objects.jsonl#L120](../../exports/discovery/sql-wwi-staging-objects.jsonl#L120), [sql-wwi-staging-row_estimates.jsonl#L90](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L90), [sql-wwi-staging-objects.csv#L121](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L121).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-046. Questions: Q-005, Q-008.

## ref.UnitOfMeasure

ID: sql-wwi-staging:table:ref.unitofmeasure. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L247](../../exports/discovery/sql-wwi-staging-git.jsonl#L247), [sql-wwi-staging-objects.jsonl#L121](../../exports/discovery/sql-wwi-staging-objects.jsonl#L121), [sql-wwi-staging-row_estimates.jsonl#L91](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L91), [sql-wwi-staging-objects.csv#L122](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L122).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-029. Questions: Q-005, Q-008.

## ref.UomConversion

ID: sql-wwi-staging:table:ref.uomconversion. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L248](../../exports/discovery/sql-wwi-staging-git.jsonl#L248), [sql-wwi-staging-objects.jsonl#L122](../../exports/discovery/sql-wwi-staging-objects.jsonl#L122), [sql-wwi-staging-row_estimates.jsonl#L92](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L92), [sql-wwi-staging-objects.csv#L123](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L123).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-045. Questions: Q-005, Q-008.

## stg.ApInvoice

ID: sql-wwi-staging:table:stg.apinvoice. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L182](../../exports/discovery/sql-wwi-staging-git.jsonl#L182), [sql-wwi-staging-objects.jsonl#L137](../../exports/discovery/sql-wwi-staging-objects.jsonl#L137), [sql-wwi-staging-row_estimates.jsonl#L93](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L93), [sql-wwi-staging-objects.csv#L138](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L138).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-028. Questions: Q-005, Q-008.

## stg.ApInvoiceLine

ID: sql-wwi-staging:table:stg.apinvoiceline. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L183](../../exports/discovery/sql-wwi-staging-git.jsonl#L183), [sql-wwi-staging-objects.jsonl#L138](../../exports/discovery/sql-wwi-staging-objects.jsonl#L138), [sql-wwi-staging-row_estimates.jsonl#L94](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L94), [sql-wwi-staging-objects.csv#L139](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L139).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-028. Questions: Q-005, Q-008.

## stg.City

ID: sql-wwi-staging:table:stg.city. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L203](../../exports/discovery/sql-wwi-staging-git.jsonl#L203), [sql-wwi-staging-objects.jsonl#L139](../../exports/discovery/sql-wwi-staging-objects.jsonl#L139), [sql-wwi-staging-row_estimates.jsonl#L95](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L95), [sql-wwi-staging-objects.csv#L140](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L140).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-099. Questions: Q-005, Q-008.

## stg.CostCenter

ID: sql-wwi-staging:table:stg.costcenter. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L173](../../exports/discovery/sql-wwi-staging-git.jsonl#L173), [sql-wwi-staging-objects.jsonl#L140](../../exports/discovery/sql-wwi-staging-objects.jsonl#L140), [sql-wwi-staging-row_estimates.jsonl#L96](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L96), [sql-wwi-staging-objects.csv#L141](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L141).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-026. Questions: Q-005, Q-008.

## stg.CreditNote

ID: sql-wwi-staging:table:stg.creditnote. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L199](../../exports/discovery/sql-wwi-staging-git.jsonl#L199), [sql-wwi-staging-objects.jsonl#L141](../../exports/discovery/sql-wwi-staging-objects.jsonl#L141), [sql-wwi-staging-row_estimates.jsonl#L97](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L97), [sql-wwi-staging-objects.csv#L142](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L142).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-026. Questions: Q-005, Q-008.

## stg.Currency

ID: sql-wwi-staging:table:stg.currency. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L187](../../exports/discovery/sql-wwi-staging-git.jsonl#L187), [sql-wwi-staging-objects.jsonl#L142](../../exports/discovery/sql-wwi-staging-objects.jsonl#L142), [sql-wwi-staging-row_estimates.jsonl#L98](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L98), [sql-wwi-staging-objects.csv#L143](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L143).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-026. Questions: Q-005, Q-008.

## stg.Customer

ID: sql-wwi-staging:table:stg.customer. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L168](../../exports/discovery/sql-wwi-staging-git.jsonl#L168), [sql-wwi-staging-objects.jsonl#L143](../../exports/discovery/sql-wwi-staging-objects.jsonl#L143), [sql-wwi-staging-row_estimates.jsonl#L99](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L99), [sql-wwi-staging-objects.csv#L144](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L144).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-077. Questions: Q-005, Q-008.

## stg.CustomerAddress

ID: sql-wwi-staging:table:stg.customeraddress. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L169](../../exports/discovery/sql-wwi-staging-git.jsonl#L169), [sql-wwi-staging-objects.jsonl#L144](../../exports/discovery/sql-wwi-staging-objects.jsonl#L144), [sql-wwi-staging-row_estimates.jsonl#L100](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L100), [sql-wwi-staging-objects.csv#L145](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L145).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-095. Questions: Q-005, Q-008.

## stg.CustomerCategory

ID: sql-wwi-staging:table:stg.customercategory. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L204](../../exports/discovery/sql-wwi-staging-git.jsonl#L204), [sql-wwi-staging-objects.jsonl#L145](../../exports/discovery/sql-wwi-staging-objects.jsonl#L145), [sql-wwi-staging-row_estimates.jsonl#L101](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L101), [sql-wwi-staging-objects.csv#L146](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L146).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-043. Questions: Q-005, Q-008.

## stg.CustomerSegment

ID: sql-wwi-staging:table:stg.customersegment. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L206](../../exports/discovery/sql-wwi-staging-git.jsonl#L206), [sql-wwi-staging-objects.jsonl#L146](../../exports/discovery/sql-wwi-staging-objects.jsonl#L146), [sql-wwi-staging-row_estimates.jsonl#L102](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L102), [sql-wwi-staging-objects.csv#L147](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L147).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-064. Questions: Q-005, Q-008.

## stg.CustomerSegmentAssignment

ID: sql-wwi-staging:table:stg.customersegmentassignment. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L207](../../exports/discovery/sql-wwi-staging-git.jsonl#L207), [sql-wwi-staging-objects.jsonl#L147](../../exports/discovery/sql-wwi-staging-objects.jsonl#L147), [sql-wwi-staging-row_estimates.jsonl#L103](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L103), [sql-wwi-staging-objects.csv#L148](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L148).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-077. Questions: Q-005, Q-008.

## stg.CustomerTransaction

ID: sql-wwi-staging:table:stg.customertransaction. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L208](../../exports/discovery/sql-wwi-staging-git.jsonl#L208), [sql-wwi-staging-objects.jsonl#L148](../../exports/discovery/sql-wwi-staging-objects.jsonl#L148), [sql-wwi-staging-row_estimates.jsonl#L104](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L104), [sql-wwi-staging-objects.csv#L149](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L149).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-058. Questions: Q-005, Q-008.

## stg.DailyInventorySnapshot

ID: sql-wwi-staging:table:stg.dailyinventorysnapshot. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L219](../../exports/discovery/sql-wwi-staging-git.jsonl#L219), [sql-wwi-staging-objects.jsonl#L149](../../exports/discovery/sql-wwi-staging-objects.jsonl#L149), [sql-wwi-staging-row_estimates.jsonl#L105](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L105), [sql-wwi-staging-objects.csv#L150](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L150).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-122. Questions: Q-005, Q-008.

## stg.DailySalesSnapshot

ID: sql-wwi-staging:table:stg.dailysalessnapshot. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L220](../../exports/discovery/sql-wwi-staging-git.jsonl#L220), [sql-wwi-staging-objects.jsonl#L150](../../exports/discovery/sql-wwi-staging-objects.jsonl#L150), [sql-wwi-staging-row_estimates.jsonl#L106](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L106), [sql-wwi-staging-objects.csv#L151](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L151).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-116. Questions: Q-005, Q-008.

## stg.Employee

ID: sql-wwi-staging:table:stg.employee. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L174](../../exports/discovery/sql-wwi-staging-git.jsonl#L174), [sql-wwi-staging-objects.jsonl#L151](../../exports/discovery/sql-wwi-staging-objects.jsonl#L151), [sql-wwi-staging-row_estimates.jsonl#L107](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L107), [sql-wwi-staging-objects.csv#L152](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L152).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-026. Questions: Q-005, Q-008.

## stg.FxRate

ID: sql-wwi-staging:table:stg.fxrate. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L188](../../exports/discovery/sql-wwi-staging-git.jsonl#L188), [sql-wwi-staging-objects.jsonl#L158](../../exports/discovery/sql-wwi-staging-objects.jsonl#L158), [sql-wwi-staging-row_estimates.jsonl#L108](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L108), [sql-wwi-staging-objects.csv#L159](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L159).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-026. Questions: Q-005, Q-008.

## stg.Geography

ID: sql-wwi-staging:table:stg.geography. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L172](../../exports/discovery/sql-wwi-staging-git.jsonl#L172), [sql-wwi-staging-objects.jsonl#L159](../../exports/discovery/sql-wwi-staging-objects.jsonl#L159), [sql-wwi-staging-row_estimates.jsonl#L109](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L109), [sql-wwi-staging-objects.csv#L160](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L160).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-077. Questions: Q-005, Q-008.

## stg.GlJournalLine

ID: sql-wwi-staging:table:stg.gljournalline. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L185](../../exports/discovery/sql-wwi-staging-git.jsonl#L185), [sql-wwi-staging-objects.jsonl#L160](../../exports/discovery/sql-wwi-staging-objects.jsonl#L160), [sql-wwi-staging-row_estimates.jsonl#L110](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L110), [sql-wwi-staging-objects.csv#L161](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L161).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-028. Questions: Q-005, Q-008.

## stg.GLPosting

ID: sql-wwi-staging:table:stg.glposting. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L211](../../exports/discovery/sql-wwi-staging-git.jsonl#L211), [sql-wwi-staging-objects.jsonl#L161](../../exports/discovery/sql-wwi-staging-objects.jsonl#L161), [sql-wwi-staging-row_estimates.jsonl#L111](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L111), [sql-wwi-staging-objects.csv#L162](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L162).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-058. Questions: Q-005, Q-008.

## stg.LoyaltyLedger

ID: sql-wwi-staging:table:stg.loyaltyledger. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L200](../../exports/discovery/sql-wwi-staging-git.jsonl#L200), [sql-wwi-staging-objects.jsonl#L162](../../exports/discovery/sql-wwi-staging-objects.jsonl#L162), [sql-wwi-staging-row_estimates.jsonl#L112](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L112), [sql-wwi-staging-objects.csv#L163](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L163).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-026. Questions: Q-005, Q-008.

## stg.LoyaltyPoints

ID: sql-wwi-staging:table:stg.loyaltypoints. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L212](../../exports/discovery/sql-wwi-staging-git.jsonl#L212), [sql-wwi-staging-objects.jsonl#L163](../../exports/discovery/sql-wwi-staging-objects.jsonl#L163), [sql-wwi-staging-row_estimates.jsonl#L113](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L113), [sql-wwi-staging-objects.csv#L164](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L164).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-099. Questions: Q-005, Q-008.

## stg.Movement

ID: sql-wwi-staging:table:stg.movement. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L213](../../exports/discovery/sql-wwi-staging-git.jsonl#L213), [sql-wwi-staging-objects.jsonl#L164](../../exports/discovery/sql-wwi-staging-objects.jsonl#L164), [sql-wwi-staging-row_estimates.jsonl#L114](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L114), [sql-wwi-staging-objects.csv#L165](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L165).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-061. Questions: Q-005, Q-008.

## stg.Order

ID: sql-wwi-staging:table:stg.order. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L191](../../exports/discovery/sql-wwi-staging-git.jsonl#L191), [sql-wwi-staging-objects.jsonl#L165](../../exports/discovery/sql-wwi-staging-objects.jsonl#L165), [sql-wwi-staging-row_estimates.jsonl#L115](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L115), [sql-wwi-staging-objects.csv#L166](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L166).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-029. Questions: Q-005, Q-008.

## stg.OrderFulfilment

ID: sql-wwi-staging:table:stg.orderfulfilment. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L214](../../exports/discovery/sql-wwi-staging-git.jsonl#L214), [sql-wwi-staging-objects.jsonl#L166](../../exports/discovery/sql-wwi-staging-objects.jsonl#L166), [sql-wwi-staging-row_estimates.jsonl#L116](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L116), [sql-wwi-staging-objects.csv#L167](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L167).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-115. Questions: Q-005, Q-008.

## stg.OrderLine

ID: sql-wwi-staging:table:stg.orderline. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L192](../../exports/discovery/sql-wwi-staging-git.jsonl#L192), [sql-wwi-staging-objects.jsonl#L167](../../exports/discovery/sql-wwi-staging-objects.jsonl#L167), [sql-wwi-staging-row_estimates.jsonl#L117](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L117), [sql-wwi-staging-objects.csv#L168](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L168).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-108. Questions: Q-005, Q-008.

## stg.PartnerSale

ID: sql-wwi-staging:table:stg.partnersale. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L202](../../exports/discovery/sql-wwi-staging-git.jsonl#L202), [sql-wwi-staging-objects.jsonl#L168](../../exports/discovery/sql-wwi-staging-objects.jsonl#L168), [sql-wwi-staging-row_estimates.jsonl#L118](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L118), [sql-wwi-staging-objects.csv#L169](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L169).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-026. Questions: Q-005, Q-008.

## stg.Payment

ID: sql-wwi-staging:table:stg.payment. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L184](../../exports/discovery/sql-wwi-staging-git.jsonl#L184), [sql-wwi-staging-objects.jsonl#L169](../../exports/discovery/sql-wwi-staging-objects.jsonl#L169), [sql-wwi-staging-row_estimates.jsonl#L119](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L119), [sql-wwi-staging-objects.csv#L170](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L170).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-092. Questions: Q-005, Q-008.

## stg.PaymentTerms

ID: sql-wwi-staging:table:stg.paymentterms. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L190](../../exports/discovery/sql-wwi-staging-git.jsonl#L190), [sql-wwi-staging-objects.jsonl#L170](../../exports/discovery/sql-wwi-staging-objects.jsonl#L170), [sql-wwi-staging-row_estimates.jsonl#L120](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L120), [sql-wwi-staging-objects.csv#L171](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L171).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-028. Questions: Q-005, Q-008.

## stg.Product

ID: sql-wwi-staging:table:stg.product. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L171](../../exports/discovery/sql-wwi-staging-git.jsonl#L171), [sql-wwi-staging-objects.jsonl#L171](../../exports/discovery/sql-wwi-staging-objects.jsonl#L171), [sql-wwi-staging-row_estimates.jsonl#L121](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L121), [sql-wwi-staging-objects.csv#L172](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L172).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-092. Questions: Q-005, Q-008.

## stg.ProductCategory

ID: sql-wwi-staging:table:stg.productcategory. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L205](../../exports/discovery/sql-wwi-staging-git.jsonl#L205), [sql-wwi-staging-objects.jsonl#L172](../../exports/discovery/sql-wwi-staging-objects.jsonl#L172), [sql-wwi-staging-row_estimates.jsonl#L122](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L122), [sql-wwi-staging-objects.csv#L173](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L173).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-060. Questions: Q-005, Q-008.

## stg.Promotion

ID: sql-wwi-staging:table:stg.promotion. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L177](../../exports/discovery/sql-wwi-staging-git.jsonl#L177), [sql-wwi-staging-objects.jsonl#L173](../../exports/discovery/sql-wwi-staging-objects.jsonl#L173), [sql-wwi-staging-row_estimates.jsonl#L123](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L123), [sql-wwi-staging-objects.csv#L174](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L174).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-026. Questions: Q-005, Q-008.

## stg.Purchase

ID: sql-wwi-staging:table:stg.purchase. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L215](../../exports/discovery/sql-wwi-staging-git.jsonl#L215), [sql-wwi-staging-objects.jsonl#L174](../../exports/discovery/sql-wwi-staging-objects.jsonl#L174), [sql-wwi-staging-row_estimates.jsonl#L124](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L124), [sql-wwi-staging-objects.csv#L175](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L175).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-093. Questions: Q-005, Q-008.

## stg.PurchaseOrder

ID: sql-wwi-staging:table:stg.purchaseorder. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L179](../../exports/discovery/sql-wwi-staging-git.jsonl#L179), [sql-wwi-staging-objects.jsonl#L175](../../exports/discovery/sql-wwi-staging-objects.jsonl#L175), [sql-wwi-staging-row_estimates.jsonl#L125](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L125), [sql-wwi-staging-objects.csv#L176](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L176).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-028. Questions: Q-005, Q-008.

## stg.PurchaseOrderLine

ID: sql-wwi-staging:table:stg.purchaseorderline. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L180](../../exports/discovery/sql-wwi-staging-git.jsonl#L180), [sql-wwi-staging-objects.jsonl#L176](../../exports/discovery/sql-wwi-staging-objects.jsonl#L176), [sql-wwi-staging-row_estimates.jsonl#L126](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L126), [sql-wwi-staging-objects.csv#L177](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L177).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-028. Questions: Q-005, Q-008.

## stg.PurchaseReceipt

ID: sql-wwi-staging:table:stg.purchasereceipt. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L216](../../exports/discovery/sql-wwi-staging-git.jsonl#L216), [sql-wwi-staging-objects.jsonl#L177](../../exports/discovery/sql-wwi-staging-objects.jsonl#L177), [sql-wwi-staging-row_estimates.jsonl#L127](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L127), [sql-wwi-staging-objects.csv#L178](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L178).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-107. Questions: Q-005, Q-008.

## stg.Receipt

ID: sql-wwi-staging:table:stg.receipt. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L181](../../exports/discovery/sql-wwi-staging-git.jsonl#L181), [sql-wwi-staging-objects.jsonl#L178](../../exports/discovery/sql-wwi-staging-objects.jsonl#L178), [sql-wwi-staging-row_estimates.jsonl#L128](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L128), [sql-wwi-staging-objects.csv#L179](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L179).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-080. Questions: Q-005, Q-008.

## stg.Return

ID: sql-wwi-staging:table:stg.return. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L198](../../exports/discovery/sql-wwi-staging-git.jsonl#L198), [sql-wwi-staging-objects.jsonl#L179](../../exports/discovery/sql-wwi-staging-objects.jsonl#L179), [sql-wwi-staging-row_estimates.jsonl#L129](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L129), [sql-wwi-staging-objects.csv#L180](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L180).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-026. Questions: Q-005, Q-008.

## stg.Sale

ID: sql-wwi-staging:table:stg.sale. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L193](../../exports/discovery/sql-wwi-staging-git.jsonl#L193), [sql-wwi-staging-objects.jsonl#L180](../../exports/discovery/sql-wwi-staging-objects.jsonl#L180), [sql-wwi-staging-row_estimates.jsonl#L130](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L130), [sql-wwi-staging-objects.csv#L181](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L181).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-029. Questions: Q-005, Q-008.

## stg.SaleLine

ID: sql-wwi-staging:table:stg.saleline. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L194](../../exports/discovery/sql-wwi-staging-git.jsonl#L194), [sql-wwi-staging-objects.jsonl#L181](../../exports/discovery/sql-wwi-staging-objects.jsonl#L181), [sql-wwi-staging-row_estimates.jsonl#L131](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L131), [sql-wwi-staging-objects.csv#L182](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L182).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-092. Questions: Q-005, Q-008.

## stg.Salesperson

ID: sql-wwi-staging:table:stg.salesperson. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L175](../../exports/discovery/sql-wwi-staging-git.jsonl#L175), [sql-wwi-staging-objects.jsonl#L182](../../exports/discovery/sql-wwi-staging-objects.jsonl#L182), [sql-wwi-staging-row_estimates.jsonl#L132](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L132), [sql-wwi-staging-objects.csv#L183](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L183).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-026. Questions: Q-005, Q-008.

## stg.SalesTerritory

ID: sql-wwi-staging:table:stg.salesterritory. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L176](../../exports/discovery/sql-wwi-staging-git.jsonl#L176), [sql-wwi-staging-objects.jsonl#L183](../../exports/discovery/sql-wwi-staging-objects.jsonl#L183), [sql-wwi-staging-row_estimates.jsonl#L133](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L133), [sql-wwi-staging-objects.csv#L184](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L184).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-026. Questions: Q-005, Q-008.

## stg.Shipment

ID: sql-wwi-staging:table:stg.shipment. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L196](../../exports/discovery/sql-wwi-staging-git.jsonl#L196), [sql-wwi-staging-objects.jsonl#L184](../../exports/discovery/sql-wwi-staging-objects.jsonl#L184), [sql-wwi-staging-row_estimates.jsonl#L134](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L134), [sql-wwi-staging-objects.csv#L185](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L185).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-094. Questions: Q-005, Q-008.

## stg.ShipmentLine

ID: sql-wwi-staging:table:stg.shipmentline. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L197](../../exports/discovery/sql-wwi-staging-git.jsonl#L197), [sql-wwi-staging-objects.jsonl#L185](../../exports/discovery/sql-wwi-staging-objects.jsonl#L185), [sql-wwi-staging-row_estimates.jsonl#L135](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L135), [sql-wwi-staging-objects.csv#L186](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L186).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-094. Questions: Q-005, Q-008.

## stg.StockHolding

ID: sql-wwi-staging:table:stg.stockholding. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L218](../../exports/discovery/sql-wwi-staging-git.jsonl#L218), [sql-wwi-staging-objects.jsonl#L186](../../exports/discovery/sql-wwi-staging-objects.jsonl#L186), [sql-wwi-staging-row_estimates.jsonl#L136](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L136), [sql-wwi-staging-objects.csv#L187](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L187).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-117. Questions: Q-005, Q-008.

## stg.StockItem

ID: sql-wwi-staging:table:stg.stockitem. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L178](../../exports/discovery/sql-wwi-staging-git.jsonl#L178), [sql-wwi-staging-objects.jsonl#L187](../../exports/discovery/sql-wwi-staging-objects.jsonl#L187), [sql-wwi-staging-row_estimates.jsonl#L137](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L137), [sql-wwi-staging-objects.csv#L188](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L188).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-029. Questions: Q-005, Q-008.

## stg.StockMovement

ID: sql-wwi-staging:table:stg.stockmovement. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L195](../../exports/discovery/sql-wwi-staging-git.jsonl#L195), [sql-wwi-staging-objects.jsonl#L188](../../exports/discovery/sql-wwi-staging-objects.jsonl#L188), [sql-wwi-staging-row_estimates.jsonl#L138](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L138), [sql-wwi-staging-objects.csv#L189](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L189).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-044. Questions: Q-005, Q-008.

## stg.Supplier

ID: sql-wwi-staging:table:stg.supplier. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L170](../../exports/discovery/sql-wwi-staging-git.jsonl#L170), [sql-wwi-staging-objects.jsonl#L189](../../exports/discovery/sql-wwi-staging-objects.jsonl#L189), [sql-wwi-staging-row_estimates.jsonl#L139](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L139), [sql-wwi-staging-objects.csv#L190](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L190).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-029. Questions: Q-005, Q-008.

## stg.SupplierPayment

ID: sql-wwi-staging:table:stg.supplierpayment. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L217](../../exports/discovery/sql-wwi-staging-git.jsonl#L217), [sql-wwi-staging-objects.jsonl#L190](../../exports/discovery/sql-wwi-staging-objects.jsonl#L190), [sql-wwi-staging-row_estimates.jsonl#L140](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L140), [sql-wwi-staging-objects.csv#L191](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L191).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-106. Questions: Q-005, Q-008.

## stg.SupplierTransaction

ID: sql-wwi-staging:table:stg.suppliertransaction. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L209](../../exports/discovery/sql-wwi-staging-git.jsonl#L209), [sql-wwi-staging-objects.jsonl#L191](../../exports/discovery/sql-wwi-staging-objects.jsonl#L191), [sql-wwi-staging-row_estimates.jsonl#L141](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L141), [sql-wwi-staging-objects.csv#L192](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L192).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-042. Questions: Q-005, Q-008.

## stg.TaxRate

ID: sql-wwi-staging:table:stg.taxrate. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L189](../../exports/discovery/sql-wwi-staging-git.jsonl#L189), [sql-wwi-staging-objects.jsonl#L192](../../exports/discovery/sql-wwi-staging-objects.jsonl#L192), [sql-wwi-staging-row_estimates.jsonl#L142](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L142), [sql-wwi-staging-objects.csv#L193](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L193).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-026. Questions: Q-005, Q-008.

## stg.Transaction

ID: sql-wwi-staging:table:stg.transaction. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L210](../../exports/discovery/sql-wwi-staging-git.jsonl#L210), [sql-wwi-staging-objects.jsonl#L193](../../exports/discovery/sql-wwi-staging-objects.jsonl#L193), [sql-wwi-staging-row_estimates.jsonl#L143](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L143), [sql-wwi-staging-objects.csv#L194](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L194).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-079. Questions: Q-005, Q-008.

## stg.VendorContract

ID: sql-wwi-staging:table:stg.vendorcontract. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L186](../../exports/discovery/sql-wwi-staging-git.jsonl#L186), [sql-wwi-staging-objects.jsonl#L235](../../exports/discovery/sql-wwi-staging-objects.jsonl#L235), [sql-wwi-staging-row_estimates.jsonl#L144](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L144), [sql-wwi-staging-objects.csv#L236](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L236).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-026. Questions: Q-005, Q-008.

## stg.WebSession

ID: sql-wwi-staging:table:stg.websession. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L201](../../exports/discovery/sql-wwi-staging-git.jsonl#L201), [sql-wwi-staging-objects.jsonl#L244](../../exports/discovery/sql-wwi-staging-objects.jsonl#L244), [sql-wwi-staging-row_estimates.jsonl#L145](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L145), [sql-wwi-staging-objects.csv#L245](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L245).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-026. Questions: Q-005, Q-008.

## work.CurrencyConversionScratch

ID: sql-wwi-staging:table:work.currencyconversionscratch. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L230](../../exports/discovery/sql-wwi-staging-git.jsonl#L230), [sql-wwi-staging-objects.jsonl#L245](../../exports/discovery/sql-wwi-staging-objects.jsonl#L245), [sql-wwi-staging-row_estimates.jsonl#L146](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L146), [sql-wwi-staging-objects.csv#L246](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L246).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-078. Questions: Q-005, Q-008.

## work.CustomerAddressStandardized

ID: sql-wwi-staging:table:work.customeraddressstandardized. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L222](../../exports/discovery/sql-wwi-staging-git.jsonl#L222), [sql-wwi-staging-objects.jsonl#L246](../../exports/discovery/sql-wwi-staging-objects.jsonl#L246), [sql-wwi-staging-row_estimates.jsonl#L147](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L147), [sql-wwi-staging-objects.csv#L247](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L247).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-099. Questions: Q-005, Q-008.

## work.CustomerDedup

ID: sql-wwi-staging:table:work.customerdedup. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L221](../../exports/discovery/sql-wwi-staging-git.jsonl#L221), [sql-wwi-staging-objects.jsonl#L247](../../exports/discovery/sql-wwi-staging-objects.jsonl#L247), [sql-wwi-staging-row_estimates.jsonl#L148](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L148), [sql-wwi-staging-objects.csv#L248](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L248).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-100. Questions: Q-005, Q-008.

## work.FactRekeyQueue

ID: sql-wwi-staging:table:work.factrekeyqueue. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L232](../../exports/discovery/sql-wwi-staging-git.jsonl#L232), [sql-wwi-staging-objects.jsonl#L248](../../exports/discovery/sql-wwi-staging-objects.jsonl#L248), [sql-wwi-staging-row_estimates.jsonl#L149](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L149), [sql-wwi-staging-objects.csv#L249](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L249).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-114. Questions: Q-005, Q-008.

## work.InventoryPositionDaily

ID: sql-wwi-staging:table:work.inventorypositiondaily. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L229](../../exports/discovery/sql-wwi-staging-git.jsonl#L229), [sql-wwi-staging-objects.jsonl#L249](../../exports/discovery/sql-wwi-staging-objects.jsonl#L249), [sql-wwi-staging-row_estimates.jsonl#L150](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L150), [sql-wwi-staging-objects.csv#L250](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L250).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-063. Questions: Q-005, Q-008.

## work.LateArrivingDimensionQueue

ID: sql-wwi-staging:table:work.latearrivingdimensionqueue. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L231](../../exports/discovery/sql-wwi-staging-git.jsonl#L231), [sql-wwi-staging-objects.jsonl#L250](../../exports/discovery/sql-wwi-staging-objects.jsonl#L250), [sql-wwi-staging-row_estimates.jsonl#L151](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L151), [sql-wwi-staging-objects.csv#L251](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L251).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-105. Questions: Q-005, Q-008.

## work.OrderLineEnriched

ID: sql-wwi-staging:table:work.orderlineenriched. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L225](../../exports/discovery/sql-wwi-staging-git.jsonl#L225), [sql-wwi-staging-objects.jsonl#L251](../../exports/discovery/sql-wwi-staging-objects.jsonl#L251), [sql-wwi-staging-row_estimates.jsonl#L152](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L152), [sql-wwi-staging-objects.csv#L252](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L252).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-121. Questions: Q-005, Q-008.

## work.PaymentMatched

ID: sql-wwi-staging:table:work.paymentmatched. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L228](../../exports/discovery/sql-wwi-staging-git.jsonl#L228), [sql-wwi-staging-objects.jsonl#L252](../../exports/discovery/sql-wwi-staging-objects.jsonl#L252), [sql-wwi-staging-row_estimates.jsonl#L153](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L153), [sql-wwi-staging-objects.csv#L253](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L253).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-101. Questions: Q-005, Q-008.

## work.ProductCrosswalk

ID: sql-wwi-staging:table:work.productcrosswalk. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L224](../../exports/discovery/sql-wwi-staging-git.jsonl#L224), [sql-wwi-staging-objects.jsonl#L253](../../exports/discovery/sql-wwi-staging-objects.jsonl#L253), [sql-wwi-staging-row_estimates.jsonl#L154](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L154), [sql-wwi-staging-objects.csv#L254](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L254).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-059. Questions: Q-005, Q-008.

## work.PurchaseLineEnriched

ID: sql-wwi-staging:table:work.purchaselineenriched. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L227](../../exports/discovery/sql-wwi-staging-git.jsonl#L227), [sql-wwi-staging-objects.jsonl#L254](../../exports/discovery/sql-wwi-staging-objects.jsonl#L254), [sql-wwi-staging-row_estimates.jsonl#L155](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L155), [sql-wwi-staging-objects.csv#L255](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L255).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-093. Questions: Q-005, Q-008.

## work.SaleLineEnriched

ID: sql-wwi-staging:table:work.salelineenriched. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L226](../../exports/discovery/sql-wwi-staging-git.jsonl#L226), [sql-wwi-staging-objects.jsonl#L255](../../exports/discovery/sql-wwi-staging-objects.jsonl#L255), [sql-wwi-staging-row_estimates.jsonl#L156](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L156), [sql-wwi-staging-objects.csv#L256](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L256).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-116. Questions: Q-005, Q-008.

## work.SupplierDedup

ID: sql-wwi-staging:table:work.supplierdedup. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-staging-git.jsonl#L223](../../exports/discovery/sql-wwi-staging-git.jsonl#L223), [sql-wwi-staging-objects.jsonl#L256](../../exports/discovery/sql-wwi-staging-objects.jsonl#L256), [sql-wwi-staging-row_estimates.jsonl#L157](../../exports/discovery/sql-wwi-staging-row_estimates.jsonl#L157), [sql-wwi-staging-objects.csv#L257](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L257).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-041. Questions: Q-005, Q-008.

## err.vw_RejectSummaryByBatch

ID: sql-wwi-staging:view:err.vw_rejectsummarybybatch. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-staging-git.jsonl#L255](../../exports/discovery/sql-wwi-staging-git.jsonl#L255), [sql-wwi-staging-objects.jsonl#L13](../../exports/discovery/sql-wwi-staging-objects.jsonl#L13), [sql-wwi-staging-objects.csv#L14](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L14).
Resolved: reads → sql-wwi-staging:table:err.rejectedconstraintviolation; reads → sql-wwi-staging:table:err.rejectedcustomer; reads → sql-wwi-staging:table:err.rejectedfilerow; reads → sql-wwi-staging:table:err.rejectedinvoiceline; reads → sql-wwi-staging:table:err.rejectedlookupfailure; reads → sql-wwi-staging:table:err.rejectedorderline; reads → sql-wwi-staging:table:err.rejectedpayment; reads → sql-wwi-staging:table:err.rejectedproduct; reads → sql-wwi-staging:table:err.rejectedshipment; reads → sql-wwi-staging:table:err.rejectedsupplier. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-121. Questions: Q-005, Q-008.

## err.vw_RejectTrend

ID: sql-wwi-staging:view:err.vw_rejecttrend. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-staging-git.jsonl#L256](../../exports/discovery/sql-wwi-staging-git.jsonl#L256), [sql-wwi-staging-objects.jsonl#L14](../../exports/discovery/sql-wwi-staging-objects.jsonl#L14), [sql-wwi-staging-objects.csv#L15](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L15).
Resolved: reads → sql-wwi-staging:view:err.vw_rejectsummarybybatch. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-126. Questions: Q-005, Q-008.

## etl.vw_BatchStatus

ID: sql-wwi-staging:view:etl.vw_batchstatus. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-staging-git.jsonl#L56](../../exports/discovery/sql-wwi-staging-git.jsonl#L56), [sql-wwi-staging-objects.jsonl#L69](../../exports/discovery/sql-wwi-staging-objects.jsonl#L69), [sql-wwi-staging-objects.csv#L70](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L70).
Resolved: reads → sql-wwi-staging:table:etl.batch; reads → sql-wwi-staging:table:etl.packageexecution; reads → sql-wwi-staging:view:etl.vw_packageexecutionhistory. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-121. Questions: Q-005, Q-008.

## etl.vw_PackageExecutionHistory

ID: sql-wwi-staging:view:etl.vw_packageexecutionhistory. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-staging-git.jsonl#L57](../../exports/discovery/sql-wwi-staging-git.jsonl#L57), [sql-wwi-staging-objects.jsonl#L70](../../exports/discovery/sql-wwi-staging-objects.jsonl#L70), [sql-wwi-staging-objects.csv#L71](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L71).
Resolved: reads → sql-wwi-staging:table:etl.batch; reads → sql-wwi-staging:table:etl.packageexecution; reads → sql-wwi-staging:view:etl.vw_slowpackages. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-113. Questions: Q-005, Q-008.

## etl.vw_RecentErrors

ID: sql-wwi-staging:view:etl.vw_recenterrors. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-staging-git.jsonl#L62](../../exports/discovery/sql-wwi-staging-git.jsonl#L62), [sql-wwi-staging-objects.jsonl#L71](../../exports/discovery/sql-wwi-staging-objects.jsonl#L71), [sql-wwi-staging-objects.csv#L72](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L72).
Resolved: reads → sql-wwi-staging:table:etl.errorlog; reads → sql-wwi-staging:table:etl.packageexecution. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-077. Questions: Q-005, Q-008.

## etl.vw_RejectSummary

ID: sql-wwi-staging:view:etl.vw_rejectsummary. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-staging-git.jsonl#L60](../../exports/discovery/sql-wwi-staging-git.jsonl#L60), [sql-wwi-staging-objects.jsonl#L72](../../exports/discovery/sql-wwi-staging-objects.jsonl#L72), [sql-wwi-staging-objects.csv#L73](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L73).
Resolved: reads → sql-wwi-staging:table:etl.rejectedrecord; reads → sql-wwi-staging:view:etl.vw_watermarkstatus. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-099. Questions: Q-005, Q-008.

## etl.vw_RowCountReconciliation

ID: sql-wwi-staging:view:etl.vw_rowcountreconciliation. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-staging-git.jsonl#L59](../../exports/discovery/sql-wwi-staging-git.jsonl#L59), [sql-wwi-staging-objects.jsonl#L73](../../exports/discovery/sql-wwi-staging-objects.jsonl#L73), [sql-wwi-staging-objects.csv#L74](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L74).
Resolved: reads → sql-wwi-staging:table:etl.batch; reads → sql-wwi-staging:table:etl.packageexecution; reads → sql-wwi-staging:table:etl.reconciliationexemption; reads → sql-wwi-staging:table:etl.rowcountaudit; reads → sql-wwi-staging:view:etl.vw_rejectsummary. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-105. Questions: Q-005, Q-008.

## etl.vw_SlowPackages

ID: sql-wwi-staging:view:etl.vw_slowpackages. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-staging-git.jsonl#L58](../../exports/discovery/sql-wwi-staging-git.jsonl#L58), [sql-wwi-staging-objects.jsonl#L74](../../exports/discovery/sql-wwi-staging-objects.jsonl#L74), [sql-wwi-staging-objects.csv#L75](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L75).
Resolved: reads → sql-wwi-staging:view:etl.vw_packageexecutionhistory; reads → sql-wwi-staging:view:etl.vw_rowcountreconciliation. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-113. Questions: Q-005, Q-008.

## etl.vw_WatermarkStatus

ID: sql-wwi-staging:view:etl.vw_watermarkstatus. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-staging-git.jsonl#L61](../../exports/discovery/sql-wwi-staging-git.jsonl#L61), [sql-wwi-staging-objects.jsonl#L75](../../exports/discovery/sql-wwi-staging-objects.jsonl#L75), [sql-wwi-staging-objects.csv#L76](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L76).
Resolved: reads → sql-wwi-staging:table:etl.sourcesystem; reads → sql-wwi-staging:table:etl.watermark; reads → sql-wwi-staging:view:etl.vw_recenterrors. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-092. Questions: Q-005, Q-008.

## ref.vw_UnmappedSourceCode

ID: sql-wwi-staging:view:ref.vw_unmappedsourcecode. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-staging-git.jsonl#L76](../../exports/discovery/sql-wwi-staging-git.jsonl#L76), [sql-wwi-staging-objects.jsonl#L136](../../exports/discovery/sql-wwi-staging-objects.jsonl#L136), [sql-wwi-staging-objects.csv#L137](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L137).
Resolved: reads → sql-wwi-staging:table:err.rejectedlookupfailure; reads → sql-wwi-staging:table:ref.codecrosswalk. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-105. Questions: Q-005, Q-008.

## stg.vw_CustomerReadyForDimension

ID: sql-wwi-staging:view:stg.vw_customerreadyfordimension. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-staging-git.jsonl#L257](../../exports/discovery/sql-wwi-staging-git.jsonl#L257), [sql-wwi-staging-objects.jsonl#L236](../../exports/discovery/sql-wwi-staging-objects.jsonl#L236), [sql-wwi-staging-objects.csv#L237](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L237).
Resolved: reads → sql-wwi-staging:table:stg.customer; reads → sql-wwi-staging:table:stg.customeraddress. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-099. Questions: Q-005, Q-008.

## stg.vw_OrderLineReadyForFact

ID: sql-wwi-staging:view:stg.vw_orderlinereadyforfact. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-staging-git.jsonl#L258](../../exports/discovery/sql-wwi-staging-git.jsonl#L258), [sql-wwi-staging-objects.jsonl#L237](../../exports/discovery/sql-wwi-staging-objects.jsonl#L237), [sql-wwi-staging-objects.csv#L238](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L238).
Resolved: depends_on → sql-wwi-staging:table:stg.order; depends_on → sql-wwi-staging:table:stg.orderline; depends_on → sql-wwi-staging:table:work.orderlineenriched; reads → sql-wwi-staging:table:stg.order; reads → sql-wwi-staging:table:stg.orderline; reads → sql-wwi-staging:table:work.orderlineenriched. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-126. Questions: Q-005, Q-008.

## stg.vw_PaymentReadyForFact

ID: sql-wwi-staging:view:stg.vw_paymentreadyforfact. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-staging-git.jsonl#L259](../../exports/discovery/sql-wwi-staging-git.jsonl#L259), [sql-wwi-staging-objects.jsonl#L238](../../exports/discovery/sql-wwi-staging-objects.jsonl#L238), [sql-wwi-staging-objects.csv#L239](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L239).
Resolved: reads → sql-wwi-staging:table:stg.apinvoice; reads → sql-wwi-staging:table:stg.payment; reads → sql-wwi-staging:table:work.paymentmatched. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-105. Questions: Q-005, Q-008.

## stg.vw_ProductReadyForDimension

ID: sql-wwi-staging:view:stg.vw_productreadyfordimension. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-staging-git.jsonl#L260](../../exports/discovery/sql-wwi-staging-git.jsonl#L260), [sql-wwi-staging-objects.jsonl#L239](../../exports/discovery/sql-wwi-staging-objects.jsonl#L239), [sql-wwi-staging-objects.csv#L240](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L240).
Resolved: reads → sql-wwi-staging:table:stg.product; reads → sql-wwi-staging:table:stg.stockitem. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-099. Questions: Q-005, Q-008.

## stg.vw_PurchaseLineReadyForFact

ID: sql-wwi-staging:view:stg.vw_purchaselinereadyforfact. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-staging-git.jsonl#L261](../../exports/discovery/sql-wwi-staging-git.jsonl#L261), [sql-wwi-staging-objects.jsonl#L240](../../exports/discovery/sql-wwi-staging-objects.jsonl#L240), [sql-wwi-staging-objects.csv#L241](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L241).
Resolved: reads → sql-wwi-staging:table:stg.purchaseorder; reads → sql-wwi-staging:table:stg.purchaseorderline; reads → sql-wwi-staging:table:stg.receipt; reads → sql-wwi-staging:table:work.purchaselineenriched. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-099. Questions: Q-005, Q-008.

## stg.vw_SaleLineReadyForFact

ID: sql-wwi-staging:view:stg.vw_salelinereadyforfact. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-staging-git.jsonl#L262](../../exports/discovery/sql-wwi-staging-git.jsonl#L262), [sql-wwi-staging-objects.jsonl#L241](../../exports/discovery/sql-wwi-staging-objects.jsonl#L241), [sql-wwi-staging-objects.csv#L242](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L242).
Resolved: reads → sql-wwi-staging:table:stg.partnersale; reads → sql-wwi-staging:table:stg.saleline; reads → sql-wwi-staging:table:work.salelineenriched. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-121. Questions: Q-005, Q-008.

## stg.vw_ShipmentReadyForFact

ID: sql-wwi-staging:view:stg.vw_shipmentreadyforfact. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-staging-git.jsonl#L263](../../exports/discovery/sql-wwi-staging-git.jsonl#L263), [sql-wwi-staging-objects.jsonl#L242](../../exports/discovery/sql-wwi-staging-objects.jsonl#L242), [sql-wwi-staging-objects.csv#L243](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L243).
Resolved: reads → sql-wwi-staging:table:raw.filecarrierscan; reads → sql-wwi-staging:table:stg.shipment; reads → sql-wwi-staging:table:stg.shipmentline. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-099. Questions: Q-005, Q-008.

## stg.vw_SupplierReadyForDimension

ID: sql-wwi-staging:view:stg.vw_supplierreadyfordimension. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-staging-git.jsonl#L264](../../exports/discovery/sql-wwi-staging-git.jsonl#L264), [sql-wwi-staging-objects.jsonl#L243](../../exports/discovery/sql-wwi-staging-objects.jsonl#L243), [sql-wwi-staging-objects.csv#L244](../../exports/prod-pack/accepted/observed/sql-wwi-staging-objects.csv#L244).
Resolved: reads → sql-wwi-staging:table:stg.paymentterms; reads → sql-wwi-staging:table:stg.supplier; reads → sql-wwi-staging:table:stg.vendorcontract. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-040. Questions: Q-005, Q-008.
