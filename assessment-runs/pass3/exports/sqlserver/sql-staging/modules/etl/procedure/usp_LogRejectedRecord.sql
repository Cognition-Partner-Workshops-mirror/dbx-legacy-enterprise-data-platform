
CREATE PROCEDURE etl.usp_LogRejectedRecord
(
    @PackageExecutionId BIGINT = NULL,
    @BatchId            BIGINT = NULL,
    @SourceSystemCode   NVARCHAR(20) = NULL,
    @ObjectName         NVARCHAR(200),
    @BusinessKey        NVARCHAR(200) = NULL,
    @RejectReasonCode   NVARCHAR(50),
    @RejectReason       NVARCHAR(500) = NULL,
    @RejectStage        NVARCHAR(50) = N'Stage',
    @SsisErrorCode      INT = NULL,
    @SsisErrorColumn    INT = NULL,
    @RecordPayload      NVARCHAR(MAX) = NULL
)
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;

    IF @BatchId = 0 SET @BatchId = NULL;
    IF @PackageExecutionId = 0 SET @PackageExecutionId = NULL;

    INSERT INTO etl.RejectedRecord
        (PackageExecutionId, BatchId, SourceSystemCode, ObjectName, BusinessKey,
         RejectReasonCode, RejectReason, RejectStage, SsisErrorCode, SsisErrorColumn, RecordPayload)
    VALUES
        (@PackageExecutionId, @BatchId, @SourceSystemCode, @ObjectName, @BusinessKey,
         @RejectReasonCode, @RejectReason, @RejectStage, @SsisErrorCode, @SsisErrorColumn, @RecordPayload);

    UPDATE etl.PackageExecution
    SET RowsRejected = ISNULL(RowsRejected, 0) + 1
    WHERE PackageExecutionId = @PackageExecutionId;

    RETURN 0;
END;
