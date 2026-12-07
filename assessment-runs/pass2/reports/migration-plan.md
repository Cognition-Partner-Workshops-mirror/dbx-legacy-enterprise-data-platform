# Migration plan (provisional)

Run: e1-wwi-pass2 · Legacy: 137c0c044ae9f19e3e29f16dabe02a7a863d2fce · Target context: 92f6e39d4fcefc6a6b02eaf8464949a89e1382c6 · Plugin: babdca18ab31bf23269073aa48ae9ce3f78fc1ce

## Recommendation

The published proposals are defaults for owner review, not approved implementations. Present no retirement: the pack has 14 declared gaps, no observed usage, and incomplete dependency evidence. Prioritize the [open questions](open-questions.md) on deployed coverage, dynamic paths, and workload capture. The application identity boundary and calendar-sensitive scheduling must be confirmed separately.

| Disposition | Assets |
| --- | --- |
| Migrate | 1292 |
| Refactor | 1 |
| Repoint | 18 |
| Undecided | 236 |

The [target map](../inventory/target-map.json) uses proposed paths in the read-only migration catalog as design names. All Databricks sample queries used the approved sandbox route and created no persistent objects. No migration write is authorized. Prefer review of the bounded Daily Sales slice after structural prerequisites are confirmed; its usage and release order are not proven.

## Dependency waves and packages

| Wave | Packages | Readiness |
| --- | --- | --- |
| 1 | 38 | Confirm prerequisites before implementation |
| 2 | 6 | Confirm prerequisites before implementation |
| 3 | 2 | Confirm prerequisites before implementation |
| 4 | 2 | Confirm prerequisites before implementation |
| 5 | 1 | Confirm prerequisites before implementation |
| 6 | 1 | Confirm prerequisites before implementation |
| 7 | 1 | Confirm prerequisites before implementation |
| 8 | 2 | Confirm prerequisites before implementation |
| 9 | 2 | Confirm prerequisites before implementation |
| 10 | 3 | Confirm prerequisites before implementation |
| 11 | 4 | Confirm prerequisites before implementation |
| 12 | 4 | Confirm prerequisites before implementation |
| 13 | 29 | Confirm prerequisites before implementation |
| 14 | 14 | Confirm prerequisites before implementation |
| 15 | 6 | Confirm prerequisites before implementation |
| 16 | 5 | Confirm prerequisites before implementation |
| 17 | 2 | Confirm prerequisites before implementation |

Use the [full work package list](../inventory/work-packages.json) for asset membership, target names, prerequisite packages, check references and acceptance criteria. The graph includes 344 resolved inferred ordering edges, excluded from measured fan and reach per the lineage skill. Shared cutovers (26) are grouped in the [cycle register](../inventory/_state/planning-evidence.json). Cycles too large for the 20-asset schema limit share one wave and cutover identifier across multiple packages. Their order is not a runnable schedule. Unresolved links and undecided dispositions are holds, not implicit waivers. Less than five assets is intentional for samples, cutover groups and small dependency layers.

P50/P90 values are **uncalibrated schema placeholders**, not zero-effort estimates. The required enum `tier_defaults` is also a placeholder; no tier defaults were applied. Synthetic samples do not measure full conversions, production data movement, warehouse sizing, customer testing, or owner coordination. Do not aggregate placeholders. Re-estimate from separately measured conversions after owners approve scope and input coverage.
