#!/usr/bin/env python3
"""Emit WWI_Aggregates against the deployed warehouse and reporting views."""

from pathlib import Path
import sys

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[1]
sys.path.insert(0, str(ROOT / "tools" / "ssisgen"))

import project  # noqa: E402
from patterns import CONN_DW, CONN_STAGING, standard_parameters  # noqa: E402
from ssisgen import ExecuteSql, Package  # noqa: E402

PROJECT = "WWI_Aggregates"
CONNECTIONS = (CONN_STAGING, CONN_DW)
STAGING = "[WideWorldImporters_Staging]"
DAILY_DATES = (("RefreshFromDate", "1900-01-01", "string"), ("RefreshToDate", "1900-01-01", "string"))
PERIOD = ("AccountingPeriodCode", "1900-01", "string")
PRIOR_PERIODS = ("RebuildPriorPeriods", 0, "int")
CALENDAR_MONTH = """
DECLARE @CalendarMonth date=NULLIF(CONVERT(date,@AccountingPeriodCode+N'-01'),'19000101');
"""
PREVIOUS_MONTH = "DATEADD(month,-1,DATEFROMPARTS(YEAR(SYSUTCDATETIME()),MONTH(SYSUTCDATETIME()),1))"
COUNTERS = ("RowsRead", "RowsLanded", "RowsInserted", "RowsUpdated", "RowsDeleted")


def literal(value):
    return "N'" + value.replace("'", "''") + "'"


def package(name, target, sql, params=(), *, watermark=False):
    pkg = Package("AGG_" + name, "Refresh and audit " + target + ".")
    standard_parameters(pkg, source_system="WWIDW")
    pkg.use_connection(*CONNECTIONS)
    declarations = []
    args = ["@BatchId bigint"]
    values = ["@BatchId"]
    bindings = [("$Package::BatchId", 0, "LONG")]
    for counter in COUNTERS:
        args.append(f"@{counter} bigint OUTPUT")
        values.append(f"@{counter} OUTPUT")
    for index, (param, value, dtype) in enumerate(params, 1):
        pkg.add_parameter(param, value, dtype=dtype)
        sql_type, binding = ("int", "LONG") if dtype == "int" else ("nvarchar(20)", "NVARCHAR")
        declarations.append(f"DECLARE @{param} {sql_type}=?;")
        args.append(f"@{param} {sql_type}")
        values.append(f"@{param}")
        bindings.append((f"$Package::{param}", index, binding))
    stamp = f"""
    DECLARE @WatermarkTo nvarchar(50)=CONVERT(nvarchar(50),SYSUTCDATETIME(),126);
    EXEC {STAGING}.etl.usp_SetWatermark @SourceSystemCode=N'WWIDW',@ObjectName={literal(target)},
         @WatermarkTo=@WatermarkTo,@PackageExecutionId=@PackageExecutionId;
""" if watermark else ""
    task_sql = f"""SET NOCOUNT ON;
SET XACT_ABORT ON;
DECLARE @BatchId bigint=?,@PackageExecutionId bigint,
    @RowsRead bigint=0,@RowsLanded bigint=NULL,@RowsInserted bigint=0,@RowsUpdated bigint=0,@RowsDeleted bigint=0;
{chr(10).join(declarations)}
EXEC {STAGING}.etl.usp_LogPackageStart @BatchId=@BatchId,@PackageName={literal(pkg.name)},
    @ProjectName=N'{PROJECT}',@PackageExecutionId=@PackageExecutionId OUTPUT;
BEGIN TRY
    BEGIN TRANSACTION;
    EXEC sys.sp_executesql {literal(sql)}, {literal(', '.join(args))}, {', '.join(values)};
    EXEC {STAGING}.etl.usp_LogRowCount @PackageExecutionId=@PackageExecutionId,
        @ObjectName={literal(target)},@SourceRowCount=@RowsRead,@TargetRowCount=@RowsLanded,
        @InsertRowCount=@RowsInserted,@UpdateRowCount=@RowsUpdated,@DeleteRowCount=@RowsDeleted;
    {stamp}
    EXEC {STAGING}.etl.usp_LogPackageEnd @PackageExecutionId=@PackageExecutionId,
        @Status=N'Succeeded',@RowsRead=@RowsRead,@RowsInserted=@RowsInserted,
        @RowsUpdated=@RowsUpdated,@RowsDeleted=@RowsDeleted;
    COMMIT TRANSACTION;
END TRY
BEGIN CATCH
    IF XACT_STATE()<>0 ROLLBACK TRANSACTION;
    DECLARE @Code int=ERROR_NUMBER(),@Message nvarchar(max)=ERROR_MESSAGE();
    EXEC {STAGING}.etl.usp_LogError @PackageExecutionId=@PackageExecutionId,@BatchId=@BatchId,
        @SourceName={literal(pkg.name)},@ErrorCode=@Code,@ErrorDescription=@Message;
    EXEC {STAGING}.etl.usp_LogPackageEnd @PackageExecutionId=@PackageExecutionId,@Status=N'Failed';
    THROW;
END CATCH;"""
    pkg.add(ExecuteSql("Refresh and Audit " + target, CONN_DW, task_sql, parameter_bindings=bindings, timeout=1800))
    return pkg


def procedure(name, target, sql, params=(), *, watermark=False):
    return package("Refresh_" + name, "Aggregate." + target, f"""
DECLARE @WarehouseExecutionId bigint;
EXEC etl.usp_LogPackageStart @BatchId=NULL,@PackageName={literal('AGG_Refresh_' + name)},
     @ProjectName=N'{PROJECT}',@PackageExecutionId=@WarehouseExecutionId OUTPUT;
{sql}
SELECT @RowsRead=COALESCE(SUM(SourceRowCount),0),@RowsInserted=COALESCE(SUM(InsertRowCount),0),
       @RowsLanded=SUM(TargetRowCount),
       @RowsUpdated=COALESCE(SUM(UpdateRowCount),0),@RowsDeleted=COALESCE(SUM(DeleteRowCount),0)
FROM etl.RowCountAudit WHERE PackageExecutionId=@WarehouseExecutionId;
EXEC etl.usp_LogPackageEnd @PackageExecutionId=@WarehouseExecutionId,@Status=N'Succeeded',
     @RowsRead=@RowsRead,@RowsInserted=@RowsInserted,@RowsUpdated=@RowsUpdated,@RowsDeleted=@RowsDeleted;
""", params, watermark=watermark)


def daily_sales():
    return procedure("DailySalesSummary", "Daily Sales Summary", """
DECLARE @FromDate date=NULLIF(CONVERT(date,@RefreshFromDate),'19000101'),
        @ToDate date=NULLIF(CONVERT(date,@RefreshToDate),'19000101');
IF @FromDate>COALESCE(@ToDate,CONVERT(date,SYSUTCDATETIME()))
    THROW 51000,N'RefreshFromDate must not follow RefreshToDate.',1;
EXEC Integration.usp_RefreshAggregateDailySales @BatchId=@BatchId,@PackageExecutionId=@WarehouseExecutionId,
     @FromDate=@FromDate,@ToDate=@ToDate,@TrailingDays=10;
""", DAILY_DATES, watermark=True)


def daily_inventory():
    return procedure("DailyInventoryHealth", "Daily Inventory Health", """
DECLARE @ToDate date=COALESCE(NULLIF(CONVERT(date,@RefreshToDate),'19000101'),
                              DATEADD(day,-1,CONVERT(date,SYSUTCDATETIME()))),
        @SnapshotDate date=NULLIF(CONVERT(date,@RefreshFromDate),'19000101');
SET @SnapshotDate=COALESCE(@SnapshotDate,@ToDate);
IF @SnapshotDate>@ToDate THROW 51000,N'RefreshFromDate must not follow RefreshToDate.',1;
WHILE @SnapshotDate<=@ToDate
BEGIN
    EXEC Integration.usp_RefreshAggregateInventoryHealth @BatchId=@BatchId,
         @PackageExecutionId=@WarehouseExecutionId,@SnapshotDate=@SnapshotDate;
    SET @SnapshotDate=DATEADD(day,1,@SnapshotDate);
END;
""", DAILY_DATES, watermark=True)


def monthly(name, target, proc, *, current_month=False):
    default = ("DATEFROMPARTS(YEAR(SYSUTCDATETIME()),MONTH(SYSUTCDATETIME()),1)"
               if current_month else PREVIOUS_MONTH)
    return procedure(name, target, CALENDAR_MONTH + f"""
SET @CalendarMonth=COALESCE(@CalendarMonth,{default});
IF @RebuildPriorPeriods<0 THROW 51000,N'RebuildPriorPeriods must be nonnegative.',1;
DECLARE @Month date=DATEADD(month,-@RebuildPriorPeriods,@CalendarMonth);
WHILE @Month<=@CalendarMonth
BEGIN
    EXEC Integration.{proc} @BatchId=@BatchId,
         @PackageExecutionId=@WarehouseExecutionId,@CalendarMonth=@Month;
    SET @Month=DATEADD(month,1,@Month);
END;
""", (PERIOD, PRIOR_PERIODS))


def finance_close():
    return procedure("FinanceCloseSummary", "Finance Close Summary", CALENDAR_MONTH + """
DECLARE @FiscalYear int=YEAR(@CalendarMonth),@FiscalPeriod int=MONTH(@CalendarMonth);
EXEC Integration.usp_RefreshAggregateFinanceClose @BatchId=@BatchId,
    @PackageExecutionId=@WarehouseExecutionId,@FiscalYear=@FiscalYear,@FiscalPeriod=@FiscalPeriod;
""", (PERIOD,))


def regional_sales():
    return package("Refresh_RegionalSalesPerformance", "Aggregate.Regional Sales Performance", CALENDAR_MONTH + f"""
SET @CalendarMonth=COALESCE(@CalendarMonth,{PREVIOUS_MONTH});
IF @RebuildPriorPeriods<0 THROW 51000,N'RebuildPriorPeriods must be nonnegative.',1;
DECLARE @From date=DATEADD(month,-@RebuildPriorPeriods,@CalendarMonth),
        @To date=DATEADD(month,1,@CalendarMonth);
DELETE FROM Aggregate.[Regional Sales Performance] WHERE [Calendar Month]>=@From AND [Calendar Month]<@To;
SET @RowsDeleted=@@ROWCOUNT;
;WITH Sales AS (
    SELECT s.*,DATEFROMPARTS(YEAR(s.[Invoice Date Key]),MONTH(s.[Invoice Date Key]),1) AS BucketDate,
        CASE s.[Region Code] WHEN N'EU' THEN d.[EU Fiscal Year]
             WHEN N'APAC' THEN d.[APAC Fiscal Year] ELSE d.[Fiscal Year] END AS FiscalYear,
        CASE s.[Region Code] WHEN N'EU' THEN d.[EU Fiscal Period]
             WHEN N'APAC' THEN d.[APAC Fiscal Period] ELSE d.[Fiscal Month Number] END AS FiscalPeriod
    FROM Fact.[Sale] s JOIN Dimension.[Date] d ON d.[Date]=s.[Invoice Date Key]
    WHERE s.[Invoice Date Key]>=@From AND s.[Invoice Date Key]<@To
      AND s.[Region Code] IS NOT NULL AND ISNULL(s.[Correction Type Code],N'ORIG')<>N'REV'
)
INSERT Aggregate.[Regional Sales Performance] (
    [Fiscal Year],[Fiscal Period],[Calendar Month],[Region Code],[Sales Territory Key],[Sales Channel Key],
    [Local Currency Code],[Order Count],[Invoice Count],[Active Customer Count],[Active Salesperson Count],
    [Net Sales Local],[Net Sales Daily Rate],[Gross Margin Reporting],[Margin Percent],[Sales Tax Collected],
    [Refresh Batch Id],[Refreshed Datetime]
)
SELECT MAX(COALESCE(FiscalYear,YEAR(BucketDate))),MAX(COALESCE(FiscalPeriod,MONTH(BucketDate))),BucketDate,
    [Region Code],COALESCE([Sales Territory Key],0),COALESCE([Sales Channel Key],0),
    CASE WHEN COUNT(DISTINCT [Transaction Currency Code])=1 THEN MAX([Transaction Currency Code]) END,
    COUNT(DISTINCT [Order Number]),COUNT(DISTINCT [Invoice Number]),COUNT(DISTINCT [Customer Key]),
    COUNT(DISTINCT [Salesperson Key]),
    CASE WHEN COUNT(DISTINCT [Transaction Currency Code])=1 THEN SUM([Net Amount]) END,
    SUM([Net Amount Reporting]),SUM([Gross Margin Amount]*[FX Rate To Reporting]),
    100.0*SUM([Gross Margin Amount]*[FX Rate To Reporting])/NULLIF(SUM([Net Amount Reporting]),0),
    CASE WHEN COUNT(DISTINCT [Transaction Currency Code])=1 THEN SUM([Tax Amount]) END,
    @BatchId,SYSUTCDATETIME()
FROM Sales
GROUP BY BucketDate,[Region Code],COALESCE([Sales Territory Key],0),COALESCE([Sales Channel Key],0);
SET @RowsInserted=@@ROWCOUNT;
SET @RowsRead=@RowsInserted;
""", (PERIOD, PRIOR_PERIODS))


def rolling():
    return package("Refresh_CustomerRolling12Month", "Aggregate.Customer Rolling 12 Month",
                   CALENDAR_MONTH + f"""
SET @CalendarMonth=COALESCE(@CalendarMonth,{PREVIOUS_MONTH});
IF @RollingMonths NOT BETWEEN 1 AND 120 THROW 51000,N'RollingMonths must be between 1 and 120.',1;
DECLARE @Start date=DATEADD(month,1-@RollingMonths,@CalendarMonth),@End date=DATEADD(month,1,@CalendarMonth);
DELETE FROM Aggregate.[Customer Rolling 12 Month] WHERE [Calendar Month]>=@Start AND [Calendar Month]<@End;
SET @RowsDeleted=@@ROWCOUNT;
INSERT Aggregate.[Customer Rolling 12 Month] (
    [Customer Key],[Month Offset],[Calendar Month],[Region Code],[Order Count],[Net Revenue Reporting],
    [Gross Margin Reporting],[Distinct Product Count],[Refresh Batch Id],[Refreshed Datetime]
)
SELECT s.[Customer Key],DATEDIFF(month,d.Bucket,@CalendarMonth),d.Bucket,
    COALESCE(MAX(c.[Region Code]),MAX(s.[Region Code]),N'UNK'),
    COUNT(DISTINCT s.[Order Number]),SUM(s.[Net Amount Reporting]),
    SUM(s.[Gross Margin Amount]*s.[FX Rate To Reporting]),COUNT(DISTINCT s.[Stock Item Key]),
    @BatchId,SYSUTCDATETIME()
FROM Fact.[Sale] s
LEFT JOIN Dimension.[Customer] c ON c.[Customer Key]=s.[Customer Key]
CROSS APPLY (VALUES (DATEFROMPARTS(YEAR(s.[Invoice Date Key]),MONTH(s.[Invoice Date Key]),1))) d(Bucket)
WHERE s.[Invoice Date Key]>=@Start AND s.[Invoice Date Key]<@End
  AND ISNULL(s.[Correction Type Code],N'ORIG')<>N'REV'
GROUP BY s.[Customer Key],d.Bucket;
SET @RowsInserted=@@ROWCOUNT;
SET @RowsRead=@RowsInserted;
UPDATE r SET [Rolling 12 Month Revenue]=a.Revenue12,[Rolling 12 Month Margin]=a.Margin12,
    [Rolling 3 Month Revenue]=b.Revenue3,[Revenue Trend Percent]=100.0*(b.Revenue3*4-a.Revenue12)/NULLIF(a.Revenue12,0),
    [Inactive Month Flag]=CASE WHEN r.[Order Count]=0 THEN 1 ELSE 0 END
FROM Aggregate.[Customer Rolling 12 Month] r
CROSS APPLY (
    SELECT SUM(x.[Net Revenue Reporting]) Revenue12,SUM(x.[Gross Margin Reporting]) Margin12
    FROM Aggregate.[Customer Rolling 12 Month] x
    WHERE x.[Customer Key]=r.[Customer Key]
      AND x.[Calendar Month]<=r.[Calendar Month] AND x.[Calendar Month]>DATEADD(month,-12,r.[Calendar Month])
) a
CROSS APPLY (
    SELECT SUM(x.[Net Revenue Reporting]) Revenue3
    FROM Aggregate.[Customer Rolling 12 Month] x
    WHERE x.[Customer Key]=r.[Customer Key]
      AND x.[Calendar Month]<=r.[Calendar Month] AND x.[Calendar Month]>DATEADD(month,-3,r.[Calendar Month])
) b
WHERE r.[Calendar Month]>=@Start AND r.[Calendar Month]<@End;
SET @RowsUpdated=@@ROWCOUNT;
""", (PERIOD, ("RollingMonths", 12, "int")))


def publish():
    return package("Publish_ReportingLayer", "Report.*", f"""
IF @MaxStalenessHours<0 THROW 51000,N'MaxStalenessHours must be nonnegative.',1;
IF @FailOnStaleSource<>0 AND EXISTS (
    SELECT 1
    FROM (VALUES (N'Aggregate.Daily Sales Summary'),(N'Aggregate.Daily Inventory Health')) a(ObjectName)
    LEFT JOIN {STAGING}.etl.Watermark w ON w.SourceSystemCode=N'WWIDW'
      AND w.ObjectName=a.ObjectName COLLATE DATABASE_DEFAULT
    WHERE TRY_CONVERT(datetime2(3),w.LastValue,126) IS NULL
       OR DATEDIFF_BIG(minute,TRY_CONVERT(datetime2(3),w.LastValue,126),SYSUTCDATETIME())
          > CONVERT(bigint,@MaxStalenessHours)*60
)
    THROW 51000,N'A daily aggregate has a missing or stale refresh watermark.',1;
DECLARE @HasSales int=0,@HasInventory int=0;
SELECT TOP (1) @HasSales=1 FROM Report.vw_DailySalesTrend;
SELECT TOP (1) @HasInventory=1 FROM Report.vw_InventoryHealthCurrent;
SET @RowsRead=@HasSales+@HasInventory;
SET @RowsLanded=0;
""", (("MaxStalenessHours", 26, "int"), ("FailOnStaleSource", 1, "int")))


def packages():
    yield daily_sales()
    yield daily_inventory()
    yield publish()
    yield monthly("MonthlySalesSummary", "Monthly Sales Summary", "usp_RefreshAggregateMonthlySales", current_month=True)
    yield regional_sales()
    yield monthly("MonthlyMarginAnalysis", "Monthly Margin Analysis", "usp_RefreshAggregateMarginAnalysis")
    yield procedure("PromotionEffectiveness", "Promotion Effectiveness", """
EXEC Integration.usp_RefreshAggregatePromotionEffectiveness @BatchId=@BatchId,
     @PackageExecutionId=@WarehouseExecutionId;
""")
    yield monthly("ProductPerformance", "Product Performance", "usp_RefreshAggregateProductPerformance")
    yield monthly("SupplierPerformance", "Supplier Performance", "usp_RefreshAggregateSupplierPerformance")
    yield procedure("DeliveryPerformanceSummary", "Delivery Performance Summary", """
IF @WeeksToRefresh<0 THROW 51000,N'WeeksToRefresh must be nonnegative.',1;
EXEC Integration.usp_RefreshAggregateDeliveryPerformance @BatchId=@BatchId,
     @PackageExecutionId=@WarehouseExecutionId,@WeeksToRefresh=@WeeksToRefresh;
""", (("WeeksToRefresh", 6, "int"),))
    yield finance_close()
    yield rolling()
    yield procedure("Customer360", "Customer 360", """
EXEC Integration.usp_RefreshAggregateCustomer360 @BatchId=@BatchId,
     @PackageExecutionId=@WarehouseExecutionId,@RebuildRolling=0;
""")


def main():
    names = []
    for pkg in packages():
        names.append(pkg.name)
        print(Path(pkg.write(str(OUT / (pkg.name + ".dtsx")))).relative_to(ROOT))
    for path in project.write_project(str(OUT), PROJECT, sorted(names), CONNECTIONS):
        print(Path(path).relative_to(ROOT))


if __name__ == "__main__":
    main()
