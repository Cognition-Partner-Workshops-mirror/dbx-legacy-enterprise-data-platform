"""Emit the WWI_Procurement domain packages (ssis/13_procurement).

Procurement was the last domain onto the warehouse and it shows: the spend load
still carries the old ERP contract keys, three-way matching reimplements the
tolerance rules that also exist in the ERP, and the supplier statement export
writes a fixed-layout file because two of the larger suppliers never moved off
it.

Run:  python3 ssis/13_procurement/build_procurement_packages.py
"""

from __future__ import annotations

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(REPO_ROOT, "tools", "ssisgen"))

import project  # noqa: E402
from patterns import (CONN_DW, CONN_FILES, CONN_STAGING, exec_proc,  # noqa: E402
                      log_package_start, log_package_success, log_row_count,
                      new_package, truncate)
from ssisgen import (Column, DataFlow, DataFlowTask, ExecuteSql, Expression,  # noqa: E402
                     date_col, int_col, money_col, str_col)

PROJECT_NAME = "WWI_Procurement"
CONNECTIONS = ["WWI_Staging_DB", "WWI_DW_Destination_DB", "WWI_Archive_Files", "WWI_Quarantine_Files"]


def bool_col(name):
    return Column(name, "bool")


# ---------------------------------------------------------------------------
# PRC_Load_PurchaseSpend
# ---------------------------------------------------------------------------

SPEND_SQL = """
SET NOCOUNT ON;
SET XACT_ABORT ON;

DECLARE @BatchId bigint = ?, @Category nvarchar(20) = ?, @FullHistory bit = ?;
DECLARE @BusinessDate date = (
    SELECT BusinessDate FROM WideWorldImporters_Staging.etl.Batch WHERE BatchId = @BatchId
);
DECLARE @MonthStart date = DATEFROMPARTS(YEAR(@BusinessDate), MONTH(@BusinessDate), 1);
DECLARE @RowsUpdated int, @RowsRejected int;

WITH staged AS (
    SELECT l.PurchaseOrderLineBusinessKey, l.SourceSystemCode,
           h.SourcePurchaseOrderId, h.PurchaseOrderNumber, l.LineNumber, h.OrderDate,
           l.OrderQuantity, l.UnitPriceAmount, l.ExtendedAmount, l.ExtendedAmountUsd,
           l.RecoverableTaxAmount, h.TransactionCurrencyCode, h.TransactionFxRate,
           h.RegionCode, h.IncotermCode, h.PromisedDate, l.OrderUomCode,
           supplier.OltpSupplierId, item.OltpStockItemId, contract.ContractNumber,
           ROW_NUMBER() OVER (PARTITION BY l.SourceSystemCode, l.PurchaseOrderLineBusinessKey
                              ORDER BY l.BatchId DESC, l.StagingPurchaseOrderLineId DESC) AS version
    FROM WideWorldImporters_Staging.stg.PurchaseOrderLine AS l
    JOIN WideWorldImporters_Staging.stg.PurchaseOrder AS h
      ON h.PurchaseOrderBusinessKey = l.PurchaseOrderBusinessKey AND h.BatchId = l.BatchId
    OUTER APPLY (
        SELECT TOP (1) s.OltpSupplierId FROM WideWorldImporters_Staging.stg.Supplier AS s
        WHERE s.SupplierBusinessKey = h.SupplierBusinessKey AND s.IsSurvivorRow = 1
        ORDER BY s.BatchId DESC, s.StagingSupplierId DESC
    ) AS supplier
    OUTER APPLY (
        SELECT TOP (1) i.OltpStockItemId FROM WideWorldImporters_Staging.stg.StockItem AS i
        WHERE i.ProductBusinessKey = l.ProductBusinessKey
        ORDER BY i.BatchId DESC, i.StagingStockItemId DESC
    ) AS item
    OUTER APPLY (
        SELECT TOP (1) c.ContractNumber FROM WideWorldImporters_Staging.stg.VendorContract AS c
        WHERE c.ContractBusinessKey = h.ContractBusinessKey
          AND c.SupplierBusinessKey = h.SupplierBusinessKey
          AND h.OrderDate BETWEEN c.StartDate AND COALESCE(c.EndDate, '99991231')
        ORDER BY c.BatchId DESC, c.StagingVendorContractId DESC
    ) AS contract
    WHERE h.OrderDate <= @BusinessDate
      AND (@FullHistory = 1 OR l.BatchId = @BatchId OR h.OrderDate >= @MonthStart)
      AND h.IsCancelled = 0 AND h.PurchaseOrderStatusCode NOT IN (N'CANC', N'DRAFT')
      AND (l.DqStatusCode IN (N'PASS', N'WARN')
           OR (l.SourceSystemCode = N'WWI_OLTP' AND l.DqStatusCode = N'PENDING'))
)
SELECT * INTO #Spend FROM staged WHERE version = 1;

WITH matches AS (
    SELECT s.PurchaseOrderLineBusinessKey, s.SourceSystemCode, f.[Purchase Key],
           vc.[Vendor Contract Key],
           COUNT(*) OVER (PARTITION BY s.SourceSystemCode, s.PurchaseOrderLineBusinessKey) AS fact_matches,
           COUNT(*) OVER (PARTITION BY f.[Purchase Key]) AS stage_matches
    FROM #Spend AS s
    JOIN Fact.Purchase AS f ON f.[Date Key] = s.OrderDate
    JOIN Dimension.Supplier AS supplier ON supplier.[Supplier Key] = f.[Supplier Key]
    JOIN Dimension.[Stock Item] AS item ON item.[Stock Item Key] = f.[Stock Item Key]
    LEFT JOIN Dimension.[Product Category] AS category
      ON category.[Product Category Key] = item.[Product Category Key]
    OUTER APPLY (
        SELECT TOP (1) v.[Vendor Contract Key] FROM Dimension.[Vendor Contract] AS v
        WHERE v.[Contract Number] = s.ContractNumber COLLATE DATABASE_DEFAULT
          AND v.[Supplier Key] = f.[Supplier Key]
          AND s.OrderDate >= v.[Effective From] AND s.OrderDate < v.[Effective To]
        ORDER BY v.[Effective From] DESC, v.[Vendor Contract Key] DESC
    ) AS vc
    WHERE (@Category = N'ALL' OR category.[Category Code] = @Category) AND (
        (s.SourceSystemCode = N'WWI_OLTP'
         AND f.[WWI Purchase Order ID] = TRY_CONVERT(int, s.SourcePurchaseOrderId)
         AND supplier.[WWI Supplier ID] = s.OltpSupplierId
         AND item.[WWI Stock Item ID] = s.OltpStockItemId
         AND f.[Ordered Outers] = s.OrderQuantity
         AND (f.[Purchase Order Line Number] IS NULL OR f.[Purchase Order Line Number] = s.LineNumber))
        OR
        (s.SourceSystemCode <> N'WWI_OLTP'
         AND f.[WWI Purchase Order ID] IS NULL
         AND f.[Purchase Order Number] = s.PurchaseOrderNumber COLLATE DATABASE_DEFAULT
         AND f.[Purchase Order Line Number] = s.LineNumber)
    )
)
SELECT * INTO #Resolved FROM matches WHERE fact_matches = 1 AND stage_matches = 1;

BEGIN TRANSACTION;

UPDATE f
SET [Purchase Order Number] = s.PurchaseOrderNumber,
    [Purchase Order Line Number] = s.LineNumber,
    [Region Code] = COALESCE(s.RegionCode, f.[Region Code]),
    [Vendor Contract Key] = COALESCE(r.[Vendor Contract Key], f.[Vendor Contract Key]),
    [Transaction Currency Code] = COALESCE(s.TransactionCurrencyCode, f.[Transaction Currency Code]),
    [FX Rate To Reporting] = COALESCE(s.TransactionFxRate, f.[FX Rate To Reporting]),
    [Incoterm Code] = COALESCE(s.IncotermCode, f.[Incoterm Code]),
    [Unit Cost] = s.UnitPriceAmount,
    [Extended Cost] = s.ExtendedAmount,
    [Recoverable Tax Amount] = COALESCE(s.RecoverableTaxAmount, f.[Recoverable Tax Amount]),
    [Landed Cost Reporting] = COALESCE(f.[Landed Cost Reporting],
        s.ExtendedAmountUsd + COALESCE(f.[Freight In Amount], 0) + COALESCE(f.[Customs Duty Amount], 0)),
    [Source UOM Code] = COALESCE(s.OrderUomCode, f.[Source UOM Code]),
    [Expected Receipt Date Key] = COALESCE(s.PromisedDate, f.[Expected Receipt Date Key]),
    [Batch Id] = @BatchId, [Load Datetime] = SYSUTCDATETIME()
FROM Fact.Purchase AS f
JOIN #Resolved AS r ON r.[Purchase Key] = f.[Purchase Key]
JOIN #Spend AS s ON s.PurchaseOrderLineBusinessKey = r.PurchaseOrderLineBusinessKey
                AND s.SourceSystemCode = r.SourceSystemCode
WHERE s.UnitPriceAmount IS NOT NULL AND s.ExtendedAmount IS NOT NULL;
SET @RowsUpdated = @@ROWCOUNT;

INSERT INTO WideWorldImporters_Staging.etl.RejectedRecord
    (BatchId, ObjectName, BusinessKey, RejectReasonCode, RejectReason, RejectStage)
SELECT @BatchId, N'Fact.Purchase', s.PurchaseOrderLineBusinessKey, N'UNRESOLVED_SPEND_LINE',
       N'Purchase line has no unique warehouse fact row or no observed price.', N'Fact'
FROM #Spend AS s
LEFT JOIN #Resolved AS r ON r.PurchaseOrderLineBusinessKey = s.PurchaseOrderLineBusinessKey
                        AND r.SourceSystemCode = s.SourceSystemCode
WHERE (@Category = N'ALL' AND r.[Purchase Key] IS NULL)
   OR (r.[Purchase Key] IS NOT NULL AND (s.UnitPriceAmount IS NULL OR s.ExtendedAmount IS NULL));
SET @RowsRejected = @@ROWCOUNT;

COMMIT TRANSACTION;
SELECT @RowsUpdated, @RowsUpdated + @RowsRejected, @RowsRejected;
""".strip()


def build_prc_load_purchasespend():
    pkg = new_package(
        "PRC_Load_PurchaseSpend",
        "Enriches loaded purchase lines with staged spend, regional attribution and vendor "
        "contract linkage. Only unique fact matches are updated.",
        source_system="ORAERP",
        connections=(CONN_DW,),
    )
    pkg.add_parameter("SpendCategoryScope", "ALL", dtype="string",
                      description="ALL, or a single procurement category code.")

    start = pkg.add(log_package_start(pkg))
    enrich = pkg.add(ExecuteSql(
        "Enrich Purchase Spend",
        CONN_DW,
        SPEND_SQL,
        result_type="ResultSetType_SingleRow",
        parameter_bindings=[
            ("$Package::BatchId", 0, "LONG"),
            ("$Package::SpendCategoryScope", 1, "NVARCHAR"),
            ("$Package::ReloadFullHistory", 2, "BYTE"),
        ],
        result_bindings=[("0", "User::RowsUpdated"), ("1", "User::RowsRead"), ("2", "User::RowsRejected")],
        timeout=3600,
    ))
    counts = pkg.add(ExecuteSql(
        "Log Row Counts",
        CONN_STAGING,
        "EXEC etl.usp_LogRowCount @PackageExecutionId = ?, @ObjectName = N'Fact.Purchase', "
        "@SourceRowCount = ?, @TargetRowCount = ?, @UpdateRowCount = ?, @RejectRowCount = ?;",
        parameter_bindings=[
            ("User::PackageExecutionId", 0, "LONG"),
            ("User::RowsRead", 1, "LONG"),
            ("User::RowsUpdated", 2, "LONG"),
            ("User::RowsUpdated", 3, "LONG"),
            ("User::RowsRejected", 4, "LONG"),
        ],
    ))
    done = pkg.add(log_package_success())

    pkg.chain(start, enrich, counts, done)
    return pkg


# ---------------------------------------------------------------------------
# PRC_Load_ReceiptMatching
# ---------------------------------------------------------------------------

RECEIPT_SQL = """
SELECT  r.ReceiptId
,       r.ReceiptNumber
,       r.PurchaseOrderNumber
,       r.LineNumber
,       r.ReceivedAtUtc
,       r.ReceivedOuters
,       r.WarehouseSiteCode
,       pol.OrderedOuters
,       pol.ExpectedUnitPricePerOuter
,       ail.InvoicedOuters
,       ail.InvoicedUnitPrice
,       ail.ApInvoiceNumber
,       poh.SupplierId
,       poh.RegionCode
        /* Three-way match tolerances: quantity tolerance is a percentage,
           price tolerance is both a percentage and an absolute floor so that
           low-value lines do not fail on rounding. */
,       ISNULL(tol.QuantityTolerancePercent, 2)         AS QuantityTolerancePercent
,       ISNULL(tol.PriceTolerancePercent, 3)            AS PriceTolerancePercent
,       ISNULL(tol.PriceToleranceAbsolute, 1.00)        AS PriceToleranceAbsolute
FROM    stg.Receipt AS r
INNER JOIN stg.PurchaseOrderLine AS pol
        ON  pol.PurchaseOrderNumber = r.PurchaseOrderNumber
        AND pol.LineNumber = r.LineNumber
INNER JOIN stg.PurchaseOrderHeader AS poh
        ON  poh.PurchaseOrderNumber = r.PurchaseOrderNumber
LEFT OUTER JOIN stg.ApInvoiceLine AS ail
        ON  ail.PurchaseOrderNumber = r.PurchaseOrderNumber
        AND ail.PurchaseOrderLineNumber = r.LineNumber
LEFT OUTER JOIN stg.MatchTolerance AS tol
        ON  tol.RegionCode = poh.RegionCode
        AND tol.CategoryCode = pol.CategoryCode
WHERE   r.LoadBatchId = ?
""".strip()


def build_prc_load_receiptmatching():
    pkg = new_package(
        "PRC_Load_ReceiptMatching",
        "Three-way matches receipts against the purchase order and the AP invoice line and loads "
        "the receipt fact with the match result. Quantity and price variances are evaluated "
        "against the regional tolerance table; unmatched receipts are held as goods-received-not-"
        "invoiced so the accrual report can pick them up.",
        source_system="ORAERP",
        connections=(CONN_DW,),
        extra_variables=[("GrniCount", 0, "int"), ("MatchExceptionCount", 0, "int")],
    )
    pkg.add_parameter("AccrualCutoffDays", 45, dtype="int",
                      description="Age at which an unmatched receipt is escalated rather than accrued.")

    start = pkg.add(log_package_start(pkg))
    clear = pkg.add(truncate("work.ReceiptMatch"))

    columns = [
        int_col("ReceiptId"), str_col("ReceiptNumber", 20), str_col("PurchaseOrderNumber", 20),
        int_col("LineNumber"), date_col("ReceivedAtUtc"), int_col("ReceivedOuters"),
        str_col("WarehouseSiteCode", 10), int_col("OrderedOuters"),
        money_col("ExpectedUnitPricePerOuter"), int_col("InvoicedOuters"),
        money_col("InvoicedUnitPrice"), str_col("ApInvoiceNumber", 30), int_col("SupplierId"),
        str_col("RegionCode", 4), money_col("QuantityTolerancePercent"),
        money_col("PriceTolerancePercent"), money_col("PriceToleranceAbsolute"),
    ]
    flow = DataFlow("Match Receipts")
    flow.oledb_source("stg Receipt", CONN_STAGING, RECEIPT_SQL, columns, timeout=3600)
    flow.derived_column("Derive Match Variances", [
        ("QuantityVariance",
         "ReceivedOuters - ISNULL(InvoicedOuters) ? 0 : InvoicedOuters", int_col("QuantityVariance")),
        ("PriceVariance",
         "ISNULL(InvoicedUnitPrice) ? (DT_NUMERIC,18,2)0 : "
         "InvoicedUnitPrice - ExpectedUnitPricePerOuter", money_col("PriceVariance")),
        ("IsInvoiced", "ISNULL(ApInvoiceNumber) ? (DT_BOOL)0 : (DT_BOOL)1", bool_col("IsInvoiced")),
    ])
    flow.derived_column("Evaluate Match Result", [
        ("MatchResultCode",
         'IsInvoiced == (DT_BOOL)0 ? (DT_WSTR,12)"GRNI" : '
         '(ABS(PriceVariance) <= PriceToleranceAbsolute || '
         'ABS(PriceVariance) * 100 / (ExpectedUnitPricePerOuter == 0 ? 1 : ExpectedUnitPricePerOuter) '
         '<= PriceTolerancePercent ? '
         '(ABS(QuantityVariance) * 100 / (OrderedOuters == 0 ? 1 : OrderedOuters) '
         '<= QuantityTolerancePercent ? (DT_WSTR,12)"MATCHED" : (DT_WSTR,12)"QTYEXCEPT") : '
         '(DT_WSTR,12)"PRICEEXCEPT")',
         str_col("MatchResultCode", 12)),
        ("ReceiptAgeDays", 'DATEDIFF("Dy", ReceivedAtUtc, GETDATE())', int_col("ReceiptAgeDays")),
    ])
    flow.conditional_split("Split Match Outcome", [
        ("Matched", 'MatchResultCode == "MATCHED"'),
        ("Grni", 'MatchResultCode == "GRNI"'),
        ("Exception", 'MatchResultCode == "QTYEXCEPT" || MatchResultCode == "PRICEEXCEPT"'),
    ])
    flow.row_count("Count Matched Receipts", "User::RowsInserted")
    flow.oledb_destination("Fact Purchase Receipt", CONN_DW, "[Fact].[Purchase Receipt]",
                           batch_size=100000)
    flow.branch_destination("work ReceiptGrni", CONN_STAGING, "[work].[ReceiptGrni]",
                            "Split Match Outcome", "Grni")
    flow.branch_destination("work ReceiptMatchException", CONN_STAGING,
                            "[work].[ReceiptMatchException]", "Split Match Outcome", "Exception")
    match = pkg.add(DataFlowTask(flow))

    accrue = pkg.add(ExecuteSql(
        "Accrue GRNI",
        CONN_DW,
        "INSERT INTO Fact.[Purchase Receipt] "
        "    ([Receipt Number], [Purchase Order Number], [Supplier Key], [Received Outers], "
        "     [Accrual Amount], [Match Result Code], [Receipt Date]) "
        "SELECT g.ReceiptNumber, g.PurchaseOrderNumber, s.[Supplier Key], g.ReceivedOuters, "
        "       g.ReceivedOuters * g.ExpectedUnitPricePerOuter, N'ACCRUED', g.ReceivedAtUtc "
        "FROM   work.ReceiptGrni AS g "
        "INNER JOIN Dimension.Supplier AS s "
        "        ON s.[WWI Supplier ID] = g.SupplierId AND s.[Valid To] > SYSDATETIME() "
        "WHERE  g.ReceiptAgeDays <= ?;",
        parameter_bindings=[("$Package::AccrualCutoffDays", 0, "LONG")],
    ))
    exceptions = pkg.add(ExecuteSql(
        "Raise Match Exceptions",
        CONN_STAGING,
        "INSERT INTO etl.RejectedRecord "
        "    (BatchId, ObjectName, RejectStage, RejectReasonCode, RejectReason, "
        "     BusinessKey, LoggedAtUtc, IsReprocessed) "
        "SELECT ?, N'stg.Receipt', N'Fact', MatchResultCode, "
        "       N'Three-way match exception outside the regional tolerance', "
        "       ReceiptNumber, SYSUTCDATETIME(), 0 "
        "FROM   work.ReceiptMatchException;",
        parameter_bindings=[("$Package::BatchId", 0, "LONG")],
    ))
    measure = pkg.add(ExecuteSql(
        "Measure Match Outcomes",
        CONN_STAGING,
        "SELECT (SELECT COUNT(*) FROM work.ReceiptGrni) AS GrniRows, "
        "       (SELECT COUNT(*) FROM work.ReceiptMatchException) AS ExceptionRows;",
        result_type="ResultSetType_SingleRow",
        result_bindings=[("0", "User::GrniCount"), ("1", "User::MatchExceptionCount")],
    ))
    counts = pkg.add(log_row_count("Fact.Purchase Receipt"))
    done = pkg.add(log_package_success())

    pkg.link(start, clear)
    pkg.link(clear, match)
    pkg.link(match, accrue)
    pkg.link(accrue, exceptions, value="Completion")
    pkg.link(exceptions, measure)
    pkg.link(measure, counts)
    pkg.link(counts, done)
    return pkg


# ---------------------------------------------------------------------------
# PRC_Load_SupplierScorecard
# ---------------------------------------------------------------------------


SCORECARD_SQL = """
SET NOCOUNT ON;
SET XACT_ABORT ON;

DECLARE @BatchId bigint = ?, @WindowDays int = ?, @MinimumOrders int = ?;
DECLARE @AsOf date = (
    SELECT BusinessDate FROM WideWorldImporters_Staging.etl.Batch WHERE BatchId = @BatchId
);
DECLARE @From date = DATEADD(day, 1 - @WindowDays, @AsOf);
DECLARE @Month date = DATEFROMPARTS(YEAR(@AsOf), MONTH(@AsOf), 1);
DECLARE @RowsInserted int;

WITH purchases AS (
    SELECT p.[Supplier Key] AS SupplierKey, i.[Product Category Key] AS CategoryKey,
           COALESCE(p.[Region Code], s.[Region Code], N'UNKN') AS RegionCode,
           p.[Vendor Contract Key] AS ContractKey,
           COALESCE(p.[Purchase Order Number], CONVERT(nvarchar(20), p.[WWI Purchase Order ID])) AS OrderNumber,
           p.[Purchase Order Line Number] AS LineNumber, p.[Landed Cost Reporting] AS Spend
    FROM Fact.Purchase AS p
    JOIN Dimension.Supplier AS s ON s.[Supplier Key] = p.[Supplier Key]
    LEFT JOIN Dimension.[Stock Item] AS i ON i.[Stock Item Key] = p.[Stock Item Key]
    WHERE p.[Date Key] BETWEEN @From AND @AsOf
), spend AS (
    SELECT SupplierKey, CategoryKey,
           CASE WHEN COUNT(DISTINCT RegionCode) = 1 THEN MAX(RegionCode) ELSE N'UNKN' END AS RegionCode,
           CASE WHEN COUNT(DISTINCT ContractKey) = 1 AND COUNT(ContractKey) = COUNT(*)
                THEN MAX(ContractKey) END AS ContractKey,
           COUNT(DISTINCT OrderNumber) AS Orders, COUNT(*) AS Lines, SUM(Spend) AS Committed,
           SUM(CASE WHEN ContractKey > 0 THEN Spend END) AS ContractSpend,
           SUM(CASE WHEN COALESCE(ContractKey, 0) <= 0 THEN Spend END) AS MaverickSpend
    FROM purchases
    GROUP BY SupplierKey, CategoryKey
), receipts AS (
    SELECT p.SupplierKey, p.CategoryKey, COUNT(*) AS Receipts,
           SUM(CONVERT(int, r.[On Time Flag])) AS OnTime,
           AVG(CONVERT(decimal(12,4), r.[On Time Flag]) * 100) AS OnTimePct,
           AVG(CONVERT(decimal(12,4), r.[In Full Flag]) * 100) AS AccuracyPct,
           AVG(CASE WHEN r.[Price Variance Amount] IS NULL THEN NULL
                    WHEN ABS(r.[Price Variance Amount]) < 0.005 THEN 100.0 ELSE 0.0 END) AS PricePct,
           100.0 * SUM(r.[Quantity Rejected Base UOM]) / NULLIF(SUM(r.[Quantity Received Base UOM]), 0) AS RejectPct,
           SUM(r.[Quantity Rejected Base UOM]) AS Rejected,
           SUM(r.[Price Variance Amount]) AS PriceVariance,
           SUM(r.[Receipt Value Reporting]) AS Recognised
    FROM Fact.[Purchase Receipt] AS r
    CROSS APPLY (
        SELECT TOP (1) p.SupplierKey, p.CategoryKey FROM purchases AS p
        WHERE p.SupplierKey = r.[Supplier Key] AND p.OrderNumber = r.[Purchase Order Number]
          AND p.LineNumber = r.[Purchase Order Line Number]
        GROUP BY p.SupplierKey, p.CategoryKey
        HAVING (SELECT COUNT(*) FROM purchases AS x
                WHERE x.SupplierKey = r.[Supplier Key] AND x.OrderNumber = r.[Purchase Order Number]
                  AND x.LineNumber = r.[Purchase Order Line Number]) = 1
    ) AS p
    WHERE r.[Receipt Date Key] BETWEEN @From AND @AsOf
    GROUP BY p.SupplierKey, p.CategoryKey
)
SELECT s.*, r.Receipts, r.OnTime, r.OnTimePct, r.AccuracyPct, r.RejectPct,
       r.Rejected, r.PriceVariance, r.Recognised,
       CASE WHEN s.Orders >= @MinimumOrders THEN
           r.OnTimePct * COALESCE(w.OnTimeWeight, 0.4)
           + r.AccuracyPct * COALESCE(w.AccuracyWeight, 0.2)
           + r.PricePct * COALESCE(w.PriceWeight, 0.2)
           + (100 - r.RejectPct) * COALESCE(w.QualityWeight, 0.2) END AS Score
INTO #Scorecard
FROM spend AS s
LEFT JOIN receipts AS r ON r.SupplierKey = s.SupplierKey
    AND (r.CategoryKey = s.CategoryKey OR (r.CategoryKey IS NULL AND s.CategoryKey IS NULL))
LEFT JOIN WideWorldImporters_Staging.etl.SupplierScoringWeight AS w
    ON w.RegionCode COLLATE DATABASE_DEFAULT = s.RegionCode AND w.EffectiveFrom <= @AsOf;

BEGIN TRANSACTION;
DELETE FROM Aggregate.[Supplier Performance] WHERE [Calendar Month] = @Month;

INSERT INTO Aggregate.[Supplier Performance] (
    [Calendar Month], [Supplier Key], [Product Category Key], [Region Code], [Vendor Contract Key],
    [Purchase Order Count], [Purchase Line Count], [Receipt Count], [Committed Spend Reporting],
    [Recognised Spend Reporting], [Contract Covered Spend], [Maverick Spend Reporting],
    [On Time Receipt Count], [On Time Percent], [In Full Percent], [Quality Reject Rate Percent],
    [Rejected Quantity], [Price Variance Reporting], [Scorecard Rating Code], [Refresh Batch Id], [Refreshed Datetime]
)
SELECT @Month, SupplierKey, CategoryKey, RegionCode, ContractKey, Orders, Lines, COALESCE(Receipts, 0),
       Committed, Recognised, ContractSpend, MaverickSpend, OnTime, OnTimePct, AccuracyPct, RejectPct,
       Rejected, PriceVariance,
       CASE WHEN Score IS NULL THEN N'NR' WHEN Score >= 95 THEN N'A'
            WHEN Score >= 85 THEN N'B' WHEN Score >= 70 THEN N'C' ELSE N'D' END,
       @BatchId, SYSUTCDATETIME()
FROM #Scorecard;
SET @RowsInserted = @@ROWCOUNT;
COMMIT TRANSACTION;

SELECT @RowsInserted, COALESCE(SUM(Lines), 0) FROM #Scorecard;
""".strip()


def build_prc_load_supplierscorecard():
    pkg = new_package(
        "PRC_Load_SupplierScorecard",
        "Refreshes supplier and category scorecards from observed purchase and receipt facts. "
        "A supplier without sufficient orders or complete scoring measures is not rated.",
        source_system="ORAERP",
        connections=(CONN_DW,),
    )
    pkg.add_parameter("ScoringWindowDays", 90, dtype="int",
                      description="Rolling window the scorecard is measured over.")
    pkg.add_parameter("MinimumOrdersForScore", 5, dtype="int",
                      description="Below this order count the supplier is not scored.")

    start = pkg.add(log_package_start(pkg))
    refresh = pkg.add(ExecuteSql(
        "Refresh Supplier Scorecard",
        CONN_DW,
        SCORECARD_SQL,
        result_type="ResultSetType_SingleRow",
        parameter_bindings=[
            ("$Package::BatchId", 0, "LONG"),
            ("$Package::ScoringWindowDays", 1, "LONG"),
            ("$Package::MinimumOrdersForScore", 2, "LONG"),
        ],
        result_bindings=[("0", "User::RowsInserted"), ("1", "User::RowsRead")],
        timeout=3600,
    ))
    counts = pkg.add(log_row_count("Aggregate.Supplier Performance"))
    done = pkg.add(log_package_success())

    pkg.chain(start, refresh, counts, done)
    return pkg


# ---------------------------------------------------------------------------
# PRC_Load_ContractCompliance
# ---------------------------------------------------------------------------


def build_prc_load_contractcompliance():
    pkg = new_package(
        "PRC_Load_ContractCompliance",
        "Detects off-contract spend and contract leakage. Every purchase line is tested against "
        "the contract that should have covered it: no contract at all, a contract that had expired "
        "on the order date, a price above the contracted price, or an order placed with a "
        "non-preferred supplier while a preferred contract existed for the same category.",
        source_system="ORAERP",
        connections=(CONN_DW,),
        extra_variables=[("LeakageAmount", 0, "decimal"), ("ExpiredContractCount", 0, "int")],
    )
    pkg.add_parameter("ComplianceWindowDays", 30, dtype="int",
                      description="Rolling window of orders assessed for compliance.")
    pkg.add_parameter("PriceLeakageTolerance", 2, dtype="int",
                      description="Percent above contract price treated as compliant rounding.")

    start = pkg.add(log_package_start(pkg))
    clear = pkg.add(truncate("work.ContractCompliance"))
    evaluate = pkg.add(ExecuteSql(
        "Evaluate Contract Compliance",
        CONN_STAGING,
        "INSERT INTO work.ContractCompliance\n"
        "    (PurchaseOrderNumber, LineNumber, SupplierId, CategoryCode, OrderDate, OrderedAmount,\n"
        "     ContractNumber, ContractPricePerOuter, ComplianceStatusCode, LeakageAmount)\n"
        "SELECT  pol.PurchaseOrderNumber\n"
        ",       pol.LineNumber\n"
        ",       poh.SupplierId\n"
        ",       pol.CategoryCode\n"
        ",       poh.OrderDate\n"
        ",       pol.OrderedOuters * pol.ExpectedUnitPricePerOuter\n"
        ",       vc.ContractNumber\n"
        ",       vc.ContractPricePerOuter\n"
        ",       CASE\n"
        "            WHEN vc.ContractNumber IS NULL\n"
        "                 AND EXISTS (SELECT 1 FROM stg.VendorContract AS alt\n"
        "                             WHERE alt.CategoryCode = pol.CategoryCode\n"
        "                               AND alt.IsPreferred = 1\n"
        "                               AND poh.OrderDate BETWEEN alt.ContractStartDate\n"
        "                                   AND ISNULL(alt.ContractEndDate, '9999-12-31'))\n"
        "                THEN N'NON_PREFERRED'\n"
        "            WHEN vc.ContractNumber IS NULL THEN N'NO_CONTRACT'\n"
        "            WHEN poh.OrderDate > ISNULL(vc.ContractEndDate, '9999-12-31')\n"
        "                THEN N'EXPIRED_CONTRACT'\n"
        "            WHEN pol.ExpectedUnitPricePerOuter >\n"
        "                 vc.ContractPricePerOuter * (1 + (? / 100.0))\n"
        "                THEN N'PRICE_LEAKAGE'\n"
        "            ELSE N'COMPLIANT'\n"
        "        END\n"
        ",       CASE WHEN vc.ContractPricePerOuter IS NULL THEN 0\n"
        "             ELSE CASE WHEN pol.ExpectedUnitPricePerOuter > vc.ContractPricePerOuter\n"
        "                       THEN (pol.ExpectedUnitPricePerOuter - vc.ContractPricePerOuter)\n"
        "                            * pol.OrderedOuters\n"
        "                       ELSE 0 END\n"
        "        END\n"
        "FROM    stg.PurchaseOrderLine AS pol\n"
        "INNER JOIN stg.PurchaseOrderHeader AS poh\n"
        "        ON  poh.PurchaseOrderNumber = pol.PurchaseOrderNumber\n"
        "LEFT OUTER JOIN stg.VendorContract AS vc\n"
        "        ON  vc.SupplierId = poh.SupplierId\n"
        "        AND vc.CategoryCode = pol.CategoryCode\n"
        "WHERE   poh.OrderDate >= DATEADD(DAY, -?, CAST(SYSDATETIME() AS date));",
        parameter_bindings=[
            ("$Package::PriceLeakageTolerance", 0, "LONG"),
            ("$Package::ComplianceWindowDays", 1, "LONG"),
        ],
    ))
    leakage = pkg.add(ExecuteSql(
        "Measure Leakage",
        CONN_STAGING,
        "SELECT ISNULL(SUM(LeakageAmount), 0) AS Leakage, "
        "       SUM(CASE WHEN ComplianceStatusCode = N'EXPIRED_CONTRACT' THEN 1 ELSE 0 END) "
        "           AS ExpiredContracts "
        "FROM work.ContractCompliance;",
        result_type="ResultSetType_SingleRow",
        result_bindings=[("0", "User::LeakageAmount"), ("1", "User::ExpiredContractCount")],
    ))
    publish = pkg.add(ExecuteSql(
        "Publish Compliance To Scorecard",
        CONN_DW,
        "UPDATE sp\n"
        "SET    sp.[Off Contract Spend Amount] = c.OffContractAmount\n"
        ",      sp.[Leakage Amount] = c.LeakageAmount\n"
        ",      sp.[Compliance Percent] = CASE WHEN c.TotalAmount = 0 THEN 100\n"
        "            ELSE (c.TotalAmount - c.OffContractAmount) * 100 / c.TotalAmount END\n"
        "FROM   Aggregate.[Supplier Performance] AS sp\n"
        "INNER JOIN (SELECT SupplierId,\n"
        "                   SUM(OrderedAmount) AS TotalAmount,\n"
        "                   SUM(CASE WHEN ComplianceStatusCode <> N'COMPLIANT'\n"
        "                            THEN OrderedAmount ELSE 0 END) AS OffContractAmount,\n"
        "                   SUM(LeakageAmount) AS LeakageAmount\n"
        "            FROM   work.ContractCompliance\n"
        "            GROUP BY SupplierId) AS c\n"
        "        ON c.SupplierId = sp.[WWI Supplier ID];",
    ))
    raise_rows = pkg.add(ExecuteSql(
        "Raise Non Compliant Lines",
        CONN_STAGING,
        "INSERT INTO etl.RejectedRecord "
        "    (BatchId, ObjectName, RejectStage, RejectReasonCode, RejectReason, "
        "     BusinessKey, LoggedAtUtc, IsReprocessed) "
        "SELECT ?, N'stg.VendorContract', N'Fact', ComplianceStatusCode, "
        "       N'Purchase line failed contract compliance', "
        "       CONCAT(PurchaseOrderNumber, N'|', CAST(LineNumber AS nvarchar(10))), "
        "       SYSUTCDATETIME(), 0 "
        "FROM   work.ContractCompliance WHERE ComplianceStatusCode <> N'COMPLIANT';",
        parameter_bindings=[("$Package::BatchId", 0, "LONG")],
    ))
    counts = pkg.add(log_row_count("Aggregate.Supplier Performance"))
    done = pkg.add(log_package_success())

    pkg.link(start, clear)
    pkg.link(clear, evaluate)
    pkg.link(evaluate, leakage)
    pkg.link(leakage, publish)
    pkg.link(publish, raise_rows, expression="@[User::LeakageAmount] > 0")
    pkg.link(publish, counts, expression="@[User::LeakageAmount] == 0")
    pkg.link(raise_rows, counts)
    pkg.link(counts, done)
    return pkg


# ---------------------------------------------------------------------------
# PRC_Export_SupplierStatement
# ---------------------------------------------------------------------------


def build_prc_export_supplierstatement():
    pkg = new_package(
        "PRC_Export_SupplierStatement",
        "Produces the monthly supplier statement extract from the supplier transaction fact: "
        "opening balance, invoices, credits, payments and closing balance per supplier. Suppliers "
        "on self-billing terms are excluded, and EU suppliers receive a VAT summary block that the "
        "NA and APAC statements do not carry.",
        source_system="ORAERP",
        connections=(CONN_DW, CONN_FILES),
        extra_variables=[("StatementCount", 0, "int"), ("StatementFileName", "supplier_statement.csv", "string")],
    )
    pkg.add_parameter("StatementPeriod", "1900-01", dtype="string",
                      description="Statement period, YYYY-MM.")
    pkg.add_parameter("ExcludeSelfBilling", "True", dtype="bool",
                      description="Self-billing suppliers do not receive a statement.")

    start = pkg.add(log_package_start(pkg))
    clear = pkg.add(truncate("work.SupplierStatementLine"))
    build = pkg.add(ExecuteSql(
        "Build Statement Lines",
        CONN_DW,
        "INSERT INTO work.SupplierStatementLine\n"
        "    (SupplierId, SupplierName, RegionCode, StatementPeriod, TransactionTypeCode,\n"
        "     TransactionDate, TransactionReference, TransactionAmount, CurrencyCode, VatAmount)\n"
        "SELECT  s.[WWI Supplier ID]\n"
        ",       s.[Supplier Name]\n"
        ",       s.[Region Code]\n"
        ",       ?\n"
        ",       t.[Transaction Type Code]\n"
        ",       t.[Transaction Date]\n"
        ",       t.[Transaction Reference]\n"
        ",       t.[Transaction Amount]\n"
        ",       t.[Currency Code]\n"
        ",       CASE WHEN s.[Region Code] = N'EU' THEN t.[Tax Amount] ELSE NULL END\n"
        "FROM    Fact.[Supplier Transaction] AS t\n"
        "INNER JOIN Dimension.Supplier AS s ON s.[Supplier Key] = t.[Supplier Key]\n"
        "WHERE   CONVERT(char(7), t.[Transaction Date], 126) = ?\n"
        "AND     (? = 0 OR ISNULL(s.[Is Self Billing], 0) = 0);",
        parameter_bindings=[
            ("$Package::StatementPeriod", 0, "NVARCHAR"),
            ("$Package::StatementPeriod", 1, "NVARCHAR"),
            ("$Package::ExcludeSelfBilling", 2, "BYTE"),
        ],
    ))
    balances = pkg.add(ExecuteSql(
        "Compute Statement Balances",
        CONN_STAGING,
        "UPDATE l\n"
        "SET    l.RunningBalance = b.RunningBalance\n"
        "FROM   work.SupplierStatementLine AS l\n"
        "INNER JOIN (SELECT SupplierStatementLineId,\n"
        "                   SUM(TransactionAmount) OVER (PARTITION BY SupplierId\n"
        "                                                ORDER BY TransactionDate,\n"
        "                                                         SupplierStatementLineId\n"
        "                                                ROWS UNBOUNDED PRECEDING) AS RunningBalance\n"
        "            FROM   work.SupplierStatementLine) AS b\n"
        "        ON b.SupplierStatementLineId = l.SupplierStatementLineId;",
    ))
    name_file = pkg.add(Expression(
        "Build Statement File Name",
        '@[User::StatementFileName] = "supplier_statement_" + '
        '@[$Package::StatementPeriod] + ".csv"',
    ))

    columns = [
        int_col("SupplierId"), str_col("SupplierName", 100), str_col("RegionCode", 4),
        str_col("StatementPeriod", 7), str_col("TransactionTypeCode", 10),
        date_col("TransactionDate"), str_col("TransactionReference", 30),
        money_col("TransactionAmount"), str_col("CurrencyCode", 3), money_col("VatAmount"),
        money_col("RunningBalance"),
    ]
    flow = DataFlow("Write Supplier Statement")
    flow.oledb_source(
        "work SupplierStatementLine", CONN_STAGING,
        "SELECT SupplierId, SupplierName, RegionCode, StatementPeriod, TransactionTypeCode, "
        "TransactionDate, TransactionReference, TransactionAmount, CurrencyCode, VatAmount, "
        "RunningBalance FROM work.SupplierStatementLine "
        "ORDER BY SupplierId, TransactionDate;", columns, timeout=900)
    flow.derived_column("Format Statement Row", [
        ("StatementLineText",
         'RIGHT("0000000000" + (DT_WSTR,10)SupplierId, 10) + '
         '(DT_WSTR,10)TransactionTypeCode + (DT_WSTR,30)TransactionReference',
         str_col("StatementLineText", 60)),
        ("IncludesVatBlock", 'RegionCode == "EU" ? (DT_BOOL)1 : (DT_BOOL)0', bool_col("IncludesVatBlock")),
    ])
    flow.row_count("Count Statement Rows", "User::RowsRead")
    flow.oledb_destination("work SupplierStatementArchive", CONN_STAGING,
                           "[work].[SupplierStatementArchive]", batch_size=20000)
    export = pkg.add(DataFlowTask(flow))

    count_statements = pkg.add(ExecuteSql(
        "Count Statements",
        CONN_STAGING,
        "SELECT COUNT(DISTINCT SupplierId) AS Statements FROM work.SupplierStatementLine;",
        result_type="ResultSetType_SingleRow",
        result_bindings=[("0", "User::StatementCount")],
    ))
    counts = pkg.add(log_row_count("file:supplier_statement.csv"))
    done = pkg.add(log_package_success())

    pkg.link(start, clear)
    pkg.link(clear, build)
    pkg.link(build, balances)
    pkg.link(balances, name_file)
    pkg.link(name_file, export)
    pkg.link(export, count_statements)
    pkg.link(count_statements, counts)
    pkg.link(counts, done)
    return pkg


BUILDERS = [
    build_prc_load_purchasespend,
    build_prc_load_receiptmatching,
    build_prc_load_supplierscorecard,
    build_prc_load_contractcompliance,
    build_prc_export_supplierstatement,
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
