"""Emit the WWI_Sales domain packages (ssis/11_sales).

The sales mart retains regional rules for quota attainment and promotion
attribution.

Run:  python3 ssis/11_sales/build_sales_packages.py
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

PROJECT_NAME = "WWI_Sales"
CONNECTIONS = ["WWI_Staging_DB", "WWI_DW_Destination_DB", "WWI_Archive_Files", "WWI_Quarantine_Files"]


# ---------------------------------------------------------------------------
# SLS_Load_QuotaAttainment
# ---------------------------------------------------------------------------


QUOTA_SQL = """
SET NOCOUNT ON;
SET XACT_ABORT ON;
DECLARE @BatchId bigint = ?, @Period nvarchar(20) = NULLIF(?, N'1900-01'), @Partial bit = ?;
DECLARE @AsOf date = (
    SELECT BusinessDate FROM WideWorldImporters_Staging.etl.Batch WHERE BatchId = @BatchId
);
DECLARE @Written int;

SELECT q.SalesQuotaID, q.SalespersonPersonID, q.SalesTerritoryID, q.FiscalCalendarCode,
       t.RegionCode, q.PeriodEndDate, d.[Date] AS DateKey, rep.[Salesperson Key], ter.[Sales Territory Key],
       CASE t.RegionCode WHEN N'NA' THEN d.[NA Fiscal Year] WHEN N'EU' THEN d.[EU Fiscal Year]
            WHEN N'APAC' THEN d.[APAC AU Fiscal Year] END AS FiscalYear,
       CASE t.RegionCode WHEN N'NA' THEN d.[NA Fiscal Period] WHEN N'EU' THEN d.[EU Fiscal Period]
            WHEN N'APAC' THEN d.[APAC AU Fiscal Period] END AS FiscalPeriod,
       CASE WHEN q.QuotaCurrencyCode = N'USD' THEN 1 ELSE fx.ConversionRate END AS FxRate,
       q.QuotaAmount * (DATEDIFF(day, q.PeriodStartDate, cutoff.EndDate) + 1.0)
                     / (DATEDIFF(day, q.PeriodStartDate, q.PeriodEndDate) + 1) AS EffectiveQuota,
       CASE t.RegionCode WHEN N'NA' THEN COALESCE(b.GrossInvoiced, 0)
            WHEN N'EU' THEN COALESCE(b.NetInvoiced, 0) - COALESCE(c.Credits, 0)
            WHEN N'APAC' THEN COALESCE(o.OrderIntake, 0) END AS Booked
INTO #Quota
FROM WideWorldImporters.Sales.SalesQuotas AS q
JOIN WideWorldImporters.Sales.SalesTerritories AS t ON t.SalesTerritoryID = q.SalesTerritoryID
CROSS APPLY (VALUES (CASE WHEN q.PeriodEndDate > @AsOf THEN @AsOf ELSE q.PeriodEndDate END)) AS cutoff(EndDate)
LEFT JOIN Dimension.Date AS d ON d.[Date] = q.PeriodEndDate
OUTER APPLY (
    SELECT TOP (1) s.[Salesperson Key] FROM Dimension.Salesperson AS s
    WHERE s.[WWI Employee ID] = q.SalespersonPersonID
      AND cutoff.EndDate >= s.[Valid From] AND cutoff.EndDate < s.[Valid To]
    ORDER BY s.[Valid From] DESC, s.[Salesperson Key] DESC
) AS rep
OUTER APPLY (
    SELECT TOP (1) s.[Sales Territory Key] FROM Dimension.[Sales Territory] AS s
    WHERE s.[WWI Sales Territory ID] = q.SalesTerritoryID
      AND cutoff.EndDate >= s.[Valid From] AND cutoff.EndDate < s.[Valid To]
    ORDER BY s.[Valid From] DESC, s.[Sales Territory Key] DESC
) AS ter
OUTER APPLY (
    SELECT TOP (1) f.ConversionRate FROM WideWorldImporters_Staging.stg.FxRate AS f
    WHERE f.FromCurrencyCode = q.QuotaCurrencyCode COLLATE DATABASE_DEFAULT AND f.ToCurrencyCode = N'USD'
      AND f.RateTypeCode = N'SPOT' AND f.RateDate = cutoff.EndDate
    ORDER BY f.IsTreasuryOverride DESC, f.BatchId DESC, f.StagingFxRateId DESC
) AS fx
OUTER APPLY (
    SELECT SUM(i.InvoiceTotalExTax + i.InvoiceTaxAmount) AS GrossInvoiced,
           SUM(i.InvoiceTotalExTax) AS NetInvoiced
    FROM WideWorldImporters.Sales.Invoices AS i
    WHERE i.SalespersonPersonID = q.SalespersonPersonID AND i.SalesTerritoryID = q.SalesTerritoryID
      AND i.InvoiceDate BETWEEN q.PeriodStartDate AND cutoff.EndDate
      AND COALESCE(i.CurrencyCode, N'USD') = q.QuotaCurrencyCode AND i.IsCreditNote = 0
) AS b
OUTER APPLY (
    SELECT SUM(cn.NetAmount) AS Credits FROM WideWorldImporters.Returns.CreditNotes AS cn
    JOIN WideWorldImporters.Sales.Invoices AS i ON i.InvoiceID = cn.OriginalInvoiceID
    WHERE i.SalespersonPersonID = q.SalespersonPersonID AND i.SalesTerritoryID = q.SalesTerritoryID
      AND cn.IssuedDate BETWEEN q.PeriodStartDate AND cutoff.EndDate
      AND cn.CurrencyCode = q.QuotaCurrencyCode AND cn.CreditNoteStatus <> N'CANCELLED'
) AS c
OUTER APPLY (
    SELECT SUM(o.OrderValueExTax) AS OrderIntake FROM WideWorldImporters.Sales.Orders AS o
    WHERE o.SalespersonPersonID = q.SalespersonPersonID AND o.SalesTerritoryID = q.SalesTerritoryID
      AND o.OrderDate BETWEEN q.PeriodStartDate AND cutoff.EndDate
      AND COALESCE(o.CurrencyCode, N'USD') = q.QuotaCurrencyCode AND o.OrderStatusCode <> N'CANCELLED'
) AS o
WHERE t.RegionCode IN (N'NA', N'EU', N'APAC') AND q.PeriodStartDate <= @AsOf
  AND (@Partial = 1 OR q.PeriodEndDate <= @AsOf)
  AND ((@Period IS NULL AND q.PeriodEndDate >= DATEFROMPARTS(YEAR(@AsOf), MONTH(@AsOf), 1))
       OR q.FiscalPeriodLabel = @Period);

INSERT INTO WideWorldImporters_Staging.etl.RejectedRecord
    (BatchId, ObjectName, BusinessKey, RejectReasonCode, RejectReason, RejectStage)
SELECT @BatchId, N'Sales.SalesQuotas', CONVERT(nvarchar(20), SalesQuotaID), N'QUOTA_LOOKUP',
       N'Quota has no salesperson, calendar period, or positive reporting FX rate.', N'Fact'
FROM #Quota WHERE [Salesperson Key] IS NULL OR FiscalYear IS NULL OR FiscalPeriod IS NULL OR COALESCE(FxRate, 0) <= 0;
DECLARE @Rejected int = @@ROWCOUNT;

SELECT DateKey, [Salesperson Key], FiscalYear, FiscalPeriod,
       CASE WHEN COUNT(*) = 1 THEN MAX([Sales Territory Key]) END AS TerritoryKey,
       MAX(RegionCode) AS RegionCode, MAX(FiscalCalendarCode) AS CalendarCode,
       SUM(EffectiveQuota * FxRate) AS QuotaReporting,
       SUM(Booked * FxRate) * 100.0 / NULLIF(SUM(EffectiveQuota * FxRate), 0) AS Attainment
INTO #Attainment
FROM #Quota
WHERE [Salesperson Key] IS NOT NULL AND FiscalYear IS NOT NULL AND FiscalPeriod IS NOT NULL AND FxRate > 0
GROUP BY DateKey, [Salesperson Key], FiscalYear, FiscalPeriod
HAVING COUNT(DISTINCT RegionCode) = 1 AND COUNT(DISTINCT FiscalCalendarCode) = 1;

BEGIN TRANSACTION;

UPDATE target
SET [Quota Reporting] = q.QuotaReporting, [Quota Attainment Percent] = q.Attainment
FROM Fact.[Monthly Salesperson Performance] AS target
JOIN #Attainment AS q ON q.DateKey = target.[Period End Date Key] AND q.[Salesperson Key] = target.[Salesperson Key]
  AND q.FiscalYear = target.[Fiscal Year] AND q.FiscalPeriod = target.[Fiscal Period]
WHERE target.[Period Closed Flag] = 0;
DECLARE @Updated int = @@ROWCOUNT;

INSERT INTO Fact.[Monthly Salesperson Performance]
    ([Period End Date Key], [Salesperson Key], [Sales Territory Key], [Region Code], [Fiscal Year], [Fiscal Period],
     [Fiscal Calendar Code], [Quota Reporting], [Quota Attainment Percent], [Lineage Key], [Batch Id], [Load Datetime])
SELECT q.DateKey, q.[Salesperson Key], q.TerritoryKey, q.RegionCode, q.FiscalYear, q.FiscalPeriod,
       q.CalendarCode, q.QuotaReporting, q.Attainment, 0, @BatchId, SYSUTCDATETIME()
FROM #Attainment AS q
WHERE NOT EXISTS (
    SELECT 1 FROM Fact.[Monthly Salesperson Performance] AS f WITH (UPDLOCK, HOLDLOCK)
    WHERE f.[Period End Date Key] = q.DateKey AND f.[Salesperson Key] = q.[Salesperson Key]
      AND f.[Fiscal Year] = q.FiscalYear AND f.[Fiscal Period] = q.FiscalPeriod
);
SET @Written = @@ROWCOUNT;
COMMIT TRANSACTION;

SELECT @Written, (SELECT COUNT(*) FROM #Quota), @Rejected, @Updated;
""".strip()


def build_sls_load_quotaattainment():
    pkg = new_package(
        "SLS_Load_QuotaAttainment",
        "Measures salesperson attainment at the quota's source fiscal calendar. "
        "NA measures invoiced revenue, EU measures net revenue after credit notes, "
        "and APAC measures order intake.",
        source_system="WWIOLTP",
        connections=(CONN_DW,),
    )
    pkg.add_parameter("AttainmentPeriod", "1900-01", dtype="string",
                      description="Source fiscal period label; defaults to periods active in the batch month.")
    pkg.add_parameter("IncludePartialPeriod", "True", dtype="bool",
                      description="Include an in-flight period pro-rated to date.")

    start = pkg.add(log_package_start(pkg))
    refresh = pkg.add(ExecuteSql(
        "Refresh Quota Attainment",
        CONN_DW,
        QUOTA_SQL,
        result_type="ResultSetType_SingleRow",
        parameter_bindings=[
            ("$Package::BatchId", 0, "LONG"),
            ("$Package::AttainmentPeriod", 1, "NVARCHAR"),
            ("$Package::IncludePartialPeriod", 2, "BYTE"),
        ],
        result_bindings=[
            ("0", "User::RowsInserted"),
            ("1", "User::RowsRead"),
            ("2", "User::RowsRejected"),
            ("3", "User::RowsUpdated"),
        ],
        timeout=1800,
    ))
    counts = pkg.add(log_row_count("Fact.Monthly Salesperson Performance"))
    done = pkg.add(log_package_success())
    pkg.chain(start, refresh, counts, done)
    return pkg


# ---------------------------------------------------------------------------
# SLS_Load_PromotionRedemption
# ---------------------------------------------------------------------------

PROMOTION_SQL = """
SET NOCOUNT ON;
SET XACT_ABORT ON;
DECLARE @BatchId bigint = ?, @Mode nvarchar(10) = ?;
DECLARE @AsOf date = (
    SELECT BusinessDate FROM WideWorldImporters_Staging.etl.Batch WHERE BatchId = @BatchId
);
IF @Mode NOT IN (N'REGIONAL', N'STRICT')
    THROW 50000, 'Invalid promotion attribution mode.', 1;

SELECT r.PromotionRedemptionID, r.CustomerID, r.OrderID, r.CurrencyCode, r.DiscountValue,
       p.PromotionID, p.PromotionCode, p.RegionCode, p.StartDate, p.EndDate,
       p.BudgetAmount, p.BudgetCurrencyCode, d.[Promotion Key],
       CONVERT(date, r.RedeemedWhen) AS RedeemedDate,
       CASE WHEN r.CurrencyCode = N'USD' THEN 1 ELSE fx.ConversionRate END AS ReportingRate,
       k.CategoryKey, k.ChannelKey, k.CategoryCount, k.ChannelCount, k.Units, k.Revenue,
       DATEADD(day, CASE WHEN @Mode = N'STRICT' THEN 0 WHEN p.RegionCode = N'NA' THEN 30
                         WHEN p.RegionCode = N'APAC' THEN 14 ELSE 0 END, p.EndDate) AS AttributionEnd
INTO #Redemptions
FROM WideWorldImporters.Sales.PromotionRedemptions AS r
JOIN WideWorldImporters.Sales.Promotions AS p ON p.PromotionID = r.PromotionID
OUTER APPLY (
    SELECT TOP (1) d.[Promotion Key] FROM Dimension.Promotion AS d
    WHERE d.[WWI Promotion ID] = p.PromotionID
      AND CONVERT(date, r.RedeemedWhen) >= d.[Valid From] AND CONVERT(date, r.RedeemedWhen) < d.[Valid To]
    ORDER BY d.[Valid From] DESC, d.[Promotion Key] DESC
) AS d
OUTER APPLY (
    SELECT TOP (1) f.ConversionRate FROM WideWorldImporters_Staging.stg.FxRate AS f
    WHERE f.FromCurrencyCode = r.CurrencyCode COLLATE DATABASE_DEFAULT AND f.ToCurrencyCode = N'USD'
      AND f.RateTypeCode = N'SPOT' AND f.RateDate = CONVERT(date, r.RedeemedWhen)
    ORDER BY f.IsTreasuryOverride DESC, f.BatchId DESC, f.StagingFxRateId DESC
) AS fx
OUTER APPLY (
    SELECT MIN(i.[Product Category Key]) AS CategoryKey, MIN(o.[Sales Channel Key]) AS ChannelKey,
           COUNT(DISTINCT COALESCE(i.[Product Category Key], 0)) AS CategoryCount,
           COUNT(DISTINCT COALESCE(o.[Sales Channel Key], 0)) AS ChannelCount,
           SUM(COALESCE(o.[Quantity Ordered], o.Quantity)) AS Units,
           SUM(o.[Net Order Amount Reporting]) AS Revenue
    FROM Fact.[Order] AS o
    LEFT JOIN Dimension.[Stock Item] AS i ON i.[Stock Item Key] = o.[Stock Item Key]
    WHERE o.[WWI Order ID] = r.OrderID AND o.[Promotion Key] = d.[Promotion Key]
) AS k
WHERE r.RedemptionStatus = N'APPLIED' AND r.RedeemedWhen < DATEADD(day, 1, @AsOf);

SELECT *, CASE WHEN RedeemedDate < StartDate OR RedeemedDate > AttributionEnd THEN N'PROMOTION_SPILL'
               WHEN [Promotion Key] IS NULL OR CategoryKey IS NULL OR CategoryCount <> 1
                    OR ChannelCount <> 1 OR COALESCE(ReportingRate, 0) <= 0 THEN N'PROMOTION_LOOKUP' END AS RejectCode
INTO #Classified FROM #Redemptions;

BEGIN TRANSACTION;

INSERT INTO WideWorldImporters_Staging.etl.RejectedRecord
    (BatchId, ObjectName, BusinessKey, RejectReasonCode, RejectReason, RejectStage)
SELECT @BatchId, N'Sales.PromotionRedemptions', CONVERT(nvarchar(20), PromotionRedemptionID), RejectCode,
       CASE WHEN RejectCode = N'PROMOTION_SPILL' THEN N'Redemption outside its attribution window.'
            ELSE N'Redemption has no unique order category and channel, promotion key, or reporting FX rate.' END, N'Fact'
FROM #Classified WHERE RejectCode IS NOT NULL;
DECLARE @Rejected int = @@ROWCOUNT;

INSERT INTO WideWorldImporters_Staging.etl.RejectedRecord
    (BatchId, ObjectName, BusinessKey, RejectReasonCode, RejectReason, RejectStage)
SELECT @BatchId, N'Sales.Promotions', CONVERT(nvarchar(20), PromotionID), N'PROMOTION_OVER_BUDGET',
       N'Attributed discounts exceed the promotion budget in the budget currency.', N'Fact'
FROM #Classified
WHERE RedeemedDate BETWEEN StartDate AND AttributionEnd
GROUP BY PromotionID
HAVING COUNT(CASE WHEN CurrencyCode = BudgetCurrencyCode THEN 1 END) = COUNT(*)
   AND SUM(DiscountValue) > MAX(BudgetAmount);

SELECT [Promotion Key], CategoryKey, ChannelKey, RegionCode, MAX(PromotionCode) AS PromotionCode,
       MIN(StartDate) AS StartDate, MAX(EndDate) AS EndDate,
       COUNT(DISTINCT CustomerID) AS Customers, SUM(DiscountValue * ReportingRate) AS Discount
INTO #Discounts
FROM #Classified WHERE RejectCode IS NULL
GROUP BY [Promotion Key], CategoryKey, ChannelKey, RegionCode;

SELECT [Promotion Key], CategoryKey, ChannelKey, RegionCode, SUM(Units) AS Units, SUM(Revenue) AS Revenue
INTO #Orders
FROM (
    SELECT DISTINCT [Promotion Key], CategoryKey, ChannelKey, RegionCode, OrderID, Units, Revenue
    FROM #Classified WHERE RejectCode IS NULL
) AS o
GROUP BY [Promotion Key], CategoryKey, ChannelKey, RegionCode;

UPDATE target
SET [Participating Customer Count] = s.Customers, [Discount Cost Reporting] = s.Discount,
    [Promoted Units Sold] = o.Units, [Promotion Revenue Reporting] = o.Revenue,
    [Refresh Batch Id] = @BatchId, [Refreshed Datetime] = SYSUTCDATETIME()
FROM Aggregate.[Promotion Effectiveness] AS target
JOIN #Discounts AS s ON s.[Promotion Key] = target.[Promotion Key] AND s.CategoryKey = target.[Product Category Key]
    AND s.RegionCode COLLATE DATABASE_DEFAULT = target.[Region Code]
    AND (s.ChannelKey = target.[Sales Channel Key] OR (s.ChannelKey IS NULL AND target.[Sales Channel Key] IS NULL))
JOIN #Orders AS o ON o.[Promotion Key] = s.[Promotion Key] AND o.CategoryKey = s.CategoryKey
    AND o.RegionCode = s.RegionCode AND (o.ChannelKey = s.ChannelKey OR (o.ChannelKey IS NULL AND s.ChannelKey IS NULL));
DECLARE @Updated int = @@ROWCOUNT;

INSERT INTO Aggregate.[Promotion Effectiveness]
    ([Promotion Key], [Product Category Key], [Sales Channel Key], [Region Code], [Promotion Code],
     [Promotion Start Date], [Promotion End Date], [Participating Customer Count], [Discount Cost Reporting],
     [Promoted Units Sold], [Promotion Revenue Reporting], [Refresh Batch Id], [Refreshed Datetime])
SELECT s.[Promotion Key], s.CategoryKey, s.ChannelKey, s.RegionCode, s.PromotionCode,
       s.StartDate, s.EndDate, s.Customers, s.Discount, o.Units, o.Revenue, @BatchId, SYSUTCDATETIME()
FROM #Discounts AS s
JOIN #Orders AS o ON o.[Promotion Key] = s.[Promotion Key] AND o.CategoryKey = s.CategoryKey
    AND o.RegionCode = s.RegionCode AND (o.ChannelKey = s.ChannelKey OR (o.ChannelKey IS NULL AND s.ChannelKey IS NULL))
WHERE NOT EXISTS (
    SELECT 1 FROM Aggregate.[Promotion Effectiveness] AS g WITH (UPDLOCK, HOLDLOCK)
    WHERE g.[Promotion Key] = s.[Promotion Key] AND g.[Product Category Key] = s.CategoryKey
      AND g.[Region Code] = s.RegionCode COLLATE DATABASE_DEFAULT
      AND (g.[Sales Channel Key] = s.ChannelKey OR (g.[Sales Channel Key] IS NULL AND s.ChannelKey IS NULL))
);
DECLARE @Written int = @@ROWCOUNT;
COMMIT TRANSACTION;

SELECT @Written, (SELECT COUNT(*) FROM #Redemptions), @Rejected, @Updated;
""".strip()


def build_sls_load_promotionredemption():
    pkg = new_package(
        "SLS_Load_PromotionRedemption",
        "Attributes applied redemptions using the regional promotion window, updates the "
        "promotion effectiveness aggregate, and flags spill and over-budget promotions.",
        source_system="WWIOLTP",
        connections=(CONN_DW,),
    )
    pkg.add_parameter("AttributionMode", "REGIONAL", dtype="string",
                      description="REGIONAL uses the per-region window; STRICT uses the promotion window only.")
    start = pkg.add(log_package_start(pkg))
    refresh = pkg.add(ExecuteSql(
        "Refresh Promotion Redemption",
        CONN_DW,
        PROMOTION_SQL,
        result_type="ResultSetType_SingleRow",
        parameter_bindings=[
            ("$Package::BatchId", 0, "LONG"),
            ("$Package::AttributionMode", 1, "NVARCHAR"),
        ],
        result_bindings=[
            ("0", "User::RowsInserted"),
            ("1", "User::RowsRead"),
            ("2", "User::RowsRejected"),
            ("3", "User::RowsUpdated"),
        ],
        timeout=1200,
    ))
    counts = pkg.add(log_row_count("Aggregate.Promotion Effectiveness"))
    done = pkg.add(log_package_success())
    pkg.chain(start, refresh, counts, done)
    return pkg


BUILDERS = [
    build_sls_load_quotaattainment,
    build_sls_load_promotionredemption,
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
