# Estate overview

Run: e1-wwi-pass2 · Legacy: 137c0c044ae9f19e3e29f16dabe02a7a863d2fce · Target context: 92f6e39d4fcefc6a6b02eaf8464949a89e1382c6 · Plugin: babdca18ab31bf23269073aa48ae9ce3f78fc1ce

## Decision summary

Inventory covers WideWorldImporters SQL Server (operational, staging and warehouse), SQL Agent scheduling, SSIS data integration, an SSAS multidimensional model, and Power BI reports. No Oracle assessment was performed. 1,547 assets and 6,800 lineage records are published; 1,336 references remain unresolved. The [classification register](../inventory/_state/lineage-classifications.json) records 849 system or utility references, 301 local relations or cursors and 218 parser tokens or built-ins separately from migration dependencies.

The DBA-designated **production fixture** confirmed 868 asset identities under the recipe's metadata scope. Real estate-wide production totals and use are **unknown**. No asset is proposed for retirement. The calendar-close job is present in the fixture, but its header-only history cannot show whether it was unused. The DBA confirmed the staging fixture alias; detached BI models, service histories and observed normalized workload remain missing.

**Recommended first step:** validate the source-to-report dependencies and select a supported slice before setting a cutover date. The existing target design identifies Daily Sales, but current workload evidence cannot rank it by use. Keep application authentication in its existing trust boundary pending an owner decision, and require DBA and BI owners to confirm release conditions. [Draft waves](migration-plan.md) reflect structural dependencies, not an approved production migration.

**Sample verification:** 3 of 4 bounded fixture checks passed. They compare two inline implementations, not the deployed legacy objects. The deployed string function returned a permission error; the deployed daily view cannot accept the identical VALUES input. S-04 failed the exact rolling-average comparison. No real-data comparison, performance test or live workload run was performed. See [sample results](sample-results.md).

**Independent audit:** The [original audit](audit-findings.md) did not pass; the [bounded recheck](audit-recheck.md) of `badc3c3` returned **PASS (conditional)**. Open findings: F-05, F-09, F-13, F-14, F-15.

## Inventory details

| System | Inventory assets |
| --- | --- |
| wwi-agent | 82 |
| wwi-dw | 337 |
| wwi-oltp | 420 |
| wwi-pbi | 4 |
| wwi-ssas | 14 |
| wwi-ssis | 420 |
| wwi-staging | 270 |

| Coverage group | Count |
| --- | --- |
| assessed | 863 |
| shared_utility | 0 |
| unreachable | 0 |
| unresolved | 5 |
| Estate-wide denominator | — |

[Coverage criteria](coverage-criteria.md) explain why catalog-only objects can meet the agreed first-pass checks without a deep definition review.

The pack includes 829 SQL catalog objects, of which 827 match local catalog identities. Schema and Agent metadata is counted separately. The manifest's aggregate identity-match claim was not used; the comparison is derived from the rows. Of comparable stored module hashes, 343 agree and 1 differs; null or incomparable digests are unresolved, not matches. [Comparison](../inventory/_state/prod-pack-reconciliation.json).

Published evidence: [assets](../inventory/assets.json), [edges](../inventory/lineage.json), [jobs](../inventory/orchestration-map.json), [open questions](open-questions.md), and [DBA manifest](../exports/prod-pack/manifest.json). The export under `exports/source/unresolved.jsonl` is the historical first-pass record; the updated migration unresolved scope is in the current lineage.
