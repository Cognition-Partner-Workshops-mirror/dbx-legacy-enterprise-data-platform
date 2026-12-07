CREATE VIEW etl.vw_SlowPackages
AS
SELECT h.PackageName,
       h.BatchId,
       h.BusinessDate,
       h.DurationSeconds,
       h.TrailingAvgDurationSeconds,
       CASE WHEN ISNULL(h.TrailingAvgDurationSeconds, 0) = 0 THEN NULL
            ELSE CAST(h.DurationSeconds AS FLOAT) / h.TrailingAvgDurationSeconds
       END AS DurationRatio
FROM etl.vw_PackageExecutionHistory AS h
WHERE h.DurationSeconds IS NOT NULL
  AND h.TrailingAvgDurationSeconds IS NOT NULL
  AND h.DurationSeconds > h.TrailingAvgDurationSeconds * 1.5;
