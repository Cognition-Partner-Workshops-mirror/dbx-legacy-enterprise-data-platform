
CREATE PROCEDURE Integration.usp_PopulateDateDimensionRange
(
    @BatchId            BIGINT,
    @PackageExecutionId BIGINT = NULL,
    @FromDate           DATE = NULL,
    @ToDate             DATE = NULL
)
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;

    DECLARE @OwnsExecution  BIT = 0;
    DECLARE @InsertRowCount BIGINT = 0;
    DECLARE @CurrentDate    DATE;
    DECLARE @ApacPeriod     INT;
    DECLARE @ApacPeriodDay  INT;

    IF @PackageExecutionId IS NULL
    BEGIN
        EXECUTE etl.usp_LogPackageStart
            @BatchId            = @BatchId,
            @PackageName        = N'DIM_Populate_Date_Range',
            @ProjectName        = N'WWI_Facts',
            @StepName           = N'PopulateDateDimensionRange',
            @PackageExecutionId = @PackageExecutionId OUTPUT;
        SET @OwnsExecution = 1;
    END;

    BEGIN TRY
        IF @FromDate IS NULL
            SELECT @FromDate = DATEADD(DAY, 1, MAX([Date])) FROM Dimension.[Date];

        SET @FromDate = ISNULL(@FromDate, CONVERT(DATE, '2013-01-01'));
        SET @ToDate   = ISNULL(@ToDate, DATEFROMPARTS(YEAR(SYSDATETIME()) + 2, 12, 31));

        SET @CurrentDate = @FromDate;

        SELECT @ApacPeriod = ISNULL(MAX([Apac Fiscal Period]), 1),
               @ApacPeriodDay = 0
        FROM Dimension.[Date]
        WHERE [Date] = DATEADD(DAY, -1, @FromDate);

        WHILE @CurrentDate <= @ToDate
        BEGIN
            /* APAC periods are four weeks long and roll on the 28th day. */
            SET @ApacPeriodDay = @ApacPeriodDay + 1;

            IF MONTH(@CurrentDate) = 7 AND DAY(@CurrentDate) = 1
            BEGIN
                SET @ApacPeriod = 1;
                SET @ApacPeriodDay = 1;
            END
            ELSE IF @ApacPeriodDay > 28
            BEGIN
                SET @ApacPeriod = @ApacPeriod + 1;
                SET @ApacPeriodDay = 1;
            END;

            INSERT INTO Dimension.[Date]
            (
                [Date], [Day Number], [Day], [Day of Week], [Day of Week Number],
                [Month], [Short Month], [Calendar Month Number],
                [Calendar Quarter Number], [Calendar Year],
                [NA Fiscal Year], [NA Fiscal Year Label], [NA Fiscal Period],
                [NA Fiscal Period Label], [NA Is Period End], [NA Is Quarter End],
                [NA Is Year End],
                [EU Fiscal Year], [EU Fiscal Period], [EU ISO Week Number],
                [APAC Fiscal Year], [APAC Fiscal Period],
                [Is Weekend NA], [Is Reserved Member], [Last Load Batch Id]
            )
            SELECT
                @CurrentDate,
                DAY(@CurrentDate),
                CONVERT(NVARCHAR(10), DAY(@CurrentDate)),
                DATENAME(WEEKDAY, @CurrentDate),
                ((DATEDIFF(DAY, N'1900-01-01', @CurrentDate) + 0) % 7) + 1,
                DATENAME(MONTH, @CurrentDate),
                LEFT(DATENAME(MONTH, @CurrentDate), 3),
                MONTH(@CurrentDate),
                DATEPART(QUARTER, @CurrentDate),
                YEAR(@CurrentDate),
                /* NA fiscal year = calendar year, one period per calendar month. */
                YEAR(@CurrentDate),
                CONCAT(N'FY', YEAR(@CurrentDate)),
                MONTH(@CurrentDate),
                CONCAT(N'FY', YEAR(@CurrentDate), N'-P', MONTH(@CurrentDate)),
                CASE WHEN @CurrentDate = EOMONTH(@CurrentDate) THEN 1 ELSE 0 END,
                CASE WHEN MONTH(@CurrentDate) IN (3, 6, 9, 12)
                          AND @CurrentDate = EOMONTH(@CurrentDate) THEN 1 ELSE 0 END,
                CASE WHEN MONTH(@CurrentDate) = 12 AND DAY(@CurrentDate) = 31 THEN 1 ELSE 0 END,
                CASE WHEN MONTH(@CurrentDate) >= 4 THEN YEAR(@CurrentDate) + 1
                     ELSE YEAR(@CurrentDate) END,
                CASE WHEN MONTH(@CurrentDate) >= 4 THEN MONTH(@CurrentDate) - 3
                     ELSE MONTH(@CurrentDate) + 9 END,
                DATEPART(ISO_WEEK, @CurrentDate),
                CASE WHEN MONTH(@CurrentDate) >= 7 THEN YEAR(@CurrentDate) + 1
                     ELSE YEAR(@CurrentDate) END,
                @ApacPeriod,
                CASE WHEN DATEPART(WEEKDAY, @CurrentDate) IN (1, 7) THEN 1 ELSE 0 END,
                0,
                @BatchId
            WHERE NOT EXISTS (SELECT 1 FROM Dimension.[Date] AS d WHERE d.[Date] = @CurrentDate);

            SET @InsertRowCount = @InsertRowCount + @@ROWCOUNT;
            SET @CurrentDate = DATEADD(DAY, 1, @CurrentDate);
        END;

        EXECUTE etl.usp_LogRowCount
            @PackageExecutionId = @PackageExecutionId,
            @ObjectName         = N'Dimension.Date',
            @InsertRowCount     = @InsertRowCount;

        IF @OwnsExecution = 1
            EXECUTE etl.usp_LogPackageEnd
                @PackageExecutionId = @PackageExecutionId,
                @Status             = N'Succeeded',
                @RowsInserted       = @InsertRowCount;
    END TRY
    BEGIN CATCH
        DECLARE @ErrorMessage NVARCHAR(MAX) = ERROR_MESSAGE();

        DECLARE @ErrorNumber INT = ERROR_NUMBER();
        EXECUTE etl.usp_LogError
            @PackageExecutionId = @PackageExecutionId,
            @BatchId            = @BatchId,
            @ErrorSeverity      = N'Error',
            @ErrorCode          = @ErrorNumber,
            @SourceName         = N'Dimension.Date',
            @SourceComponent    = N'Calendar extension',
            @ProcedureName      = N'Integration.usp_PopulateDateDimensionRange',
            @ErrorDescription   = @ErrorMessage;

        IF @OwnsExecution = 1
            EXECUTE etl.usp_LogPackageEnd
                @PackageExecutionId = @PackageExecutionId,
                @Status             = N'Failed';

        THROW;
    END CATCH;

    RETURN 0;
END;
