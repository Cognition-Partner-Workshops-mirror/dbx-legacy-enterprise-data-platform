CREATE VIEW etl.vw_RowCountReconciliation
AS
SELECT pe.BatchId,
       b.BusinessDate,
       rca.ObjectName,
       SUM(ISNULL(rca.SourceRowCount, 0)) AS SourceRowCount,
       SUM(ISNULL(rca.TargetRowCount, 0)) AS TargetRowCount,
       SUM(ISNULL(rca.InsertRowCount, 0)) AS InsertRowCount,
       SUM(ISNULL(rca.UpdateRowCount, 0)) AS UpdateRowCount,
       SUM(ISNULL(rca.RejectRowCount, 0)) AS RejectRowCount,
       SUM(ISNULL(rca.SourceRowCount, 0))
         - SUM(ISNULL(rca.TargetRowCount, 0))
         - SUM(ISNULL(rca.RejectRowCount, 0)) AS VarianceRowCount,
       CASE WHEN EXISTS (SELECT 1 FROM etl.ReconciliationExemption AS rx WHERE rx.ObjectName = rca.ObjectName)
            THEN 1 ELSE 0 END AS IsExempt
FROM etl.RowCountAudit AS rca
INNER JOIN etl.PackageExecution AS pe
        ON pe.PackageExecutionId = rca.PackageExecutionId
LEFT JOIN etl.Batch AS b
        ON b.BatchId = pe.BatchId
GROUP BY pe.BatchId, b.BusinessDate, rca.ObjectName;
