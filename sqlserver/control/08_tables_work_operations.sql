/*
    Objects       : Operational work.* scratch tables used by the error-handling
                    (ssis/15_error_handling) and maintenance (ssis/99_maintenance)
                    SSIS packages:
                      work.RejectRoutingSet, work.RejectRoutingHistory,
                      work.RejectEscalation, work.BadFileQueue,
                      work.RowCountReconciliation, work.RowCountFailure,
                      work.StagingPurgePlan, work.IndexMaintenancePlan,
                      work.StatisticsRefreshPlan, work.FileArchiveQueue,
                      work.ConfigurationValidation, work.VolumeSpaceCheck,
                      work.VolumeGrowthProjection, work.VolumeShortfall
    Deploy target : WideWorldImporters_Staging and WideWorldImportersDW
    Deploy order  : after 01_schemas.sql
*/

SET NOCOUNT ON;
GO

IF OBJECT_ID(N'work.RejectRoutingSet', N'U') IS NULL
BEGIN
    CREATE TABLE work.RejectRoutingSet
    (
        RejectedRecordId        INT             NULL,
        BatchId                 INT             NULL,
        ObjectName              NVARCHAR(128)   NULL,
        RejectStage             NVARCHAR(20)    NULL,
        RejectReasonCode        NVARCHAR(40)    NULL,
        RejectReasonDescription NVARCHAR(400)   NULL,
        SourceKey               NVARCHAR(200)   NULL,
        RejectedAtUtc           DATETIME        NULL,
        AgeDays                 INT             NULL
    );
END;
GO

IF OBJECT_ID(N'work.RejectRoutingHistory', N'U') IS NULL
BEGIN
    CREATE TABLE work.RejectRoutingHistory
    (
        RejectedRecordId        INT             NULL,
        BatchId                 INT             NULL,
        ObjectName              NVARCHAR(128)   NULL,
        RejectStage             NVARCHAR(20)    NULL,
        RejectReasonCode        NVARCHAR(40)    NULL,
        RejectReasonDescription NVARCHAR(400)   NULL,
        SourceKey               NVARCHAR(200)   NULL,
        RejectedAtUtc           DATETIME        NULL,
        AgeDays                 INT             NULL,
        IsEscalated             BIT             NULL,
        RejectFileLine          NVARCHAR(400)   NULL
    );
END;
GO

IF OBJECT_ID(N'work.RejectEscalation', N'U') IS NULL
BEGIN
    CREATE TABLE work.RejectEscalation
    (
        RejectedRecordId        INT             NULL,
        BatchId                 INT             NULL,
        ObjectName              NVARCHAR(128)   NULL,
        RejectStage             NVARCHAR(20)    NULL,
        RejectReasonCode        NVARCHAR(40)    NULL,
        RejectReasonDescription NVARCHAR(400)   NULL,
        SourceKey               NVARCHAR(200)   NULL,
        RejectedAtUtc           DATETIME        NULL,
        AgeDays                 INT             NULL,
        IsEscalated             BIT             NULL,
        RejectFileLine          NVARCHAR(400)   NULL
    );
END;
GO

IF OBJECT_ID(N'work.BadFileQueue', N'U') IS NULL
BEGIN
    CREATE TABLE work.BadFileQueue
    (
        BadFileQueueId          BIGINT          IDENTITY(1, 1)  NOT NULL,
        FileName                NVARCHAR(260)   NULL,
        FilePath                NVARCHAR(500)   NULL,
        QuarantineReasonCode    NVARCHAR(40)    NULL,
        DetectedAtUtc           DATETIME2(3)    NULL,
        IsMoved                 BIT             NOT NULL
            CONSTRAINT DF_BadFileQueue_IsMoved DEFAULT (0),
        MovedAtUtc              DATETIME2(3)    NULL,
        CONSTRAINT PK_BadFileQueue PRIMARY KEY CLUSTERED (BadFileQueueId)
    );
END;
GO

IF OBJECT_ID(N'work.RowCountReconciliation', N'U') IS NULL
BEGIN
    CREATE TABLE work.RowCountReconciliation
    (
        BatchId                 INT             NULL,
        ObjectName              NVARCHAR(128)   NULL,
        SourceRowCount          INT             NULL,
        StagingRowCount         INT             NULL,
        TargetRowCount          INT             NULL,
        RejectedRowCount        INT             NULL,
        TolerancePercent        DECIMAL(18, 2)  NULL,
        ExplanationCode         NVARCHAR(40)    NULL
    );
END;
GO

IF OBJECT_ID(N'work.RowCountFailure', N'U') IS NULL
BEGIN
    CREATE TABLE work.RowCountFailure
    (
        BatchId                 INT             NULL,
        ObjectName              NVARCHAR(128)   NULL,
        SourceRowCount          INT             NULL,
        StagingRowCount         INT             NULL,
        TargetRowCount          INT             NULL,
        RejectedRowCount        INT             NULL,
        TolerancePercent        DECIMAL(18, 2)  NULL,
        ExplanationCode         NVARCHAR(40)    NULL,
        ExpectedTargetRowCount  INT             NULL,
        DifferenceRowCount      INT             NULL,
        DifferencePercent       DECIMAL(18, 2)  NULL,
        ReconciliationName      NVARCHAR(100)   NULL,
        VarianceStatus          NVARCHAR(30)    NULL
    );
END;
GO

IF OBJECT_ID(N'work.StagingPurgePlan', N'U') IS NULL
BEGIN
    CREATE TABLE work.StagingPurgePlan
    (
        SchemaName              SYSNAME         NOT NULL,
        TableName               SYSNAME         NOT NULL,
        LoadDateColumn          SYSNAME         NULL,
        RetentionDays           INT             NULL,
        CutoffDate              DATE            NULL,
        EstimatedRows           BIGINT          NULL
    );
END;
GO

IF OBJECT_ID(N'work.IndexMaintenancePlan', N'U') IS NULL
BEGIN
    CREATE TABLE work.IndexMaintenancePlan
    (
        SchemaName              SYSNAME         NOT NULL,
        TableName               SYSNAME         NOT NULL,
        IndexName               SYSNAME         NOT NULL,
        IndexTypeCode           NVARCHAR(20)    NOT NULL,
        FragmentationPercent    FLOAT           NULL,
        PageCount               BIGINT          NULL,
        PlannedAction           NVARCHAR(30)    NOT NULL
    );
END;
GO

IF OBJECT_ID(N'work.StatisticsRefreshPlan', N'U') IS NULL
BEGIN
    CREATE TABLE work.StatisticsRefreshPlan
    (
        SchemaName              SYSNAME         NOT NULL,
        TableName               SYSNAME         NOT NULL,
        StatisticsName          SYSNAME         NOT NULL,
        ModifiedRowCount        BIGINT          NULL,
        RefreshMode             NVARCHAR(20)    NOT NULL
    );
END;
GO

IF OBJECT_ID(N'work.FileArchiveQueue', N'U') IS NULL
BEGIN
    CREATE TABLE work.FileArchiveQueue
    (
        FileName                NVARCHAR(260)   NULL,
        FilePath                NVARCHAR(500)   NULL,
        FeedCode                NVARCHAR(40)    NULL,
        ProcessedAtUtc          DATETIME2(3)    NULL
    );
END;
GO

IF OBJECT_ID(N'work.ConfigurationValidation', N'U') IS NULL
BEGIN
    CREATE TABLE work.ConfigurationValidation
    (
        ConfigurationKey        NVARCHAR(100)   NOT NULL,
        EnvironmentCode         NVARCHAR(10)    NULL,
        CheckTypeCode           NVARCHAR(30)    NOT NULL,
        CheckStatus             NVARCHAR(20)    NOT NULL,
        DetailText              NVARCHAR(1000)  NULL
    );
END;
GO

IF OBJECT_ID(N'work.VolumeSpaceCheck', N'U') IS NULL
BEGIN
    CREATE TABLE work.VolumeSpaceCheck
    (
        VolumeMountPoint        NVARCHAR(128)   NOT NULL,
        TotalBytes              BIGINT          NULL,
        AvailableBytes          BIGINT          NULL,
        FreePercent             DECIMAL(9, 2)   NULL,
        DatabaseName            NVARCHAR(128)   NULL,
        FileTypeCode            NVARCHAR(10)    NULL,
        CheckedAtUtc            DATETIME2(3)    NULL
    );
END;
GO

IF OBJECT_ID(N'work.VolumeGrowthProjection', N'U') IS NULL
BEGIN
    CREATE TABLE work.VolumeGrowthProjection
    (
        VolumeMountPoint        NVARCHAR(128)   NOT NULL,
        ProjectedBytes          BIGINT          NULL,
        BasisDescription        NVARCHAR(400)   NULL,
        CheckedAtUtc            DATETIME2(3)    NULL
    );
END;
GO

IF OBJECT_ID(N'work.VolumeShortfall', N'U') IS NULL
BEGIN
    CREATE TABLE work.VolumeShortfall
    (
        VolumeMountPoint        NVARCHAR(128)   NULL,
        FreePercent             INT             NULL,
        AvailableGb             INT             NULL,
        DatabaseName            NVARCHAR(128)   NULL,
        FileTypeCode            NVARCHAR(10)    NULL,
        ProjectedGb             INT             NULL,
        HasShortfall            BIT             NULL,
        SeverityCode            NVARCHAR(10)    NULL,
        HeadroomGb              INT             NULL,
        CheckName               NVARCHAR(100)   NULL,
        CheckStatus             NVARCHAR(20)    NULL,
        DetailText              NVARCHAR(2000)  NULL
    );
END;
GO
