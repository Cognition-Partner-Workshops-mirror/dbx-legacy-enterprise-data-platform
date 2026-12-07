CREATE VIEW etl.vw_WatermarkStatus
AS
SELECT w.SourceSystemCode,
       ss.SourceSystemName,
       ss.Platform,
       w.ObjectName,
       w.WatermarkType,
       w.LastValue,
       w.PreviousValue,
       w.LastLoadedAtUtc,
       w.IsLocked,
       DATEDIFF(HOUR, w.LastLoadedAtUtc, SYSUTCDATETIME()) AS HoursSinceLastLoad
FROM etl.Watermark AS w
LEFT JOIN etl.SourceSystem AS ss
       ON ss.SourceSystemCode = w.SourceSystemCode;
