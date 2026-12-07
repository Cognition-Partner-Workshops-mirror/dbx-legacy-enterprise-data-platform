
CREATE PROCEDURE etl.usp_LogReject
(
    @ObjectName         NVARCHAR(200),
    @BusinessKey        NVARCHAR(200)   = NULL,
    @RejectReasonCode   NVARCHAR(50)    = N'UNSPECIFIED',
    @RejectReason       NVARCHAR(500)   = NULL,
    @BatchId            BIGINT          = NULL,
    @PackageExecutionId BIGINT          = NULL,
    @RejectStage        NVARCHAR(50)    = N'Stage'
)
AS
BEGIN
    SET NOCOUNT ON;

    EXEC etl.usp_LogRejectedRecord
         @PackageExecutionId = @PackageExecutionId,
         @BatchId            = @BatchId,
         @ObjectName         = @ObjectName,
         @BusinessKey        = @BusinessKey,
         @RejectReasonCode   = @RejectReasonCode,
         @RejectReason       = @RejectReason,
         @RejectStage        = @RejectStage;

    RETURN 0;
END
