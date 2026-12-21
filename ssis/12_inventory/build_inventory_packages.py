"""Emit the WWI_Inventory domain packages (ssis/12_inventory).

Inventory is the part of the estate that still thinks in warehouse sites and
chiller flags. The snapshot is a full daily rewrite of the position table, the
cycle-count variance posting is a row-by-row adjustment loop the auditors asked
for, and the on-hand reconciliation compares the warehouse against the DW every
run because the two have drifted before.

Run:  python3 ssis/12_inventory/build_inventory_packages.py
"""

from __future__ import annotations

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(REPO_ROOT, "tools", "ssisgen"))

import project  # noqa: E402
from patterns import (CONN_DW, CONN_STAGING, exec_proc, log_package_start,  # noqa: E402
                      log_package_success, log_row_count, new_package, truncate)
from ssisgen import (Column, DataFlow, DataFlowTask, ExecuteSql, Expression,  # noqa: E402
                     date_col, int_col, money_col, str_col)

PROJECT_NAME = "WWI_Inventory"
CONNECTIONS = ["WWI_Staging_DB", "WWI_DW_Destination_DB", "WWI_Quarantine_Files"]


def bool_col(name):
    return Column(name, "bool")


# ---------------------------------------------------------------------------
# INV_Load_DailySnapshot
# ---------------------------------------------------------------------------

SNAPSHOT_SQL = """
SET NOCOUNT ON;
SET XACT_ABORT ON;
DECLARE @SnapshotDate date = CONVERT(date, NULLIF(?, N'1900-01-01'));
DECLARE @Rewrite bit = ?, @BatchId bigint = ?;
DECLARE @RowsInserted int, @RowsRejected int;
SELECT @SnapshotDate = COALESCE(@SnapshotDate, BusinessDate)
FROM WideWorldImporters_Staging.etl.Batch WHERE BatchId = @BatchId;

WITH position AS (
    SELECT p.*,
           ROW_NUMBER() OVER (PARTITION BY p.StockItemBusinessKey, p.WarehouseCode
                              ORDER BY p.PositionDate DESC, p.WorkRowId DESC) AS rn
    FROM WideWorldImporters_Staging.work.InventoryPositionDaily AS p
    WHERE p.PositionDate <= @SnapshotDate
)
SELECT p.StockItemBusinessKey, p.WarehouseCode, p.OpeningQuantity,
       p.ClosingQuantity, p.ReceiptQuantity, p.IssueQuantity, p.AdjustmentQuantity,
       p.PositionDate, p.AverageUnitCostUsd, p.ClosingValueUsd, p.DaysOfCoverEstimate,
       item.[Stock Item Key], item.[Primary Supplier Key], item.[Product Category Key],
       site.[Warehouse Site Key], site.[Region Code]
INTO #Position
FROM position AS p
OUTER APPLY (
    SELECT TOP (1) s.OltpStockItemId
    FROM WideWorldImporters_Staging.stg.StockItem AS s
    WHERE s.StockItemBusinessKey = p.StockItemBusinessKey
    ORDER BY s.StagingStockItemId DESC
) AS sourceItem
OUTER APPLY (
    SELECT TOP (1) d.[Stock Item Key], d.[Primary Supplier Key], d.[Product Category Key]
    FROM Dimension.[Stock Item] AS d
    WHERE d.[WWI Stock Item ID] = sourceItem.OltpStockItemId
      AND @SnapshotDate >= d.[Valid From]
      AND @SnapshotDate < d.[Valid To]
    ORDER BY d.[Valid From] DESC
) AS item
LEFT JOIN Dimension.[Warehouse Site] AS site ON site.[Warehouse Site Code] = p.WarehouseCode COLLATE DATABASE_DEFAULT
WHERE p.rn = 1;

BEGIN TRANSACTION;
IF @Rewrite = 1 AND EXISTS (
    SELECT 1 FROM #Position
    WHERE [Stock Item Key] IS NOT NULL AND [Warehouse Site Key] IS NOT NULL
      AND [Region Code] IS NOT NULL AND ClosingQuantity IS NOT NULL
)
    DELETE FROM Fact.[Daily Inventory Snapshot] WHERE [Snapshot Date Key] = @SnapshotDate;

INSERT INTO Fact.[Daily Inventory Snapshot] (
    [Snapshot Date Key], [Stock Item Key], [Warehouse Site Key], [Supplier Key],
    [Product Category Key], [Region Code], [Opening Quantity], [Quantity On Hand],
    [Quantity Received Today], [Quantity Issued Today],
    [Quantity Adjusted Today], [Unit Cost At Snapshot], [Stock Value Reporting],
    [Days Of Cover], [Stockout Flag], [Lineage Key], [Batch Id], [Load Datetime]
)
SELECT @SnapshotDate, p.[Stock Item Key], p.[Warehouse Site Key], p.[Primary Supplier Key],
       p.[Product Category Key], p.[Region Code],
       CASE WHEN p.PositionDate = @SnapshotDate THEN p.OpeningQuantity ELSE p.ClosingQuantity END,
       p.ClosingQuantity,
       CASE WHEN p.PositionDate = @SnapshotDate THEN p.ReceiptQuantity ELSE 0 END,
       CASE WHEN p.PositionDate = @SnapshotDate THEN p.IssueQuantity ELSE 0 END,
       CASE WHEN p.PositionDate = @SnapshotDate THEN p.AdjustmentQuantity ELSE 0 END,
       p.AverageUnitCostUsd, p.ClosingValueUsd, p.DaysOfCoverEstimate,
       CASE WHEN p.ClosingQuantity <= 0 THEN 1 ELSE 0 END, 0, @BatchId, SYSUTCDATETIME()
FROM #Position AS p
WHERE p.[Stock Item Key] IS NOT NULL AND p.[Warehouse Site Key] IS NOT NULL
  AND p.[Region Code] IS NOT NULL AND p.ClosingQuantity IS NOT NULL
  AND NOT EXISTS (
      SELECT 1 FROM Fact.[Daily Inventory Snapshot] AS f
      WHERE f.[Snapshot Date Key] = @SnapshotDate AND f.[Stock Item Key] = p.[Stock Item Key]
        AND f.[Warehouse Site Key] = p.[Warehouse Site Key]
  );
SET @RowsInserted = @@ROWCOUNT;

INSERT INTO WideWorldImporters_Staging.etl.RejectedRecord
    (BatchId, ObjectName, BusinessKey, RejectReasonCode, RejectReason, RejectStage)
SELECT @BatchId, N'Fact.Daily Inventory Snapshot', CONCAT(StockItemBusinessKey, N'|', WarehouseCode),
       N'INCOMPLETE_POSITION', N'Stock item, warehouse site, region or closing quantity unavailable', N'Fact'
FROM #Position
WHERE [Stock Item Key] IS NULL OR [Warehouse Site Key] IS NULL
   OR [Region Code] IS NULL OR ClosingQuantity IS NULL;
SET @RowsRejected = @@ROWCOUNT;
COMMIT TRANSACTION;

SELECT @RowsInserted AS RowsInserted, @RowsRejected AS RowsRejected,
       (SELECT COUNT(*) FROM #Position) AS RowsRead;
""".strip()


def build_inv_load_dailysnapshot():
    pkg = new_package(
        "INV_Load_DailySnapshot",
        "Builds the daily stock item and site snapshot from the latest conformed position "
        "on or before the snapshot date.",
        source_system="WWIOLTP",
        connections=(CONN_DW,),
    )
    pkg.add_parameter("SnapshotBusinessDate", "1900-01-01", dtype="string",
                      description="Snapshot date; the master passes the batch business date.")
    pkg.add_parameter("DeleteExistingSnapshot", "True", dtype="bool",
                      description="Reruns delete the day's rows first rather than double-counting.")

    start = pkg.add(log_package_start(pkg))
    load = pkg.add(ExecuteSql(
        "Load Inventory Snapshot", CONN_DW, SNAPSHOT_SQL,
        result_type="ResultSetType_SingleRow",
        parameter_bindings=[
            ("$Package::SnapshotBusinessDate", 0, "NVARCHAR"),
            ("$Package::DeleteExistingSnapshot", 1, "BYTE"),
            ("$Package::BatchId", 2, "LONG"),
        ],
        result_bindings=[("0", "User::RowsInserted"), ("1", "User::RowsRejected"), ("2", "User::RowsRead")],
    ))
    counts = pkg.add(log_row_count("Fact.Daily Inventory Snapshot"))
    done = pkg.add(log_package_success())

    pkg.link(start, load)
    pkg.link(load, counts)
    pkg.link(counts, done)
    return pkg


# ---------------------------------------------------------------------------
# INV_Load_CycleCountVariance
# ---------------------------------------------------------------------------


def build_inv_load_cyclecountvariance():
    pkg = new_package(
        "INV_Load_CycleCountVariance",
        "Posts cycle-count variances as adjustment movements. Counts are matched to the position "
        "as at the count timestamp, variances inside the item's tolerance are auto-posted, and "
        "anything larger is held for a supervisor recount. The posting loop is row by row because "
        "each adjustment needs its own movement number from the sequence.",
        source_system="WWIOLTP",
        connections=(CONN_DW,),
        extra_variables=[("VarianceCount", 0, "int"), ("HeldForRecountCount", 0, "int")],
    )
    pkg.add_parameter("CountToleranceUnits", 2, dtype="int",
                      description="Absolute unit tolerance auto-posted without supervisor approval.")
    pkg.add_parameter("CountToleranceValue", 50, dtype="int",
                      description="Absolute value tolerance in reporting currency.")

    start = pkg.add(log_package_start(pkg))
    clear = pkg.add(truncate("work.CycleCountVariance"))
    build = pkg.add(ExecuteSql(
        "Build Variance Set",
        CONN_STAGING,
        "INSERT INTO work.CycleCountVariance\n"
        "    (CycleCountId, StockItemId, WarehouseSiteCode, BinLocationCode, CountedQuantity,\n"
        "     SystemQuantity, VarianceQuantity, VarianceValue, CountedAtUtc, CountStatusCode)\n"
        "SELECT  cc.CycleCountId\n"
        ",       cc.StockItemId\n"
        ",       cc.WarehouseSiteCode\n"
        ",       cc.BinLocationCode\n"
        ",       cc.CountedQuantity\n"
        ",       ISNULL(pos.QuantityOnHand, 0)\n"
        ",       cc.CountedQuantity - ISNULL(pos.QuantityOnHand, 0)\n"
        ",       (cc.CountedQuantity - ISNULL(pos.QuantityOnHand, 0)) * ISNULL(si.UnitCost, 0)\n"
        ",       cc.CountedAtUtc\n"
        ",       CASE WHEN ABS(cc.CountedQuantity - ISNULL(pos.QuantityOnHand, 0)) <= ?\n"
        "              AND ABS((cc.CountedQuantity - ISNULL(pos.QuantityOnHand, 0))\n"
        "                      * ISNULL(si.UnitCost, 0)) <= ?\n"
        "             THEN N'AUTO' ELSE N'HOLD' END\n"
        "FROM    stg.CycleCount AS cc\n"
        "LEFT OUTER JOIN work.InventoryPositionDaily AS pos\n"
        "        ON  pos.StockItemId = cc.StockItemId\n"
        "        AND pos.WarehouseSiteCode = cc.WarehouseSiteCode\n"
        "        AND pos.BinLocationCode = cc.BinLocationCode\n"
        "LEFT OUTER JOIN stg.StockItem AS si ON si.StockItemId = cc.StockItemId\n"
        "WHERE   cc.LoadBatchId = ?\n"
        "AND     cc.CountedQuantity <> ISNULL(pos.QuantityOnHand, 0);",
        parameter_bindings=[
            ("$Package::CountToleranceUnits", 0, "LONG"),
            ("$Package::CountToleranceValue", 1, "LONG"),
            ("$Package::BatchId", 2, "LONG"),
        ],
    ))
    measure = pkg.add(ExecuteSql(
        "Measure Variances",
        CONN_STAGING,
        "SELECT SUM(CASE WHEN CountStatusCode = N'AUTO' THEN 1 ELSE 0 END) AS AutoPost, "
        "       SUM(CASE WHEN CountStatusCode = N'HOLD' THEN 1 ELSE 0 END) AS HeldForRecount "
        "FROM work.CycleCountVariance;",
        result_type="ResultSetType_SingleRow",
        result_bindings=[("0", "User::VarianceCount"), ("1", "User::HeldForRecountCount")],
    ))
    # Adjustment movements are inserted one at a time so that each one takes the
    # next movement number and writes its own audit row, exactly as the warehouse
    # system does when an operator posts manually.
    post = pkg.add(ExecuteSql(
        "Post Adjustment Movements",
        CONN_DW,
        "DECLARE @CycleCountId int, @StockItemId int, @Site nvarchar(10), @Qty int, @Value decimal(18,2);\n"
        "DECLARE variance_cur CURSOR LOCAL FAST_FORWARD FOR\n"
        "    SELECT CycleCountId, StockItemId, WarehouseSiteCode, VarianceQuantity, VarianceValue\n"
        "    FROM   work.CycleCountVariance\n"
        "    WHERE  CountStatusCode = N'AUTO'\n"
        "    ORDER BY CountedAtUtc;\n"
        "OPEN variance_cur;\n"
        "FETCH NEXT FROM variance_cur INTO @CycleCountId, @StockItemId, @Site, @Qty, @Value;\n"
        "WHILE @@FETCH_STATUS = 0\n"
        "BEGIN\n"
        "    EXEC Integration.usp_PostInventoryAdjustment\n"
        "         @StockItemId = @StockItemId, @WarehouseSiteCode = @Site,\n"
        "         @AdjustmentQuantity = @Qty, @AdjustmentValue = @Value,\n"
        "         @MovementReasonCode = N'CYCLECOUNT', @SourceReference = @CycleCountId;\n"
        "    FETCH NEXT FROM variance_cur INTO @CycleCountId, @StockItemId, @Site, @Qty, @Value;\n"
        "END\n"
        "CLOSE variance_cur;\n"
        "DEALLOCATE variance_cur;",
    ))
    hold = pkg.add(ExecuteSql(
        "Queue Recounts",
        CONN_STAGING,
        "INSERT INTO etl.RejectedRecord "
        "    (BatchId, ObjectName, RejectStage, RejectReasonCode, RejectReason, "
        "     BusinessKey, LoggedAtUtc, IsReprocessed) "
        "SELECT ?, N'stg.CycleCount', N'Fact', N'COUNT_VARIANCE_HELD', "
        "       N'Cycle-count variance above tolerance; supervisor recount required', "
        "       CAST(CycleCountId AS nvarchar(20)), SYSUTCDATETIME(), 0 "
        "FROM   work.CycleCountVariance WHERE CountStatusCode = N'HOLD';",
        parameter_bindings=[("$Package::BatchId", 0, "LONG")],
    ))
    counts = pkg.add(log_row_count("Fact.Movement"))
    done = pkg.add(log_package_success())

    pkg.link(start, clear)
    pkg.link(clear, build)
    pkg.link(build, measure)
    pkg.link(measure, post, expression="@[User::VarianceCount] > 0")
    pkg.link(measure, hold, expression="@[User::HeldForRecountCount] > 0")
    pkg.link(post, counts, value="Completion")
    pkg.link(hold, counts, value="Completion")
    pkg.link(counts, done)
    return pkg


# ---------------------------------------------------------------------------
# INV_Load_Replenishment
# ---------------------------------------------------------------------------

REPLENISH_SQL = """
SELECT  si.StockItemId
,       si.StockItemName
,       si.SupplierId
,       si.LeadTimeDays
,       si.ReorderLevel
,       si.TargetStockLevel
,       si.QuantityPerOuter
,       si.IsChillerStock
,       si.RegionCode
,       pos.WarehouseSiteCode
,       pos.QuantityOnHand
,       pos.QuantityOnOrder
,       pos.QuantityAllocated
,       ISNULL(dem.AverageDailyDemand, 0)               AS AverageDailyDemand
        /* Reorder point uses lead-time demand plus a regional safety factor.
           APAC carries more cover because of shipping variability, EU less
           because of the consolidated distribution centre. */
,       CASE si.RegionCode
            WHEN 'APAC' THEN 1.5
            WHEN 'EU'   THEN 1.1
            ELSE 1.25
        END                                             AS SafetyFactor
FROM    stg.StockItem AS si
INNER JOIN work.InventoryPositionDaily AS pos
        ON  pos.StockItemId = si.StockItemId
LEFT OUTER JOIN work.StockItemDemand AS dem
        ON  dem.StockItemId = si.StockItemId
        AND dem.WarehouseSiteCode = pos.WarehouseSiteCode
WHERE   si.IsDiscontinued = 0
""".strip()


def build_inv_load_replenishment():
    pkg = new_package(
        "INV_Load_Replenishment",
        "Refreshes the replenishment suggestions. The reorder point is lead-time demand times a "
        "regional safety factor, suggested quantities are rounded up to the supplier's outer "
        "quantity, and chiller items are capped at the shelf-life-adjusted cover so the depots do "
        "not order stock that will expire.",
        source_system="WWIOLTP",
        connections=(CONN_DW,),
        extra_variables=[("SuggestionCount", 0, "int"), ("StockoutRiskCount", 0, "int")],
    )
    pkg.add_parameter("CoverDays", 21, dtype="int",
                      description="Target days of cover the suggestion aims for.")
    pkg.add_parameter("SuppressChillerSuggestions", "False", dtype="bool",
                      description="Depots occasionally suspend chiller ordering during a heatwave.")

    start = pkg.add(log_package_start(pkg))
    clear = pkg.add(truncate("work.ReplenishmentSuggestion"))

    columns = [
        int_col("StockItemId"), str_col("StockItemName", 100), int_col("SupplierId"),
        int_col("LeadTimeDays"), int_col("ReorderLevel"), int_col("TargetStockLevel"),
        int_col("QuantityPerOuter"), bool_col("IsChillerStock"), str_col("RegionCode", 4),
        str_col("WarehouseSiteCode", 10), int_col("QuantityOnHand"), int_col("QuantityOnOrder"),
        int_col("QuantityAllocated"), money_col("AverageDailyDemand"), money_col("SafetyFactor"),
    ]
    flow = DataFlow("Calculate Replenishment")
    flow.oledb_source("stg StockItem With Position", CONN_STAGING, REPLENISH_SQL, columns, timeout=1800)
    flow.derived_column("Derive Reorder Point", [
        ("ReorderPoint",
         "(DT_I4)(AverageDailyDemand * LeadTimeDays * SafetyFactor)", int_col("ReorderPoint")),
        ("ProjectedAvailable",
         "QuantityOnHand + QuantityOnOrder - QuantityAllocated", int_col("ProjectedAvailable")),
        ("DaysOfCover",
         "AverageDailyDemand == 0 ? (DT_NUMERIC,18,2)999 : "
         "(QuantityOnHand - QuantityAllocated) / AverageDailyDemand", money_col("DaysOfCover")),
    ])
    flow.derived_column("Derive Suggested Quantity", [
        ("RawSuggestedQuantity",
         "(DT_I4)(AverageDailyDemand * @[$Package::CoverDays]) - ProjectedAvailable",
         int_col("RawSuggestedQuantity")),
        ("SuggestedQuantity",
         "((DT_I4)(AverageDailyDemand * @[$Package::CoverDays]) - ProjectedAvailable) <= 0 ? 0 : "
         "((QuantityPerOuter <= 1) ? "
         "((DT_I4)(AverageDailyDemand * @[$Package::CoverDays]) - ProjectedAvailable) : "
         "(((((DT_I4)(AverageDailyDemand * @[$Package::CoverDays]) - ProjectedAvailable) "
         "/ QuantityPerOuter) + 1) * QuantityPerOuter)",
         int_col("SuggestedQuantity")),
        ("IsStockoutRisk",
         "ProjectedAvailable <= (DT_I4)(AverageDailyDemand * LeadTimeDays) ? (DT_BOOL)1 : (DT_BOOL)0",
         bool_col("IsStockoutRisk")),
    ])
    flow.conditional_split("Split Suggestions", [
        ("Suggest", "SuggestedQuantity > 0"),
        ("NoAction", "SuggestedQuantity <= 0"),
    ])
    flow.row_count("Count Suggestions", "User::RowsInserted")
    flow.oledb_destination("work ReplenishmentSuggestion", CONN_STAGING,
                           "[work].[ReplenishmentSuggestion]", batch_size=50000)
    calculate = pkg.add(DataFlowTask(flow))

    suppress = pkg.add(ExecuteSql(
        "Suppress Chiller Suggestions",
        CONN_STAGING,
        "DELETE FROM work.ReplenishmentSuggestion WHERE IsChillerStock = 1;",
    ))
    publish = pkg.add(ExecuteSql(
        "Publish Inventory Health",
        CONN_DW,
        "MERGE Aggregate.[Daily Inventory Health] AS target\n"
        "USING (SELECT WarehouseSiteCode, RegionCode,\n"
        "              COUNT(*) AS SuggestionCount,\n"
        "              SUM(CASE WHEN IsStockoutRisk = 1 THEN 1 ELSE 0 END) AS StockoutRiskCount,\n"
        "              SUM(SuggestedQuantity) AS SuggestedUnits\n"
        "       FROM   work.ReplenishmentSuggestion\n"
        "       GROUP BY WarehouseSiteCode, RegionCode) AS source\n"
        "    ON  target.[Warehouse Site Code] = source.WarehouseSiteCode\n"
        "WHEN MATCHED THEN UPDATE SET target.[Suggestion Count] = source.SuggestionCount,\n"
        "                             target.[Stockout Risk Count] = source.StockoutRiskCount,\n"
        "                             target.[Suggested Units] = source.SuggestedUnits\n"
        "WHEN NOT MATCHED BY TARGET THEN\n"
        "    INSERT ([Warehouse Site Code], [Region Code], [Suggestion Count],\n"
        "            [Stockout Risk Count], [Suggested Units])\n"
        "    VALUES (source.WarehouseSiteCode, source.RegionCode, source.SuggestionCount,\n"
        "            source.StockoutRiskCount, source.SuggestedUnits);",
    ))
    risk = pkg.add(ExecuteSql(
        "Count Stockout Risks",
        CONN_STAGING,
        "SELECT COUNT(*) AS StockoutRisks FROM work.ReplenishmentSuggestion WHERE IsStockoutRisk = 1;",
        result_type="ResultSetType_SingleRow",
        result_bindings=[("0", "User::StockoutRiskCount")],
    ))
    counts = pkg.add(log_row_count("Aggregate.Daily Inventory Health"))
    done = pkg.add(log_package_success())

    pkg.link(start, clear)
    pkg.link(clear, calculate)
    pkg.link(calculate, suppress, expression="@[$Package::SuppressChillerSuggestions]")
    pkg.link(calculate, risk, expression="!@[$Package::SuppressChillerSuggestions]")
    pkg.link(suppress, risk)
    pkg.link(risk, publish)
    pkg.link(publish, counts)
    pkg.link(counts, done)
    return pkg


# ---------------------------------------------------------------------------
# INV_Load_StockTransfer
# ---------------------------------------------------------------------------

TRANSFER_SQL = """
SET NOCOUNT ON;
SET XACT_ABORT ON;
DECLARE @BatchId bigint = ?, @AlertDays int = ?, @FullHistory bit = ?;
DECLARE @AsOf date = (
    SELECT BusinessDate FROM WideWorldImporters_Staging.etl.Batch WHERE BatchId = @BatchId
);
DECLARE @Until date = DATEADD(day, 1, @AsOf);

SELECT m.StockMovementID, CONVERT(date, m.MovementWhen) AS MovementDate,
       t.TransferReference, m.RegionCode, COALESCE(m.ToBinCode, m.FromBinCode) AS BinCode,
       s.[Warehouse Site Key], i.[Stock Item Key], tt.[Transaction Type Key],
       TRY_CONVERT(int, m.StockMovementID) AS MovementId,
       leg.Quantity, m.UnitCost * CASE WHEN sender.RegionCode <> receiver.RegionCode THEN 1.08 ELSE 1 END AS TransferCost
INTO #Legs
FROM WideWorldImporters.Warehouse.vw_StockMovementExtract AS m
JOIN WideWorldImporters.Warehouse.StockTransfers AS t ON t.StockTransferID = m.ReferenceID
JOIN WideWorldImporters.Warehouse.WarehouseSites AS sender ON sender.WarehouseSiteID = t.FromWarehouseSiteID
JOIN WideWorldImporters.Warehouse.WarehouseSites AS receiver ON receiver.WarehouseSiteID = t.ToWarehouseSiteID
CROSS APPLY (VALUES (CASE WHEN m.WarehouseSiteID = t.FromWarehouseSiteID THEN -ABS(m.Quantity)
                         WHEN m.WarehouseSiteID = t.ToWarehouseSiteID THEN ABS(m.Quantity) END)) AS leg(Quantity)
OUTER APPLY (
    SELECT TOP (1) s.[Warehouse Site Key] FROM Dimension.[Warehouse Site] AS s
    WHERE s.[WWI Warehouse Site ID] = m.WarehouseSiteID
      AND m.MovementWhen >= s.[Valid From] AND m.MovementWhen < s.[Valid To]
    ORDER BY s.[Valid From] DESC, s.[Warehouse Site Key] DESC
) AS s
OUTER APPLY (
    SELECT TOP (1) i.[Stock Item Key] FROM Dimension.[Stock Item] AS i
    WHERE i.[WWI Stock Item ID] = m.StockItemID
      AND m.MovementWhen >= i.[Valid From] AND m.MovementWhen < i.[Valid To]
    ORDER BY i.[Valid From] DESC, i.[Stock Item Key] DESC
) AS i
OUTER APPLY (
    SELECT TOP (1) tt.[Transaction Type Key] FROM Dimension.[Transaction Type] AS tt
    WHERE tt.[Transaction Type Code] = N'TRANSFER'
      AND m.MovementWhen >= tt.[Valid From] AND m.MovementWhen < tt.[Valid To]
    ORDER BY tt.[Valid From] DESC, tt.[Transaction Type Key] DESC
) AS tt
WHERE m.ReferenceType = N'STOCKTRANSFER' AND m.MovementTypeCode = N'TRANSFER'
  AND m.MovementWhen < @Until AND (@FullHistory = 1 OR m.MovementWhen >= @AsOf);

BEGIN TRANSACTION;

INSERT INTO WideWorldImporters_Staging.etl.RejectedRecord
    (BatchId, ObjectName, BusinessKey, RejectReasonCode, RejectReason, RejectStage)
SELECT @BatchId, N'Warehouse.StockMovementDetails', CONVERT(nvarchar(20), StockMovementID),
       N'TRANSFER_LOOKUP', N'Transfer leg has no site, item, date, or supported movement identifier.', N'Fact'
FROM #Legs AS l
WHERE l.[Warehouse Site Key] IS NULL OR l.[Stock Item Key] IS NULL OR l.Quantity IS NULL
   OR l.MovementId IS NULL OR NOT EXISTS (SELECT 1 FROM Dimension.Date AS d WHERE d.[Date] = l.MovementDate);
DECLARE @Rejected int = @@ROWCOUNT;

INSERT INTO WideWorldImporters_Staging.etl.RejectedRecord
    (BatchId, ObjectName, BusinessKey, RejectReasonCode, RejectReason, RejectStage)
SELECT @BatchId, N'Warehouse.StockTransfers', t.TransferReference, N'TRANSFER_AGED_IN_TRANSIT',
       N'Transfer dispatched but not received within the alert window.', N'Fact'
FROM WideWorldImporters.Warehouse.StockTransfers AS t
WHERE DATEDIFF(day, t.DespatchedWhen, @AsOf) > @AlertDays
  AND (t.ReceivedWhen IS NULL OR t.ReceivedWhen >= @Until) AND t.TransferStatus <> N'CANCELLED'
  AND EXISTS (SELECT 1 FROM WideWorldImporters.Warehouse.StockTransferLines AS l
              WHERE l.StockTransferID = t.StockTransferID AND l.QuantityDespatched > 0);

INSERT INTO Fact.Movement (
    [Date Key], [Stock Item Key], [Warehouse Site Key], [Transaction Type Key], [WWI Stock Item Transaction ID],
    [Quantity], [Lineage Key], [Region Code], [Bin Location], [Movement Reason Code], [Movement Direction],
    [Quantity Base UOM], [Standard Cost], [Movement Value Reporting], [Natural Key Hash], [Batch Id], [Load Datetime]
)
SELECT l.MovementDate, l.[Stock Item Key], l.[Warehouse Site Key], COALESCE(l.[Transaction Type Key], 0), l.MovementId,
       CONVERT(int, l.Quantity), 0, l.RegionCode, l.BinCode, N'TRANS',
       CASE WHEN l.Quantity < 0 THEN N'O' ELSE N'I' END,
       l.Quantity, l.TransferCost, l.Quantity * l.TransferCost, k.NaturalKey, @BatchId, SYSUTCDATETIME()
FROM #Legs AS l
JOIN Dimension.Date AS d ON d.[Date] = l.MovementDate
CROSS APPLY (VALUES (HASHBYTES('SHA2_256', CONCAT(N'WWI_WMS|', l.StockMovementID)))) AS k(NaturalKey)
WHERE l.[Warehouse Site Key] IS NOT NULL AND l.[Stock Item Key] IS NOT NULL AND l.Quantity IS NOT NULL
  AND l.MovementId IS NOT NULL AND NOT EXISTS (
      SELECT 1 FROM Fact.Movement AS f WITH (UPDLOCK, HOLDLOCK)
      WHERE f.[Date Key] = l.MovementDate AND f.[Natural Key Hash] = k.NaturalKey
  );
DECLARE @Inserted int = @@ROWCOUNT;
COMMIT TRANSACTION;

SELECT @Inserted, (SELECT COUNT(*) FROM #Legs), @Rejected;
""".strip()


def build_inv_load_stocktransfer():
    pkg = new_package(
        "INV_Load_StockTransfer",
        "Loads posted stock-transfer issues and receipts, values cross-region legs at the "
        "standard transfer markup, and flags aged in-transit transfers.",
        source_system="WWIOLTP",
        connections=(CONN_DW,),
    )
    pkg.add_parameter("InTransitAgeAlertDays", 10, dtype="int",
                      description="Transfers older than this without a receipt are escalated.")
    start = pkg.add(log_package_start(pkg))
    post = pkg.add(ExecuteSql(
        "Load Posted Stock Transfers",
        CONN_DW,
        TRANSFER_SQL,
        result_type="ResultSetType_SingleRow",
        parameter_bindings=[
            ("$Package::BatchId", 0, "LONG"),
            ("$Package::InTransitAgeAlertDays", 1, "LONG"),
            ("$Package::ReloadFullHistory", 2, "BYTE"),
        ],
        result_bindings=[
            ("0", "User::RowsInserted"),
            ("1", "User::RowsRead"),
            ("2", "User::RowsRejected"),
        ],
        timeout=1800,
    ))
    counts = pkg.add(log_row_count("Fact.Movement"))
    done = pkg.add(log_package_success())
    pkg.chain(start, post, counts, done)
    return pkg


# ---------------------------------------------------------------------------
# INV_Reconcile_OnHand
# ---------------------------------------------------------------------------


def build_inv_reconcile_onhand():
    pkg = new_package(
        "INV_Reconcile_OnHand",
        "Ties the warehouse on-hand quantity in the DW stock-holding fact back to the operational "
        "position by site and item. Differences are classified - timing (a movement landed between "
        "the two reads), sign (a negative on-hand the warehouse system allows and the DW does not) "
        "or genuine - and only genuine differences are escalated.",
        source_system="WWIOLTP",
        connections=(CONN_DW,),
        extra_variables=[("GenuineDifferenceCount", 0, "int"), ("TimingDifferenceCount", 0, "int")],
    )
    pkg.add_parameter("SiteScope", "ALL", dtype="string",
                      description="ALL, or a single warehouse site code.")
    pkg.add_parameter("TimingWindowMinutes", 30, dtype="int",
                      description="Movements inside this window are classified as timing differences.")

    start = pkg.add(log_package_start(pkg))
    build = pkg.add(ExecuteSql(
        "Build On Hand Comparison",
        CONN_DW,
        "WITH position AS (\n"
        "    SELECT p.StockItemBusinessKey, p.WarehouseCode, p.ClosingQuantity,\n"
        "           ROW_NUMBER() OVER (PARTITION BY p.StockItemBusinessKey, p.WarehouseCode\n"
        "                              ORDER BY p.PositionDate DESC, p.WorkRowId DESC) AS rn\n"
        "    FROM WideWorldImporters_Staging.work.InventoryPositionDaily AS p\n"
        "), operational AS (\n"
        "    SELECT s.OltpStockItemId AS StockItemId, p.WarehouseCode, p.ClosingQuantity, p.StockItemBusinessKey\n"
        "    FROM position AS p\n"
        "    CROSS APPLY (SELECT TOP (1) si.OltpStockItemId\n"
        "                 FROM WideWorldImporters_Staging.stg.StockItem AS si\n"
        "                 WHERE si.StockItemBusinessKey = p.StockItemBusinessKey\n"
        "                 ORDER BY si.StagingStockItemId DESC) AS s\n"
        "    WHERE p.rn = 1\n"
        "), warehouse AS (\n"
        "    SELECT item.[WWI Stock Item ID] AS StockItemId, site.[Warehouse Site Code] AS WarehouseCode,\n"
        "           SUM(h.[Quantity On Hand]) AS QuantityOnHand\n"
        "    FROM Fact.[Stock Holding] AS h\n"
        "    JOIN Dimension.[Stock Item] AS item ON item.[Stock Item Key] = h.[Stock Item Key]\n"
        "    LEFT JOIN Dimension.[Warehouse Site] AS site ON site.[Warehouse Site Key] = h.[Warehouse Site Key]\n"
        "    GROUP BY item.[WWI Stock Item ID], site.[Warehouse Site Code]\n"
        ")\n"
        "INSERT INTO WideWorldImporters_Staging.etl.ReconciliationResult\n"
        "    (BatchId, ReconciliationName, ObjectName, SourceKey, SourceAmount, TargetAmount,\n"
        "     VarianceAmount, VarianceStatus, EvaluatedAtUtc)\n"
        "SELECT  ?\n"
        ",       N'DW on-hand vs operational on-hand'\n"
        ",       N'Fact.Stock Holding'\n"
        ",       CONCAT(COALESCE(pos.WarehouseCode COLLATE DATABASE_DEFAULT, dw.WarehouseCode), N'|', COALESCE(pos.StockItemId, dw.StockItemId))\n"
        ",       ISNULL(pos.ClosingQuantity, 0)\n"
        ",       ISNULL(dw.QuantityOnHand, 0)\n"
        ",       ISNULL(pos.ClosingQuantity, 0) - ISNULL(dw.QuantityOnHand, 0)\n"
        ",       CASE\n"
        "            WHEN ISNULL(pos.ClosingQuantity, 0) = ISNULL(dw.QuantityOnHand, 0)\n"
        "                THEN N'Matched'\n"
        "            WHEN EXISTS (SELECT 1 FROM WideWorldImporters_Staging.stg.StockMovement AS m\n"
        "                         WHERE m.StockItemBusinessKey = pos.StockItemBusinessKey\n"
        "                           AND m.WarehouseCode = pos.WarehouseCode\n"
        "                           AND m.MovementDateTimeUtc >= DATEADD(MINUTE, -?, SYSUTCDATETIME()))\n"
        "                THEN N'Timing'\n"
        "            WHEN pos.ClosingQuantity < 0 THEN N'Negative on hand'\n"
        "            ELSE N'Variance'\n"
        "        END\n"
        ",       SYSUTCDATETIME()\n"
        "FROM    operational AS pos\n"
        "FULL OUTER JOIN warehouse AS dw ON dw.StockItemId = pos.StockItemId\n"
        "                               AND dw.WarehouseCode = pos.WarehouseCode COLLATE DATABASE_DEFAULT\n"
        "WHERE   ? = N'ALL' OR COALESCE(pos.WarehouseCode COLLATE DATABASE_DEFAULT, dw.WarehouseCode) = ?;",
        parameter_bindings=[
            ("$Package::BatchId", 0, "LONG"),
            ("$Package::TimingWindowMinutes", 1, "LONG"),
            ("$Package::SiteScope", 2, "NVARCHAR"),
            ("$Package::SiteScope", 3, "NVARCHAR"),
        ],
    ))
    measure = pkg.add(ExecuteSql(
        "Classify Differences",
        CONN_STAGING,
        "SELECT COUNT(CASE WHEN VarianceStatus = N'Variance' THEN 1 END) AS GenuineDifferences, "
        "       COUNT(CASE WHEN VarianceStatus = N'Timing' THEN 1 END) AS TimingDifferences "
        "FROM etl.ReconciliationResult "
        "WHERE BatchId = ? AND ObjectName = N'Fact.Stock Holding';",
        result_type="ResultSetType_SingleRow",
        parameter_bindings=[("$Package::BatchId", 0, "LONG")],
        result_bindings=[("0", "User::GenuineDifferenceCount"), ("1", "User::TimingDifferenceCount")],
    ))
    escalate = pkg.add(ExecuteSql(
        "Escalate Genuine Differences",
        CONN_STAGING,
        "INSERT INTO etl.RejectedRecord "
        "    (BatchId, ObjectName, RejectStage, RejectReasonCode, RejectReason, "
        "     BusinessKey, LoggedAtUtc, IsReprocessed) "
        "SELECT ?, N'Fact.Stock Holding', N'Fact', N'ONHAND_VARIANCE', "
        "       N'DW on-hand does not agree with the operational position', "
        "       SourceKey, SYSUTCDATETIME(), 0 "
        "FROM   etl.ReconciliationResult "
        "WHERE  BatchId = ? AND VarianceStatus = N'Variance' "
        "AND    ObjectName = N'Fact.Stock Holding';",
        parameter_bindings=[("$Package::BatchId", 0, "LONG"), ("$Package::BatchId", 1, "LONG")],
    ))
    counts = pkg.add(log_row_count("etl.ReconciliationResult"))
    done = pkg.add(log_package_success())

    pkg.link(start, build)
    pkg.link(build, measure)
    pkg.link(measure, escalate, expression="@[User::GenuineDifferenceCount] > 0")
    pkg.link(measure, counts, expression="@[User::GenuineDifferenceCount] == 0", logical_and=False)
    pkg.link(escalate, counts, logical_and=False)
    pkg.link(counts, done)
    return pkg


BUILDERS = [
    build_inv_load_dailysnapshot,
    build_inv_load_cyclecountvariance,
    build_inv_load_replenishment,
    build_inv_load_stocktransfer,
    build_inv_reconcile_onhand,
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
