
CREATE PROCEDURE etl.usp_EndBatchStep
(
    @BatchStepId    BIGINT,
    @Status         NVARCHAR(20) = N'Succeeded'
)
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;

    IF @Status = N'Succeeded'
       AND EXISTS (SELECT 1
                   FROM etl.PackageExecution AS pe
                   WHERE pe.BatchStepId = @BatchStepId
                     AND pe.Status IN (N'Failed', N'Running'))
        SET @Status = N'Failed';

    UPDATE etl.BatchStep
    SET Status = @Status,
        CompletedAtUtc = SYSUTCDATETIME()
    WHERE BatchStepId = @BatchStepId;

    RETURN 0;
END;
