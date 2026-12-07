CREATE VIEW etl.vw_PackageExecutionHistory
AS
SELECT pe.PackageExecutionId,
       pe.BatchId,
       b.BusinessDate,
       pe.PackageName,
       pe.ProjectName,
       pe.Status,
       pe.AttemptNumber,
       pe.StartedAtUtc,
       pe.CompletedAtUtc,
       pe.DurationSeconds,
       pe.RowsRead,
       pe.RowsInserted,
       pe.RowsUpdated,
       pe.RowsRejected,
       AVG(CAST(pe.DurationSeconds AS FLOAT))
           OVER (PARTITION BY pe.PackageName ORDER BY pe.StartedAtUtc
                 ROWS BETWEEN 30 PRECEDING AND 1 PRECEDING)                       AS TrailingAvgDurationSeconds,
       ROW_NUMBER() OVER (PARTITION BY pe.PackageName ORDER BY pe.StartedAtUtc DESC) AS RecencyRank
FROM etl.PackageExecution AS pe
LEFT JOIN etl.Batch AS b
       ON b.BatchId = pe.BatchId;
