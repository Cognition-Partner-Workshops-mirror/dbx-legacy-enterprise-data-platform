CREATE VIEW etl.vw_BatchStatus
AS
SELECT b.BatchId,
       b.BatchName,
       b.BatchType,
       b.BusinessDate,
       b.EnvironmentCode,
       b.Status,
       b.StartedAtUtc,
       b.CompletedAtUtc,
       DATEDIFF(MINUTE, b.StartedAtUtc, ISNULL(b.CompletedAtUtc, SYSUTCDATETIME())) AS ElapsedMinutes,
       COUNT(pe.PackageExecutionId)                                                  AS PackageCount,
       SUM(CASE WHEN pe.Status = N'Failed' THEN 1 ELSE 0 END)                        AS FailedPackageCount,
       SUM(CASE WHEN pe.Status = N'Running' THEN 1 ELSE 0 END)                       AS RunningPackageCount,
       SUM(ISNULL(pe.RowsInserted, 0))                                               AS RowsInserted,
       SUM(ISNULL(pe.RowsRejected, 0))                                               AS RowsRejected
FROM etl.Batch AS b
LEFT JOIN etl.PackageExecution AS pe
       ON pe.BatchId = b.BatchId
GROUP BY b.BatchId, b.BatchName, b.BatchType, b.BusinessDate, b.EnvironmentCode,
         b.Status, b.StartedAtUtc, b.CompletedAtUtc;
