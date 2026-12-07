# Gate 1 — technical-owner approval request

- Run `e1-wwi-pass2`, session `devin-783dc56390b942d7be930b3d367d2d3f`, plugin `estate-assess@0.2.0`. Evidence revision: the pushed PR revision containing this request and the [access matrix](gate1-matrix.md). Review the [intake manifest](../estate.yaml) and [bootstrap/runbook](../.assessment/07_runbook.md).
- Scope: read the local SQL Server databases (WWI OLTP, DW and custom staging), the pinned SSIS, SQL Agent, SSAS and Power BI file exports, the read-only Databricks target reference and the `devin_dev` sandbox metadata. No Oracle or earlier run inputs. No access to production services, sample execution or sandbox writes is authorized by this gate.
- SQL known-object anchors: `WideWorldImporters.Integration.GetOrderUpdates`, `WideWorldImportersDW.Report.vw_DailySalesTrend` and `WideWorldImportersStaging.stg.ufn_CleanString`; the OLTP/DW read checks are `Sales.Orders` and the customer-provided `Fact.Sale`. Flag a scope or identity mismatch before approving.
- Limits: source-controlled definitions do not establish deployed coverage or histories; no live SSIS/Agent/SSAS/Power BI history or safe embedded PBIX model definition was verified. Lakehouse Federation cannot reach the local loopback SQL instance. Gate 2 will propose a separate sample route and DBA pack; neither is approved here.

## Blocking questions

None. All required probes passed for the stated access modes. The non-prod dependency bulk view, Federation, live runtime histories and embedded Power BI model are unavailable and are not assumed.

## Approval

Mason, approve the run PR or reply **`Gate 1 approved`**. No additional fields are needed. The assessment stops here and does not collect discovery artifacts or request production metadata until current approval is recorded and blockers are resolved.

| Gate | Run and session | Reviewed revision | Approver and role | Approval link/time | Status |
| --- | --- | --- | --- | --- | --- |
| Gate 1 | `e1-wwi-pass2` / `devin-783dc56390b942d7be930b3d367d2d3f` | Pending approval | Mason Batchelor, technical owner (requested) | — | Awaiting owner approval |
