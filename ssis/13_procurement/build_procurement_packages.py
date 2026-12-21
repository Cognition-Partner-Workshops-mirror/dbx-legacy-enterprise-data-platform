"""Emit the WWI_Procurement domain packages (ssis/13_procurement).

The procurement mart enriches purchase spend with contract links and refreshes
supplier scorecards from purchase and receipt facts.

Run:  python3 ssis/13_procurement/build_procurement_packages.py
"""

from __future__ import annotations

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(REPO_ROOT, "tools", "ssisgen"))

import project  # noqa: E402
from patterns import (CONN_DW, CONN_STAGING, log_package_start,  # noqa: E402
                      log_package_success, log_row_count, new_package)
from ssisgen import ExecuteSql  # noqa: E402

PROJECT_NAME = "WWI_Procurement"
CONNECTIONS = ["WWI_Staging_DB", "WWI_DW_Destination_DB", "WWI_Archive_Files", "WWI_Quarantine_Files"]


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


BUILDERS = [
    build_prc_load_purchasespend,
    build_prc_load_supplierscorecard,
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
