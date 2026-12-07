# Synthetic fixture sample results

Run: e1-wwi-pass2 · Legacy: 137c0c044ae9f19e3e29f16dabe02a7a863d2fce · Target context: 92f6e39d4fcefc6a6b02eaf8464949a89e1382c6 · Plugin: babdca18ab31bf23269073aa48ae9ce3f78fc1ce

| Sample | Source asset | Result | Boundary |
| --- | --- | --- | --- |
| S-01 | wwi-staging:function:stg.ufn_cleanstring | pass | NUL diagnostic is not asserted as portable; comparable whitespace, sentinel and case cases are separate. |
| S-02 | wwi-oltp:table:sales.orders | pass | Projection only; no identity generation, FK enforcement or customer fields. |
| S-03 | wwi-dw:procedure:integration.usp_loadfactsale | pass | A tie is detected and excluded; no winner on tied versions is asserted. |
| S-04 | wwi-dw:view:report.vw_dailysalestrend | fail | Exact six-decimal window check exposes a decimal difference; not the full report/business metric. Differing checks: keyed_hash, ordered_numeric_and_date_aggregates. |

Proof: [aggregate-only receipts](sample-evidence.json), [SQL templates](sample-sql/), and [verification spec](../inventory/verification-spec.json). No production queries or real rows were compared. No persistent sample objects were created. These outcomes do not establish migration readiness. [Execution history and deployed-object limits](sample-execution-history.md).
