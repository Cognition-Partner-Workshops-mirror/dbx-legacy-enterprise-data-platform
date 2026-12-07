# Synthetic fixture sample results

Run: e1-wwi-pass2 · Legacy revision: 137c0c044ae9f19e3e29f16dabe02a7a863d2fce

| Sample | Source asset | Result | Boundary |
| --- | --- | --- | --- |
| S-01 | wwi-staging:function:stg.ufn_cleanstring | pass | NUL diagnostic is not asserted as portable; comparable whitespace, sentinel and case cases are separate. |
| S-02 | wwi-oltp:table:sales.orders | pass | Projection only; no identity generation, FK enforcement or customer fields. |
| S-03 | wwi-dw:procedure:integration.usp_loadfactsale | pass | A tie is detected and excluded; no winner on tied versions is asserted. |
| S-04 | wwi-dw:view:report.vw_dailysalestrend | pass | Fixed-decimal window branch only, not the full report/business metric. |

Proof: [aggregate-only receipts](sample-evidence.json), [SQL templates](sample-sql/), and [verification spec](../inventory/verification-spec.json). No production queries or real rows were compared. No persistent sample objects were created. These outcomes do not establish migration readiness.
