CREATE VIEW etl.vw_RejectSummary
AS
SELECT rr.BatchId,
       rr.ObjectName,
       rr.RejectStage,
       rr.RejectReasonCode,
       COUNT(*)                                        AS RejectCount,
       SUM(CASE WHEN rr.IsReprocessed = 1 THEN 1 ELSE 0 END) AS ReprocessedCount,
       MIN(rr.LoggedAtUtc)                             AS FirstSeenUtc,
       MAX(rr.LoggedAtUtc)                             AS LastSeenUtc
FROM etl.RejectedRecord AS rr
GROUP BY rr.BatchId, rr.ObjectName, rr.RejectStage, rr.RejectReasonCode;
