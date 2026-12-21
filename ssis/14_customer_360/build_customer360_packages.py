"""Emit the WWI_Customer360 packages (ssis/14_customer_360).

The build packages use conformed DW dimensions and facts. Segment publication
runs after the build and publishes assignments back into the customer mart.

Run:  python3 ssis/14_customer_360/build_customer360_packages.py
"""

from __future__ import annotations

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(REPO_ROOT, "tools", "ssisgen"))

import project  # noqa: E402
from patterns import (CONN_DW, log_package_start, log_package_success,  # noqa: E402
                      log_row_count, new_package)
from ssisgen import ExecuteSql  # noqa: E402

PROJECT_NAME = "WWI_Customer360"
CONNECTIONS = ["WWI_Staging_DB", "WWI_DW_Destination_DB", "WWI_Quarantine_Files"]


# ---------------------------------------------------------------------------
# C360_Build_CustomerProfile
# ---------------------------------------------------------------------------

PROFILE_SQL = """
SET NOCOUNT ON;
SET XACT_ABORT ON;

DECLARE @BatchId bigint = ?;
DECLARE @AsOf date = (SELECT BusinessDate
                      FROM WideWorldImporters_Staging.etl.Batch
                      WHERE BatchId = @BatchId);
DECLARE @RowsInserted int;

BEGIN TRANSACTION;
DELETE FROM Aggregate.[Customer 360];

WITH sales AS (
    SELECT [Customer Key], MIN([Invoice Date Key]) AS FirstOrderDate,
           MAX([Invoice Date Key]) AS LastOrderDate,
           COUNT(DISTINCT COALESCE(N'O' + [Order Number],
                                  N'I' + CONVERT(nvarchar(20), [WWI Invoice ID]))) AS OrderCount,
           SUM(COALESCE([Net Amount Reporting], [Total Excluding Tax Reporting],
                        CASE WHEN [Transaction Currency Code] IS NULL
                             THEN [Total Excluding Tax] END)) AS NetRevenue,
           SUM(COALESCE([Gross Margin Amount] * [FX Rate To Reporting],
                        CASE WHEN [Transaction Currency Code] IS NULL THEN [Profit] END)) AS GrossMargin
    FROM Fact.Sale
    WHERE [Invoice Date Key] <= @AsOf
      AND ISNULL([Correction Type Code], N'ORIG') <> N'REV'
    GROUP BY [Customer Key]
), payments AS (
    SELECT [Customer Key], MAX([Payment Date Key]) AS LastPaymentDate,
           AVG(CONVERT(decimal(18, 2), [Days To Pay])) AS AverageDaysToPay
    FROM Fact.Payment
    WHERE [Payment Date Key] <= @AsOf
    GROUP BY [Customer Key]
), customers AS (
    SELECT c.*,
           CASE WHEN c.[Erasure Requested On] IS NOT NULL
                  OR c.[Is Pseudonymized] = 1
                  OR c.[Retention Expiry Date] < @AsOf THEN 1 ELSE 0 END AS Anonymise,
           CASE WHEN c.[Region Code] = N'NA' THEN ISNULL(c.[Marketing Consent Flag], 1)
                WHEN c.[Region Code] = N'EU' THEN ISNULL(c.[Marketing Consent Flag], 0)
                WHEN c.[Region Code] = N'APAC' AND c.[Marketing Consent Flag] = 1
                     AND CONVERT(date, c.[Consent Captured On])
                         BETWEEN DATEADD(day, -730, @AsOf) AND @AsOf THEN 1
                ELSE 0 END AS Contactable
    FROM Dimension.Customer AS c
    WHERE c.[Valid To] > SYSDATETIME()
      AND ISNULL(c.[Is Current Row], 1) = 1
      AND c.[WWI Customer ID] > 0
)
INSERT INTO Aggregate.[Customer 360]
    ([Customer Key], [Customer Segment Key], [Region Code], [Customer Name],
     [Primary Contact Email], [Account Manager Employee Key], [First Order Date],
     [Last Order Date], [Last Payment Date], [Tenure Months], [Lifetime Order Count],
     [Lifetime Net Revenue], [Lifetime Gross Margin], [Average Order Value],
     [Average Days To Pay], [Days Since Last Order], [Marketing Consent Flag],
     [Retention Expiry Date], [Anonymised Flag], [Refresh Batch Id], [Refreshed Datetime])
SELECT c.[Customer Key], c.[Customer Segment Key],
       CASE WHEN c.[Region Code] IN (N'NA', N'EU', N'APAC') THEN c.[Region Code] ELSE N'UNKN' END,
       CASE WHEN c.Anonymise = 1 THEN N'REDACTED' ELSE c.Customer END,
       CASE WHEN c.Anonymise = 0 AND c.Contactable = 1 THEN c.[Primary Contact Email] END,
       c.[Account Manager Employee Key], s.FirstOrderDate, s.LastOrderDate, p.LastPaymentDate,
       DATEDIFF(month, s.FirstOrderDate, @AsOf), ISNULL(s.OrderCount, 0),
       s.NetRevenue, s.GrossMargin, s.NetRevenue / NULLIF(s.OrderCount, 0),
       p.AverageDaysToPay, DATEDIFF(day, s.LastOrderDate, @AsOf),
       CASE WHEN c.Anonymise = 1 THEN 0 ELSE c.Contactable END,
       c.[Retention Expiry Date], c.Anonymise, @BatchId, SYSUTCDATETIME()
FROM customers AS c
LEFT JOIN sales AS s ON s.[Customer Key] = c.[Customer Key]
LEFT JOIN payments AS p ON p.[Customer Key] = c.[Customer Key];

SET @RowsInserted = @@ROWCOUNT;
COMMIT TRANSACTION;
SELECT @RowsInserted AS RowsInserted;
""".strip()


def build_c360_build_customerprofile():
    pkg = new_package(
        "C360_Build_CustomerProfile",
        "Builds the current customer profile from the conformed customer dimension, "
        "sales and payment facts. Masks contact information according to consent and retention.",
        source_system="WWIOLTP",
        connections=(CONN_DW,),
    )
    start = pkg.add(log_package_start(pkg))
    build = pkg.add(ExecuteSql(
        "Build Customer Profile",
        CONN_DW,
        PROFILE_SQL,
        result_type="ResultSetType_SingleRow",
        parameter_bindings=[("$Package::BatchId", 0, "LONG")],
        result_bindings=[("0", "User::RowsInserted")],
    ))
    counts = pkg.add(log_row_count("Aggregate.Customer 360"))
    done = pkg.add(log_package_success())

    pkg.link(start, build)
    pkg.link(build, counts)
    pkg.link(counts, done)
    return pkg


# ---------------------------------------------------------------------------
# C360_Build_RollingMetrics
# ---------------------------------------------------------------------------


ROLLING_SQL = """
SET NOCOUNT ON;
SET XACT_ABORT ON;
DECLARE @WindowMonths int = ?, @BatchId bigint = ?;
DECLARE @AsOf date = (SELECT BusinessDate
                      FROM WideWorldImporters_Staging.etl.Batch
                      WHERE BatchId = @BatchId);
DECLARE @RowsInserted int;
IF @WindowMonths NOT BETWEEN 1 AND 13
    THROW 50000, 'WindowMonths must be between 1 and 13.', 1;

DECLARE @CurrentMonth date = DATEFROMPARTS(YEAR(@AsOf), MONTH(@AsOf), 1);
DECLARE @FirstMonth date = DATEADD(month, 1 - @WindowMonths, @CurrentMonth);
DECLARE @HistoryStart date = DATEADD(month, -11, @FirstMonth);

BEGIN TRANSACTION;
DELETE FROM Aggregate.[Customer Rolling 12 Month];

WITH monthly AS (
    SELECT s.[Customer Key], DATEFROMPARTS(YEAR(s.[Invoice Date Key]),
                                          MONTH(s.[Invoice Date Key]), 1) AS CalendarMonth,
           COUNT(DISTINCT COALESCE(N'O' + s.[Order Number],
                                  N'I' + CONVERT(nvarchar(20), s.[WWI Invoice ID]))) AS OrderCount,
           SUM(COALESCE(s.[Net Amount Reporting], s.[Total Excluding Tax Reporting],
                        CASE WHEN s.[Transaction Currency Code] IS NULL
                             THEN s.[Total Excluding Tax] END)) AS NetRevenue,
           SUM(COALESCE(s.[Gross Margin Amount] * s.[FX Rate To Reporting],
                        CASE WHEN s.[Transaction Currency Code] IS NULL
                             THEN s.[Profit] END)) AS GrossMargin,
           COUNT(DISTINCT s.[Stock Item Key]) AS ProductCount
    FROM Fact.Sale AS s
    INNER JOIN Aggregate.[Customer 360] AS p ON p.[Customer Key] = s.[Customer Key]
    WHERE s.[Invoice Date Key] BETWEEN @HistoryStart AND @AsOf
      AND ISNULL(s.[Correction Type Code], N'ORIG') <> N'REV'
    GROUP BY s.[Customer Key], DATEFROMPARTS(YEAR(s.[Invoice Date Key]),
                                            MONTH(s.[Invoice Date Key]), 1)
), months AS (
    SELECT @HistoryStart AS CalendarMonth
    UNION ALL
    SELECT DATEADD(month, 1, CalendarMonth) FROM months WHERE CalendarMonth < @CurrentMonth
), grid AS (
    SELECT p.[Customer Key], p.[Region Code], m.CalendarMonth,
           ISNULL(s.OrderCount, 0) AS OrderCount,
           s.NetRevenue, s.GrossMargin, ISNULL(s.ProductCount, 0) AS ProductCount
    FROM Aggregate.[Customer 360] AS p
    CROSS JOIN months AS m
    LEFT JOIN monthly AS s ON s.[Customer Key] = p.[Customer Key] AND s.CalendarMonth = m.CalendarMonth
), rolling AS (
    SELECT *,
           SUM(NetRevenue) OVER (PARTITION BY [Customer Key] ORDER BY CalendarMonth
                                 ROWS BETWEEN 11 PRECEDING AND CURRENT ROW) AS Revenue12,
           SUM(GrossMargin) OVER (PARTITION BY [Customer Key] ORDER BY CalendarMonth
                                  ROWS BETWEEN 11 PRECEDING AND CURRENT ROW) AS Margin12,
           SUM(NetRevenue) OVER (PARTITION BY [Customer Key] ORDER BY CalendarMonth
                                 ROWS BETWEEN 2 PRECEDING AND CURRENT ROW) AS Revenue3,
           MAX(CASE WHEN OrderCount > 0 THEN CalendarMonth END)
               OVER (PARTITION BY [Customer Key] ORDER BY CalendarMonth
                     ROWS UNBOUNDED PRECEDING) AS LastActiveMonth
    FROM grid
)
INSERT INTO Aggregate.[Customer Rolling 12 Month]
    ([Customer Key], [Month Offset], [Calendar Month], [Region Code], [Order Count],
     [Net Revenue Reporting], [Gross Margin Reporting], [Distinct Product Count],
     [Rolling 12 Month Revenue], [Rolling 12 Month Margin], [Rolling 3 Month Revenue],
     [Revenue Trend Percent], [Inactive Month Flag], [Consecutive Inactive Months],
     [Refresh Batch Id], [Refreshed Datetime])
SELECT [Customer Key], DATEDIFF(month, CalendarMonth, @CurrentMonth), CalendarMonth, [Region Code],
       OrderCount, NetRevenue, GrossMargin, ProductCount, Revenue12, Margin12, Revenue3,
       TRY_CONVERT(decimal(9, 4), 100.0 * (ISNULL(Revenue3, 0) * 4.0 - Revenue12)
                                  / NULLIF(Revenue12, 0)),
       CASE WHEN OrderCount = 0 THEN 1 ELSE 0 END,
       DATEDIFF(month, LastActiveMonth, CalendarMonth), @BatchId, SYSUTCDATETIME()
FROM rolling
WHERE CalendarMonth >= @FirstMonth;

SET @RowsInserted = @@ROWCOUNT;
COMMIT TRANSACTION;
SELECT @RowsInserted AS RowsInserted;
""".strip()


def build_c360_build_rollingmetrics():
    pkg = new_package(
        "C360_Build_RollingMetrics",
        "Rebuilds customer calendar-month sales history and trailing 12- and 3-month totals.",
        source_system="WWIOLTP",
        connections=(CONN_DW,),
    )
    pkg.add_parameter("WindowMonths", 13, dtype="int",
                      description="Number of monthly rows, including the current month and month zero through twelve by default.")
    start = pkg.add(log_package_start(pkg))
    build = pkg.add(ExecuteSql(
        "Build Rolling Customer Metrics",
        CONN_DW,
        ROLLING_SQL,
        result_type="ResultSetType_SingleRow",
        parameter_bindings=[("$Package::WindowMonths", 0, "LONG"), ("$Package::BatchId", 1, "LONG")],
        result_bindings=[("0", "User::RowsInserted")],
    ))
    counts = pkg.add(log_row_count("Aggregate.Customer Rolling 12 Month"))
    done = pkg.add(log_package_success())

    pkg.link(start, build)
    pkg.link(build, counts)
    pkg.link(counts, done)
    return pkg


# ---------------------------------------------------------------------------
# C360_Build_LoyaltyOverlay
# ---------------------------------------------------------------------------


def build_c360_build_loyaltyoverlay():
    pkg = new_package(
        "C360_Build_LoyaltyOverlay",
        "Publishes the latest posted loyalty balance and tier as of the batch date.",
        source_system="WWIOLTP",
        connections=(CONN_DW,),
    )
    start = pkg.add(log_package_start(pkg))
    overlay = pkg.add(ExecuteSql(
        "Apply Posted Loyalty Balances",
        CONN_DW,
        """
SET NOCOUNT ON;
DECLARE @BatchId bigint = ?;
DECLARE @AsOf date = (SELECT BusinessDate FROM WideWorldImporters_Staging.etl.Batch
                      WHERE BatchId = @BatchId);
UPDATE p
SET [Loyalty Point Balance] = l.[Points Balance After],
    [Loyalty Tier Key] = l.[Loyalty Tier Key]
FROM Aggregate.[Customer 360] AS p
CROSS APPLY (
    SELECT TOP (1) [Points Balance After], [Loyalty Tier Key]
    FROM Fact.[Loyalty Points] AS f
    WHERE f.[Customer Key] = p.[Customer Key] AND f.[Movement Date Key] <= @AsOf
    ORDER BY f.[Movement Date Key] DESC, f.[Loyalty Points Key] DESC
) AS l;
SELECT @@ROWCOUNT AS RowsUpdated;
""".strip(),
        result_type="ResultSetType_SingleRow",
        parameter_bindings=[("$Package::BatchId", 0, "LONG")],
        result_bindings=[("0", "User::RowsUpdated")],
    ))
    done = pkg.add(log_package_success())
    pkg.link(start, overlay)
    pkg.link(overlay, done)
    return pkg


# ---------------------------------------------------------------------------
# C360_Build_ChurnFlags
# ---------------------------------------------------------------------------


def build_c360_build_churnflags():
    pkg = new_package(
        "C360_Build_ChurnFlags",
        "Scores churn from recorded order cadence, recent sales and customer credit hold.",
        source_system="WWIOLTP",
        connections=(CONN_DW,),
    )
    pkg.add_parameter("HighRiskScoreThreshold", 60, dtype="int",
                      description="Total rule score at or above which a customer is high risk.")
    pkg.add_parameter("OrderGapMultiplier", 2, dtype="int",
                      description="Multiple of the customer's own average order gap that signals risk.")
    start = pkg.add(log_package_start(pkg))
    score = pkg.add(ExecuteSql(
        "Score Churn Risk",
        CONN_DW,
        """
SET NOCOUNT ON;
DECLARE @Threshold int = ?, @GapMultiplier int = ?;
WITH scores AS (
    SELECT p.[Customer Key],
           CASE WHEN p.[Lifetime Order Count] > 1
                 AND p.[Days Since Last Order] * 1.0 * (p.[Lifetime Order Count] - 1)
                     > @GapMultiplier * DATEDIFF(day, p.[First Order Date], p.[Last Order Date])
                THEN 30 ELSE 0 END
           + CASE WHEN m.[Order Count] > 0 AND p.[Average Order Value] > 0
                    AND m.[Net Revenue Reporting] < .7 * p.[Average Order Value] * m.[Order Count]
                  THEN 20 ELSE 0 END
           + CASE WHEN c.[Is On Credit Hold] = 1 THEN 25 ELSE 0 END AS ChurnScore
    FROM Aggregate.[Customer 360] AS p
    INNER JOIN Dimension.Customer AS c ON c.[Customer Key] = p.[Customer Key]
    LEFT JOIN Aggregate.[Customer Rolling 12 Month] AS m
      ON m.[Customer Key] = p.[Customer Key] AND m.[Month Offset] = 0
)
UPDATE p
SET [Churn Risk Score] = s.ChurnScore,
    [Churn Risk Band] = CASE WHEN s.ChurnScore >= @Threshold THEN N'HIGH'
                             WHEN s.ChurnScore >= 30 THEN N'MEDIUM' ELSE N'LOW' END
FROM Aggregate.[Customer 360] AS p
INNER JOIN scores AS s ON s.[Customer Key] = p.[Customer Key];
SELECT @@ROWCOUNT AS RowsUpdated;
""".strip(),
        result_type="ResultSetType_SingleRow",
        parameter_bindings=[("$Package::HighRiskScoreThreshold", 0, "LONG"),
                            ("$Package::OrderGapMultiplier", 1, "LONG")],
        result_bindings=[("0", "User::RowsUpdated")],
    ))
    done = pkg.add(log_package_success())
    pkg.link(start, score)
    pkg.link(score, done)
    return pkg


# ---------------------------------------------------------------------------
# C360_Publish_Segments
# ---------------------------------------------------------------------------


SEGMENT_SQL = """
SET NOCOUNT ON;
SET XACT_ABORT ON;
DECLARE @ModelVersion nvarchar(10) = ?, @PublishSuppressed bit = ?, @BatchId bigint = ?;
DECLARE @Now datetime2 = SYSUTCDATETIME();
DECLARE @RowsUpdated int;

BEGIN TRANSACTION;

WITH ranked AS (
    SELECT p.[Customer Key], p.[Region Code], p.[Churn Risk Band],
           p.[Anonymised Flag],
           CASE WHEN p.[Region Code] = N'EU'
                     AND (ISNULL(p.[Marketing Consent Flag], 0) = 0
                          OR ISNULL(c.[Profiling Consent Flag], 0) = 0) THEN 1 ELSE 0 END AS Suppressed,
           NTILE(10) OVER (PARTITION BY p.[Region Code]
                          ORDER BY p.[Lifetime Net Revenue], p.[Customer Key]) AS MonetaryDecile,
           NTILE(10) OVER (PARTITION BY p.[Region Code]
                          ORDER BY p.[Lifetime Order Count], p.[Customer Key]) AS FrequencyDecile
    FROM Aggregate.[Customer 360] AS p
    INNER JOIN Dimension.Customer AS c ON c.[Customer Key] = p.[Customer Key]
    WHERE p.[Region Code] IN (N'NA', N'EU', N'APAC')
)
SELECT [Customer Key], [Region Code],
       CASE WHEN [Anonymised Flag] = 1 OR (Suppressed = 1 AND @PublishSuppressed = 0) THEN NULL
            WHEN Suppressed = 1 THEN N'SUPPRESSED'
            WHEN [Churn Risk Band] = N'HIGH' AND MonetaryDecile >= 8 THEN N'AT_RISK_VALUE'
            WHEN [Churn Risk Band] = N'HIGH' THEN N'AT_RISK'
            WHEN MonetaryDecile >= 9 AND FrequencyDecile >= 8 THEN N'CHAMPION'
            ELSE N'CORE' END AS SegmentCode
INTO #Assignments
FROM ranked;

INSERT INTO Dimension.[Customer Segment]
    ([Segment Code], [Customer Segment], [Segment Family Code], [Region Code],
     [Scoring Model Code], [Scoring Model Version], [Excluded From Modelling],
     [Effective From], [Effective To], [Is Current Row], [Valid From], [Valid To],
     [Lineage Key], [Last Load Batch Id])
SELECT a.SegmentCode, a.SegmentCode, N'VALUE', a.[Region Code],
       N'C360', @ModelVersion, CASE WHEN a.SegmentCode = N'SUPPRESSED' THEN 1 ELSE 0 END,
       @Now, CONVERT(datetime2, '9999-12-31'), 1, @Now, CONVERT(datetime2, '9999-12-31'),
       0, @BatchId
FROM (SELECT DISTINCT SegmentCode, [Region Code] FROM #Assignments WHERE SegmentCode IS NOT NULL) AS a
WHERE NOT EXISTS (
    SELECT 1 FROM Dimension.[Customer Segment] AS d WITH (UPDLOCK, HOLDLOCK)
    WHERE d.[Segment Code] = a.SegmentCode AND d.[Region Code] = a.[Region Code]
      AND d.[Scoring Model Code] = N'C360' AND d.[Scoring Model Version] = @ModelVersion
      AND d.[Is Current Row] = 1
);

UPDATE p SET [Customer Segment Key] = segment.[Customer Segment Key]
FROM Aggregate.[Customer 360] AS p
INNER JOIN #Assignments AS a ON a.[Customer Key] = p.[Customer Key]
OUTER APPLY (
    SELECT TOP (1) d.[Customer Segment Key] FROM Dimension.[Customer Segment] AS d
    WHERE d.[Segment Code] = a.SegmentCode AND d.[Region Code] = a.[Region Code]
      AND d.[Scoring Model Code] = N'C360' AND d.[Scoring Model Version] = @ModelVersion
      AND d.[Is Current Row] = 1
    ORDER BY d.[Customer Segment Key] DESC
) AS segment
WHERE ISNULL(p.[Customer Segment Key], -1) <> ISNULL(segment.[Customer Segment Key], -1);

SET @RowsUpdated = @@ROWCOUNT;
COMMIT TRANSACTION;
SELECT @RowsUpdated AS RowsUpdated;
""".strip()


def build_c360_publish_segments():
    pkg = new_package(
        "C360_Publish_Segments",
        "Publishes current segment assignments from the customer mart, excluding unknown regions "
        "and respecting marketing and profiling consent.",
        source_system="WWIOLTP",
        connections=(CONN_DW,),
    )
    pkg.add_parameter("SegmentModelVersion", "SEG-2021A", dtype="string",
                      description="Segment scoring model version.")
    pkg.add_parameter("PublishSuppressedRows", "True", dtype="bool",
                      description="Publish a suppressed segment instead of clearing the assignment.")
    start = pkg.add(log_package_start(pkg))
    publish = pkg.add(ExecuteSql(
        "Publish Segments",
        CONN_DW,
        SEGMENT_SQL,
        result_type="ResultSetType_SingleRow",
        parameter_bindings=[("$Package::SegmentModelVersion", 0, "NVARCHAR"),
                            ("$Package::PublishSuppressedRows", 1, "BYTE"),
                            ("$Package::BatchId", 2, "LONG")],
        result_bindings=[("0", "User::RowsUpdated")],
    ))
    done = pkg.add(log_package_success())
    pkg.link(start, publish)
    pkg.link(publish, done)
    return pkg


BUILDERS = [
    build_c360_build_customerprofile,
    build_c360_build_rollingmetrics,
    build_c360_build_loyaltyoverlay,
    build_c360_build_churnflags,
    build_c360_publish_segments,
]


def main():
    written = []
    names = []
    for builder in BUILDERS:
        pkg = builder()
        written.append(pkg.write(os.path.join(HERE, pkg.name + ".dtsx")))
        names.append(pkg.name)
    written.extend(project.write_project(HERE, PROJECT_NAME, names, CONNECTIONS))
    for path in written:
        print(os.path.relpath(path, REPO_ROOT))


if __name__ == "__main__":
    main()
