
CREATE VIEW ref.vw_UnmappedSourceCode
AS
SELECT
    r.CodeDomainCode,
    r.SourceSystemCode,
    r.SourceCodeValue,
    SourceObjectName    = MIN(r.SourceObjectName),
    SourceColumnName    = MIN(r.SourceColumnName),
    ObservationCount    = COUNT_BIG(*),
    TotalOccurrenceCount = SUM(CONVERT(BIGINT, r.OccurrenceCount)),
    FirstObservedAtUtc  = MIN(r.RejectedAtUtc),
    LastObservedAtUtc   = MAX(r.RejectedAtUtc),
    LastBatchId         = MAX(r.BatchId)
FROM
(
    --  The domain is carried in the reject payload written by
    --  ref.usp_ReportUnmappedCodes; it is pulled back out here because
    --  err.RejectedLookupFailure has no domain column of its own.
    SELECT
        CodeDomainCode = SUBSTRING(f.RecordPayload,
                                   CHARINDEX(N'"DOMAIN":"', f.RecordPayload) + 10,
                                   CHARINDEX(N'","CODE":"', f.RecordPayload)
                                       - CHARINDEX(N'"DOMAIN":"', f.RecordPayload) - 10),
        f.SourceSystemCode,
        SourceCodeValue = f.LookupValue,
        f.SourceObjectName,
        SourceColumnName = f.LookupColumnName,
        f.OccurrenceCount,
        f.RejectedAtUtc,
        f.BatchId
    FROM err.RejectedLookupFailure AS f
    WHERE f.RejectReasonCode = N'REF_UNMAPPED_CODE'
      AND CHARINDEX(N'"DOMAIN":"', f.RecordPayload) > 0
      AND CHARINDEX(N'","CODE":"', f.RecordPayload) > CHARINDEX(N'"DOMAIN":"', f.RecordPayload)
) AS r
WHERE NOT EXISTS
      (
          SELECT 1
          FROM ref.CodeCrosswalk AS x
          WHERE x.CodeDomainCode   = r.CodeDomainCode
            AND x.SourceSystemCode = r.SourceSystemCode
            AND x.SourceCodeValue  = r.SourceCodeValue
            AND x.EffectiveToDate IS NULL
      )
GROUP BY
    r.CodeDomainCode,
    r.SourceSystemCode,
    r.SourceCodeValue;
