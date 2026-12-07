# Estate overview

Run: e1-wwi-pass2 · Legacy revision: 137c0c044ae9f19e3e29f16dabe02a7a863d2fce

## Decision summary

Inventory covers WideWorldImporters SQL Server (operational, staging and warehouse), SQL Agent scheduling, SSIS data integration, an SSAS multidimensional model, and Power BI reports. No Oracle assessment was performed. 1,547 assets and 8,085 lineage records are published; 2,704 references remain unresolved. These are structural counts, not counts of everything deployed.

The DBA-designated **production fixture** confirmed 868 asset identities under the recipe's metadata scope. Real estate-wide production totals and use are **unknown**. No asset is proposed for retirement. The calendar-close job is present in the fixture, but its header-only history cannot show whether it was unused. The DBA confirmed the staging fixture alias; detached BI models, service histories and observed normalized workload remain missing.

**Recommended first step:** validate the source-to-report dependencies and select a supported slice before setting a cutover date. The existing target design identifies Daily Sales, but current workload evidence cannot rank it by use. Keep application authentication in its existing trust boundary pending an owner decision, and require DBA and BI owners to confirm release conditions. [Draft waves](migration-plan.md) reflect structural dependencies, not an approved production migration.

**Strongest verification:** 4 of 4 bounded checks passed on matching synthetic fixtures. No real-data comparison, performance test, live workload run, or independent audit has been completed. [Results and limitations](sample-results.md).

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

The pack includes 829 SQL catalog objects, of which 827 match local catalog identities. Schema and Agent metadata is counted separately. The manifest's aggregate identity-match claim was not used; the comparison is derived from the rows. Of comparable stored module hashes, 343 agree and 1 differs; null or incomparable digests are unresolved, not matches. [Comparison](../inventory/_state/prod-pack-reconciliation.json).

Published evidence: [assets](../inventory/assets.json), [edges](../inventory/lineage.json), [jobs](../inventory/orchestration-map.json), [open questions](open-questions.md), and [DBA manifest](../exports/prod-pack/manifest.json).
