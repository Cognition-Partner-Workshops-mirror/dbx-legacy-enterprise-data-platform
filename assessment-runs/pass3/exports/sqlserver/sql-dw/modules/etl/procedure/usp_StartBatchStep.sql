
CREATE PROCEDURE etl.usp_StartBatchStep
(
    @BatchId        BIGINT,
    @StepName       NVARCHAR(100),
    @StepSequence   INT,
    @StepGroup      NVARCHAR(50) = NULL,
    @BatchStepId    BIGINT OUTPUT
)
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;

    DECLARE @AttemptNumber INT;

    SELECT @AttemptNumber = ISNULL(MAX(bs.AttemptNumber), 0) + 1
    FROM etl.BatchStep AS bs
    WHERE bs.BatchId = @BatchId
      AND bs.StepName = @StepName;

    INSERT INTO etl.BatchStep (BatchId, StepName, StepSequence, StepGroup, Status, AttemptNumber)
    VALUES (@BatchId, @StepName, @StepSequence, @StepGroup, N'Running', @AttemptNumber);

    SET @BatchStepId = SCOPE_IDENTITY();

    SELECT @BatchStepId AS BatchStepId;

    RETURN 0;
END;
