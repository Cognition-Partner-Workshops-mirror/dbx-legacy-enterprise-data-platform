# First-pass checkpoint — notify only

Broad mechanical assessment scanned all approved source families. This is an update, not a request for approval. Production objects, history and workload usage remain unknown.

| Source | Inventory assets | Basis |
| --- | ---: | --- |
| SQL Server OLTP | 418 | SSDT, custom declarations and reader-visible catalog |
| SQL Server DW | 337 | SSDT, custom warehouse/control declarations and reader-visible catalog |
| SQL Server staging | 270 | Staging, control and reference declarations and reader-visible catalog |
| SSIS | 420 | 206 manifest-declared packages and 214 package XML pipeline steps, counted separately |
| SQL Agent | 79 | 12 jobs, 12 schedules and 55 job steps from SQL definitions; no run history |
| SSAS MD | 14 | Canonical project cube, dimensions, data source/view and partitions. Machine-specific copies are context only. |
| Power BI | 4 | Two report layouts and two embedded semantic models with unknown definitions |

- [Assets](../inventory/assets.json) and [lineage](../inventory/lineage.json): 1,542 assets and 8,082 edge records, including 2,705 unresolved placeholders. Inferred links and unresolved links are excluded from fan metrics. [Job map](../inventory/orchestration-map.json) records 12 declared jobs.
- [Manifest](../exports/manifest.json), [safe declaration map](../exports/source/declarations.jsonl), [edge evidence](../exports/source/lineage-evidence.jsonl), and [unresolved register](../exports/source/unresolved.jsonl) map results to pinned artifacts and original lines. This is a mechanical sweep, not full procedural, transformation, or column lineage.
- 18 SSIS project references point at untracked `.database` wrappers; all 206 declared DTSX packages themselves were present. Deployment and runtime parameter values are unverified. Bulk SQL dependencies were denied; use declared constraints and parsed source where possible. Restricted PBIX models, missing histories and dynamic or external targets remain [open](../inventory/open-questions.json).
- No earlier assessments or Oracle estate files used. Oracle-bound references in approved SSIS or SQL assets remain external. No live production data was requested or read.
