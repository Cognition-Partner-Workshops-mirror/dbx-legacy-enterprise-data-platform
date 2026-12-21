#!/usr/bin/env python3
"""Emit WWI_Facts using set-based loads against the conformed staging schema."""

from pathlib import Path
import sys

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[1]
sys.path.insert(0, str(ROOT / "tools" / "ssisgen"))

import project  # noqa: E402
from patterns import CONN_DW, CONN_STAGING, standard_parameters  # noqa: E402
from ssisgen import ExecuteSql, Package  # noqa: E402

PROJECT = "WWI_Facts"
CONNECTIONS = (CONN_STAGING, CONN_DW)
STAGING = "[WideWorldImporters_Staging]"
SNAPSHOT_DATE = ("SnapshotDate", "1900-01-01", "string")
POSITION_DATE = ("PositionDate", "1900-01-01", "string")
LOOKBACK = ("LookbackDays", 90, "int")
CORRECTION_LIMIT = ("MaxCorrectionsPerRun", 50000, "int")
TEXT_FIELDS = frozenset("""
Bin Location|Browser Family|Buyer Code|Campaign Code|Correction Type Code|Credit Note Number|
Credit Reason Code|Customer Purchase Order Number|Customs Declaration Number|Description|
Despatch Note Number|Device Type Code|Invoice Number|Journal Number|Journal Source Code|
Landing Page Path|Ledger Currency Code|Legal Entity Code|Local Account Code|Loyalty Account Number|
Match Status Code|Movement Reference|Movement Reason Code|Movement Type Code|Order Number|
Order Status Code|Package|Payment Run Reference|Payment Status Code|Pipeline Status Code|
Purchase Order Number|Receipt Number|Region Code|Remittance Reference|RMA Number|Service Level Code|
Session Id|Shipment Status Code|Source UOM Code|Supplier Invoice Number|Tax Regime Code|
Tier At Movement Code|Traffic Source Code|Transaction Currency Code|Visitor Id
""".replace("\n", "").split("|"))


def q(name):
    return "[" + name.replace("]", "]]") + "]"


def literal(value):
    return "N'" + value.replace("'", "''") + "'"


def text(expr):
    return f"({expr}) COLLATE DATABASE_DEFAULT"


def dimension(name, code, value):
    key = q(name + " Key")
    return (f"ISNULL((SELECT TOP (1) d.{key} FROM Dimension.{q(name)} d "
            f"WHERE d.{q(code)}={text(value)} AND d.{key}>0 "
            f"ORDER BY d.[Valid From] DESC, d.{key} DESC),0)")


def date_key(value):
    return (f"ISNULL((SELECT d.[Date] FROM Dimension.[Date] d "
            f"WHERE d.[Date]=CONVERT(date,{value})),CONVERT(date,'19000101'))")


def source_hash(expr):
    return f"HASHBYTES('SHA2_256', CONVERT(nvarchar(4000),{expr}))"


def load(target, source, row_id, natural_key, mappings, *, joins="", where="1=1", keys=None, insert_only=()):
    fields = dict(line.split("=", 1) for line in mappings.strip().splitlines())
    for column in fields.keys() & TEXT_FIELDS:
        fields[column] = text(f"CONVERT(nvarchar(max),{fields[column]})")
    if natural_key is not None:
        fields["Natural Key Hash"] = source_hash(natural_key)
    if keys is None:
        keys = ("Natural Key Hash",)
    table = "Fact." + q(target)
    projected = ",\n        ".join(f"{expr} AS {q(c)}" for c, expr in fields.items())
    match = " AND ".join(f"d.{q(c)}=s.{q(c)}" for c in keys)
    partition = ", ".join(map(q, keys))
    values = ", ".join(f"s.{q(c)}" for c in fields)
    nonkeys = [c for c in fields if c not in keys and c not in insert_only]
    assignments = ", ".join(f"{q(c)}=s.{q(c)}" for c in nonkeys)
    incoming = ", ".join("s." + q(c) for c in nonkeys)
    existing = ", ".join("d." + q(c) for c in nonkeys)
    return f"""
DECLARE @Now datetime2(7)=SYSUTCDATETIME(), @LineageKey int;
;WITH Mapped AS (
    SELECT {projected},s.{q(row_id)} AS SourceId
    FROM {STAGING}.stg.{q(source)} s
    {joins}
    WHERE s.DqStatusCode=N'PASS' AND ({where})
), Ranked AS (
    SELECT *,ROW_NUMBER() OVER (PARTITION BY {partition} ORDER BY SourceId DESC) AS rn
    FROM Mapped
)
SELECT {', '.join(map(q, fields))} INTO #Source FROM Ranked WHERE rn=1;
SET @RowsRead=@@ROWCOUNT;
SET @RowsLanded=0;
IF @RowsRead=0 RETURN;
DECLARE @Lineage table (Id int);
INSERT Integration.Lineage ([Data Load Started], [Table Name], [Was Successful], [Source System Cutoff Time])
    OUTPUT inserted.[Lineage Key] INTO @Lineage VALUES (@Now,{literal(target)},0,@Now);
SELECT @LineageKey=Id FROM @Lineage;
UPDATE d SET {assignments}, [Lineage Key]=@LineageKey, [Batch Id]=@BatchId, [Load Datetime]=@Now
FROM {table} d INNER JOIN #Source s ON {match}
WHERE EXISTS (SELECT {incoming} EXCEPT SELECT {existing})
OPTION (MAXDOP 1);
SET @RowsUpdated=@@ROWCOUNT;
INSERT {table} ({', '.join(map(q, fields))},[Lineage Key],[Batch Id],[Load Datetime])
SELECT {values},@LineageKey,@BatchId,@Now FROM #Source s
WHERE NOT EXISTS (SELECT 1 FROM {table} d WITH (UPDLOCK,HOLDLOCK) WHERE {match})
OPTION (MAXDOP 1);
SET @RowsInserted=@@ROWCOUNT;
SELECT @RowsLanded=COUNT_BIG(*) FROM #Source s
WHERE EXISTS (SELECT 1 FROM {table} d WHERE {match})
OPTION (MAXDOP 1);
UPDATE Integration.Lineage SET [Was Successful]=1,[Data Load Completed]=SYSUTCDATETIME()
WHERE [Lineage Key]=@LineageKey;
"""


def package(name, target, sql, params=()):
    pkg = Package("FACT_" + name, "Load and audit " + target + ".")
    standard_parameters(pkg, source_system="SQLSTG")
    pkg.use_connection(*CONNECTIONS)
    declarations = []
    args = ["@BatchId bigint"]
    values = ["@BatchId"]
    bindings = [("$Package::BatchId", 0, "LONG")]
    for counter in ("RowsRead", "RowsLanded", "RowsInserted", "RowsUpdated", "RowsDeleted"):
        args.append(f"@{counter} bigint OUTPUT")
        values.append(f"@{counter} OUTPUT")
    for index, (param, value, dtype) in enumerate(params, 1):
        pkg.add_parameter(param, value, dtype=dtype)
        sql_type, oledb_type = ("int", "LONG") if dtype == "int" else ("nvarchar(20)", "NVARCHAR")
        declarations.append(f"DECLARE @{param} {sql_type}=?;")
        args.append(f"@{param} {sql_type}")
        values.append(f"@{param}")
        bindings.append((f"$Package::{param}", index, oledb_type))
    task_sql = f"""SET NOCOUNT ON;
SET XACT_ABORT ON;
DECLARE @BatchId bigint=?, @PackageExecutionId bigint,
        @RowsRead bigint=0, @RowsLanded bigint=NULL, @RowsInserted bigint=0, @RowsUpdated bigint=0, @RowsDeleted bigint=0;
{chr(10).join(declarations)}
EXEC {STAGING}.etl.usp_LogPackageStart @BatchId=@BatchId,@PackageName={literal(pkg.name)},
    @ProjectName=N'{PROJECT}',@PackageExecutionId=@PackageExecutionId OUTPUT;
BEGIN TRY
    BEGIN TRANSACTION;
    EXEC sys.sp_executesql {literal(sql)}, {literal(', '.join(args))}, {', '.join(values)};
    EXEC {STAGING}.etl.usp_LogRowCount @PackageExecutionId=@PackageExecutionId,
        @ObjectName={literal(target)},@SourceRowCount=@RowsRead,@TargetRowCount=@RowsLanded,
        @InsertRowCount=@RowsInserted,@UpdateRowCount=@RowsUpdated,@DeleteRowCount=@RowsDeleted;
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
    pkg.add(ExecuteSql("Load and Audit " + target, CONN_DW, task_sql, parameter_bindings=bindings, timeout=1800))
    return pkg


def fact(target, source, row_id, natural_key, mappings, *, name=None, params=(), **kwargs):
    return package(name or "Load_" + source, "Fact." + target,
                   load(target, source, row_id, natural_key, mappings, **kwargs), params)


def customer(value="s.CustomerBusinessKey"):
    return dimension("Customer", "Source Customer Reference", value)


def item(value="s.StockItemBusinessKey"):
    return dimension("Stock Item", "Stock Item Code", f"LEFT({value},30)")


def supplier(value="s.SupplierBusinessKey"):
    return dimension("Supplier", "Source Supplier Reference", value)


def order_header(source, key):
    return f"""CROSS APPLY (
        SELECT TOP (1) a.* FROM {STAGING}.stg.{q(source)} a
        WHERE a.{key}=s.{key} AND a.SourceSystemCode=s.SourceSystemCode
            AND a.DqStatusCode=N'PASS'
        ORDER BY a.Staging{source}Id DESC
    ) h"""


def orders():
    return fact("Order", "OrderLine", "StagingOrderLineId", "s.OrderLineBusinessKey", f"""
City Key=0
Customer Key={customer("h.CustomerBusinessKey")}
Stock Item Key={item()}
Order Date Key={date_key("s.OrderDate")}
Picked Date Key=CONVERT(date,s.PickingCompletedWhenUtc)
Salesperson Key={dimension("Salesperson", "Salesperson Code", "h.SalespersonBusinessKey")}
WWI Order ID=COALESCE(TRY_CONVERT(int,h.SourceOrderId),0)
Description=COALESCE(s.LineDescription,N'')
Package=COALESCE(s.PackageTypeCode,N'')
Quantity=s.OrderedQuantity
Unit Price=s.UnitPriceAmount
Tax Rate=COALESCE(s.TaxRatePercent,0)
Total Excluding Tax=s.NetLineAmount
Tax Amount=COALESCE(s.TaxAmount,0)
Total Including Tax=s.GrossLineAmount
Order Number={text("h.SourceOrderId")}
Order Line Number=s.LineNumber
Customer Purchase Order Number=h.CustomerPurchaseOrderNumber
Order Status Code=h.OrderStatusCode
Quantity Ordered=s.OrderedQuantity
Quantity Allocated=s.PickedQuantity
Quantity Open=s.OutstandingQuantity
Requested Delivery Date Key=h.ExpectedDeliveryDate
Region Code=h.RegionCode
Transaction Currency Code=s.TransactionCurrencyCode
Gross Order Amount=s.GrossLineAmount
Line Discount Amount=s.LineDiscountAmount
Net Order Amount=s.NetLineAmount
Net Order Amount Reporting=s.NetLineAmountUsd
""", name="Load_Order", joins=order_header("Order", "OrderBusinessKey"))


def sale(region):
    return fact("Sale", "SaleLine", "StagingSaleLineId", "s.SaleLineBusinessKey", f"""
City Key=0
Customer Key={customer("h.CustomerBusinessKey")}
Bill To Customer Key={customer("h.BillToCustomerBusinessKey")}
Stock Item Key={item()}
Invoice Date Key={date_key("s.InvoiceDate")}
Salesperson Key={dimension("Salesperson", "Salesperson Code", "h.SalespersonBusinessKey")}
WWI Invoice ID=COALESCE(TRY_CONVERT(int,h.SourceInvoiceId),0)
Description=COALESCE(s.LineDescription,N'')
Package=COALESCE(s.UomCode,N'')
Quantity=s.Quantity
Unit Price=s.UnitPriceAmount
Tax Rate=COALESCE(s.TaxRatePercent,0)
Total Excluding Tax=s.NetLineAmount
Tax Amount=COALESCE(s.TaxAmount,0)
Profit=COALESCE(s.LineProfitAmount,0)
Total Including Tax=s.GrossLineAmount
Total Dry Items=COALESCE(h.TotalDryItems,0)
Total Chiller Items=COALESCE(h.TotalChillerItems,0)
Transaction Currency Code=s.TransactionCurrencyCode
FX Rate To Reporting=h.TransactionFxRate
FX Rate Effective Date=s.FxRateDate
Total Excluding Tax Reporting=s.NetLineAmountUsd
Region Code=s.RegionCode
Tax Regime Code=s.TaxRegimeCode
Cost Of Sale Amount=s.NetLineAmount-s.LineProfitAmount
Quantity Base UOM=s.QuantityBaseUom
Source UOM Code=s.UomCode
Gross Amount=s.GrossLineAmount
Net Amount=s.NetLineAmount
Net Amount Reporting=s.NetLineAmountUsd
Gross Margin Amount=s.LineProfitAmount
Invoice Number={text("h.SourceInvoiceId")}
Order Number=h.OrderBusinessKey
Invoice Line Number=s.LineNumber
Correction Type Code=N'ORIG'
""", name=f"{region}_Load_Sale", joins=order_header("Sale", "SaleBusinessKey"),
        where=f"s.RegionCode={literal(region)}")


def deduplicate():
    return package("Dedup_Sale", "Fact.Sale", """
IF @LookbackDays<0 THROW 51000,N'LookbackDays must not be negative.',1;
;WITH Ranked AS (
    SELECT [Sale Key],ROW_NUMBER() OVER (
        PARTITION BY [Natural Key Hash],[Region Code],[Invoice Number],[Invoice Line Number]
        ORDER BY [Source Row Version] DESC,[Sale Key] DESC) rn
    FROM Fact.[Sale] WITH (UPDLOCK,HOLDLOCK)
    WHERE [Natural Key Hash] IS NOT NULL
      AND ISNULL([Correction Type Code],N'ORIG')=N'ORIG'
      AND [Invoice Date Key] BETWEEN DATEADD(day,-@LookbackDays,CONVERT(date,SYSUTCDATETIME()))
                                 AND CONVERT(date,SYSUTCDATETIME())
)
DELETE d FROM Fact.[Sale] d INNER JOIN Ranked r ON r.[Sale Key]=d.[Sale Key] WHERE r.rn>1;
SET @RowsDeleted=@@ROWCOUNT;
SET @RowsRead=@RowsDeleted;
""", (LOOKBACK,))


def snapshot(name, procedure, target):
    return package(name, "Fact." + target, f"""
DECLARE @WarehouseExecutionId bigint,
        @AsOf date=NULLIF(CONVERT(date,@SnapshotDate),CONVERT(date,'19000101'));
EXEC etl.usp_LogPackageStart @BatchId=NULL,@PackageName={literal('FACT_' + name)},
     @ProjectName=N'{PROJECT}',@PackageExecutionId=@WarehouseExecutionId OUTPUT;
EXEC Integration.{procedure}
    @BatchId=@BatchId,@PackageExecutionId=@WarehouseExecutionId,@SnapshotDate=@AsOf;
SELECT @RowsRead=COALESCE(SUM(SourceRowCount),0),@RowsInserted=COALESCE(SUM(InsertRowCount),0),
       @RowsUpdated=COALESCE(SUM(UpdateRowCount),0),@RowsDeleted=COALESCE(SUM(DeleteRowCount),0)
FROM etl.RowCountAudit WHERE PackageExecutionId=@WarehouseExecutionId;
EXEC etl.usp_LogPackageEnd @PackageExecutionId=@WarehouseExecutionId,@Status=N'Succeeded',
     @RowsRead=@RowsRead,@RowsInserted=@RowsInserted,@RowsUpdated=@RowsUpdated,@RowsDeleted=@RowsDeleted;
""", (SNAPSHOT_DATE,))



def shipments():
    return fact("Shipment", "Shipment", "StagingShipmentId", "s.ShipmentBusinessKey", f"""
Despatch Date Key={date_key("s.ShippedDate")}
Delivery Confirmed Date Key=CONVERT(date,s.DeliveredDateTimeUtc)
Promised Delivery Date Key=CONVERT(date,s.PromisedDeliveryUtc)
Customer Key={customer()}
Carrier Key={dimension("Carrier", "Carrier Code", "s.CarrierCode")}
Warehouse Site Key={dimension("Warehouse Site", "Warehouse Site Code", "s.ShipFromWarehouseCode")}
Region Code=s.RegionCode
Despatch Note Number=s.ShipmentReference
Invoice Number=h.SourceInvoiceId
Customs Declaration Number=s.CustomsDeclarationRef
Service Level Code=s.ServiceLevelCode
Total Weight Kg=s.TotalWeightKg
Total Volume M3=s.TotalVolumeM3
Freight Charge=s.FreightChargeAmount
Freight Charge Reporting=s.FreightChargeAmountUsd
On Time Delivery Flag=s.OnTimeDeliveryFlag
Shipment Status Code=s.ShipmentStatusCode
Milestone Complete Flag=CONVERT(bit,CASE WHEN s.DeliveredDateTimeUtc IS NOT NULL THEN 1 ELSE 0 END)
""", joins=order_header("Sale", "SaleBusinessKey").replace("CROSS APPLY", "OUTER APPLY", 1))


def fulfilment():
    return fact("Order Fulfilment", "OrderFulfilment", "StagingOrderFulfilmentId",
                "CONCAT(s.OrderBusinessKey,N'/',o.[Order Line Number])", f"""
Order Date Key=o.[Order Date Key]
Allocation Date Key=CONVERT(date,s.AllocatedAt)
Pick Date Key=CONVERT(date,s.PickedAt)
Invoice Date Key=CONVERT(date,s.InvoicedAt)
Cash Applied Date Key=CONVERT(date,s.CashReceivedAt)
Customer Key=o.[Customer Key]
Stock Item Key=o.[Stock Item Key]
Salesperson Key=o.[Salesperson Key]
Region Code=s.RegionCode
Order Number=s.OrderNumber
Order Line Number=o.[Order Line Number]
Transaction Currency Code=s.TransactionCurrency
Quantity Ordered=o.[Quantity Ordered]
Order Value Reporting=o.[Net Order Amount Reporting]
Invoice To Cash Lag Days=s.DaysInvoiceToCash
Open Milestone Count=CASE WHEN s.AllocatedAt IS NULL THEN 1 ELSE 0 END + CASE WHEN s.PickedAt IS NULL THEN 1 ELSE 0 END + CASE WHEN s.InvoicedAt IS NULL THEN 1 ELSE 0 END + CASE WHEN s.CashReceivedAt IS NULL THEN 1 ELSE 0 END
Pipeline Status Code=s.FulfilmentStatusCode
Cycle Complete Flag=CONVERT(bit,CASE WHEN s.CashReceivedAt IS NOT NULL THEN 1 ELSE 0 END)
""", joins=f"""
INNER JOIN {STAGING}.stg.OrderLine l ON l.OrderBusinessKey=s.OrderBusinessKey
    AND l.SourceSystemCode=s.SourceSystemCode AND l.DqStatusCode=N'PASS'
INNER JOIN Fact.[Order] o ON o.[Natural Key Hash]={source_hash("l.OrderLineBusinessKey")}
""")


def returns():
    return fact("Return", "Return", "StagingReturnId", "s.ReturnLineBusinessKey", f"""
Return Date Key={date_key("s.ReturnedDate")}
Original Invoice Date Key=f.[Invoice Date Key]
Customer Key={customer()}
Stock Item Key={item()}
Return Reason Key={dimension("Return Reason", "Return Reason Code", "s.ReturnReasonCode")}
Region Code=s.RegionCode
RMA Number=s.RmaNumber
RMA Line Number=TRY_CONVERT(int,RIGHT(s.ReturnLineBusinessKey,CHARINDEX(N'-',REVERSE(s.ReturnLineBusinessKey)+N'-')-1))
Original Invoice Number=f.[Invoice Number]
Original Invoice Line Number=f.[Invoice Line Number]
Quantity Returned=s.ReturnedQuantity
Quantity Restocked=s.RestockedQuantity
Quantity Scrapped=s.ScrappedQuantity
Transaction Currency Code=s.TransactionCurrencyCode
Gross Return Amount=s.RefundAmount+COALESCE(s.RestockingFeeAmount,0)
Restocking Fee Amount=s.RestockingFeeAmount
Net Credit Amount=s.RefundAmount
Net Credit Amount Reporting=s.RefundAmountUsd
Days Since Invoice=s.DaysSinceSale
Within Statutory Window Flag=s.WithinStatutoryWindowFlag
""", joins=f"""OUTER APPLY (SELECT TOP (1) f.[Invoice Date Key],f.[Invoice Number],f.[Invoice Line Number]
FROM Fact.[Sale] f WHERE f.[Natural Key Hash]={source_hash("s.SaleLineBusinessKey")}
ORDER BY f.[Sale Key] DESC) f""",
        where="""TRY_CONVERT(int,RIGHT(s.ReturnLineBusinessKey,CHARINDEX(N'-',REVERSE(s.ReturnLineBusinessKey)+N'-')-1)) IS NOT NULL""")


def credit_notes():
    return fact("Credit Note", "CreditNote", "StagingCreditNoteId", "s.CreditNoteBusinessKey", f"""
Credit Note Date Key={date_key("s.CreditNoteDate")}
Customer Key={customer()}
Region Code=s.RegionCode
Credit Note Number=s.CreditNoteNumber
Credit Note Line Number=1
Credit Reason Code=s.CreditReasonCode
Transaction Currency Code=s.TransactionCurrencyCode
Credit Excluding Tax=s.NetAmount
Tax Credit Amount=s.TaxAmount
Credit Including Tax=s.GrossAmount
Credit Including Tax Reporting=s.NetAmountUsd
""", name="Load_CreditNote")


def payment():
    return fact("Payment", "Payment", "StagingPaymentId", "s.PaymentBusinessKey", f"""
Payment Date Key={date_key("s.PaymentDate")}
Value Date Key=CONVERT(date,s.ClearedDate)
Customer Key=0
Payment Method Key={dimension("Payment Method", "Payment Method Code", "s.PaymentMethodCode")}
Region Code=s.RegionCode
Receipt Number=s.PaymentNumber
Receipt Line Number=1
Remittance Reference=s.RemittanceReference
Transaction Currency Code=s.TransactionCurrencyCode
Payment Amount=s.PaymentAmount
Allocated Amount=s.PaymentAmount-COALESCE(s.UnappliedAmount,0)
Unallocated Amount=s.UnappliedAmount
Settlement Discount Amount=s.DiscountTakenAmount
FX Rate To Reporting=s.TransactionFxRate
Realised FX Gain Loss=s.RealizedFxGainLossUsd
Payment Status Code=s.PaymentStatusCode
Restatement Version=1
""", keys=("Receipt Number", "Receipt Line Number", "Payment Date Key"),
        insert_only=("Customer Key", "Restatement Version"))


def supplier_payment():
    return fact("Supplier Payment", "SupplierPayment", "StagingSupplierPaymentId", "s.SupplierPaymentBusinessKey", f"""
Payment Date Key={date_key("s.SettlementDate")}
Supplier Invoice Date Key=s.InvoiceDate
Supplier Key={supplier()}
Payment Method Key={dimension("Payment Method", "Payment Method Code", "s.PaymentMethodCode")}
Region Code=s.RegionCode
Payment Run Reference=s.PaymentReference
Payment Line Number=1
Supplier Invoice Number=s.SupplierInvoiceNumber
Transaction Currency Code=s.TransactionCurrency
Gross Payment Amount=s.InvoiceAmount
Early Settlement Discount=s.SettlementDiscountAmount
Net Payment Amount=s.SettledAmount
Net Payment Amount Reporting=s.SettledAmountUsd
Realised FX Gain Loss=s.RealizedFxGainLossUsd
Match Status Code=s.MatchStatusCode
""")


def party_transaction(party):
    name = party + "Transaction"
    tax = "Tax Amount=s.TaxAmount\n" if party == "Customer" else "Accrual Flag=s.IsAccrual\n"
    tax_expr = "-COALESCE(s.TaxAmount,0)" if party == "Customer" else ""
    lookup = customer() if party == "Customer" else supplier()
    invoice = "Invoice Number=s.InvoiceNumber" if party == "Customer" else "Supplier Invoice Number=s.SupplierInvoiceNumber"
    return fact(party + " Transaction", name, "Staging" + name + "Id", f"s.{name}BusinessKey", f"""
Transaction Date Key={date_key("s.TransactionDate")}
Due Date Key=s.DueDate
{party} Key={lookup}
Transaction Type Key={dimension("Transaction Type", "Transaction Type Code", "s.TransactionTypeCode")}
Region Code=s.RegionCode
{invoice}
Transaction Currency Code=s.TransactionCurrency
Amount Excluding Tax=s.TransactionAmount{tax_expr}
{tax}Transaction Amount=s.TransactionAmount
Outstanding Balance=s.OutstandingBalance
Transaction Amount Reporting=s.TransactionAmountUsd
""")


def transaction():
    return fact("Transaction", "Transaction", "StagingTransactionId", "s.TransactionBusinessKey", f"""
Date Key={date_key("s.TransactionDate")}
Customer Key=CASE WHEN s.PartyTypeCode=N'CUSTOMER' THEN {customer("s.PartyBusinessKey")} END
Supplier Key=CASE WHEN s.PartyTypeCode=N'SUPPLIER' THEN {supplier("s.PartyBusinessKey")} END
Transaction Type Key={dimension("Transaction Type", "Transaction Type Code", "s.TransactionTypeCode")}
Total Excluding Tax=s.AmountExcludingTax
Tax Amount=COALESCE(s.TaxAmount,0)
Total Including Tax=s.TransactionAmount
Outstanding Balance=s.TransactionAmount
Is Finalized=0
Region Code=s.RegionCode
Transaction Currency Code=s.TransactionCurrency
""")


def purchase():
    return fact("Purchase", "Purchase", "StagingPurchaseId", "s.PurchaseOrderLineBusinessKey", f"""
Date Key={date_key("s.OrderPlacedDate")}
Supplier Key={supplier()}
Stock Item Key={item()}
WWI Purchase Order ID=TRY_CONVERT(int,s.PurchaseOrderNumber)
Ordered Outers=s.QuantityOrdered
Ordered Quantity=s.QuantityOrdered
Received Outers=0
Package=N''
Is Order Finalized=0
Purchase Order Number=s.PurchaseOrderNumber
Purchase Order Line Number=s.PurchaseOrderLineNumber
Buyer Code=s.BuyerCode
Region Code=s.SupplierRegionCode
Transaction Currency Code=s.TransactionCurrency
Unit Cost=s.UnitCostAmount
Extended Cost=s.QuantityOrdered*s.UnitCostAmount
Freight In Amount=s.FreightAmount
Recoverable Tax Amount=s.RecoverableTaxAmount
Landed Cost Reporting=s.ExtendedAmountUsd
Match Status Code=s.ThreeWayMatchStatusCode
Expected Receipt Date Key=s.ExpectedReceiptDate
""")


def purchase_receipt():
    return fact("Purchase Receipt", "PurchaseReceipt", "StagingPurchaseReceiptId", "s.ReceiptBusinessKey", f"""
Receipt Date Key={date_key("s.GoodsReceivedDate")}
Purchase Order Date Key=s.OrderRaisedDate
Supplier Key={supplier()}
Stock Item Key={item()}
Warehouse Site Key=0
Region Code=COALESCE(p.SupplierRegionCode,N'GLOBAL')
Receipt Number=s.ReceiptNumber
Receipt Line Number=s.PurchaseOrderLineNumber
Purchase Order Number=s.PurchaseOrderNumber
Purchase Order Line Number=s.PurchaseOrderLineNumber
Quantity Ordered Base UOM=s.QuantityOrdered
Quantity Received Base UOM=s.QuantityReceived
Transaction Currency Code=s.TransactionCurrency
Receipt Value=s.ReceivedCostAmount
Receipt Value Reporting=s.ReceivedCostAmountUsd
Lead Time Days=s.DaysOrderToReceipt
""", joins=f"""OUTER APPLY (SELECT TOP (1) p.SupplierRegionCode FROM {STAGING}.stg.Purchase p
WHERE p.PurchaseOrderNumber=s.PurchaseOrderNumber AND p.PurchaseOrderLineNumber=s.PurchaseOrderLineNumber
  AND p.SourceSystemCode=s.SourceSystemCode ORDER BY p.StagingPurchaseId DESC) p""")


def movement():
    return fact("Movement", "Movement", "StagingMovementId", "s.MovementBusinessKey", f"""
Date Key={date_key("s.MovementDate")}
Stock Item Key={item()}
Transaction Type Key={dimension("Transaction Type", "Transaction Type Code", "s.MovementTypeCode")}
WWI Stock Item Transaction ID=COALESCE(TRY_CONVERT(int,s.MovementBusinessKey),0)
Quantity=s.QuantityMoved
Warehouse Site Key={dimension("Warehouse Site", "Warehouse Site Code", "COALESCE(s.ToLocationCode,s.FromLocationCode)")}
Region Code=s.RegionCode
Movement Reason Code=s.ReasonCode
Quantity Base UOM=s.QuantityMoved
""")


def stock_holding():
    return fact("Stock Holding", "StockHolding", "StagingStockHoldingId", None, f"""
Stock Item Key={item()}
Quantity On Hand=s.QuantityOnHand
Bin Location=N''
Last Stocktake Quantity=0
Last Cost Price=s.UnitCostAmount
Reorder Level=s.ReorderLevel
Target Stock Level=s.TargetStockLevel
Warehouse Site Key={dimension("Warehouse Site", "Warehouse Site Code", "s.WarehouseCode")}
Region Code=s.RegionCode
As At Date Key=CONVERT(date,s.PositionDate)
Quantity Allocated=s.QuantityAllocated
Quantity Available=s.QuantityOnHand-COALESCE(s.QuantityAllocated,0)
Quantity On Order=s.QuantityOnOrder
Stock Value At Cost=s.QuantityOnHand*s.UnitCostAmount
Stock Value Reporting=s.StockValueAmountUsd
Last Stocktake Date Key=s.LastStocktakeDate
""", keys=("Stock Item Key", "Warehouse Site Key", "Region Code", "As At Date Key"),
        where=f"""s.PositionDate=COALESCE(NULLIF(CONVERT(date,@PositionDate),'19000101'),
            DATEADD(day,-1,CONVERT(date,SYSUTCDATETIME()))) AND {item()}>0""", params=(POSITION_DATE,))


def daily_inventory():
    return fact("Daily Inventory Snapshot", "DailyInventorySnapshot", "StagingDailyInventoryId", None, f"""
Snapshot Date Key={date_key("s.PositionDate")}
Stock Item Key={item()}
Warehouse Site Key={dimension("Warehouse Site", "Warehouse Site Code", "s.WarehouseCode")}
Region Code=s.RegionCode
Quantity On Hand=s.QuantityOnHand
Stock Value At Cost=s.StockValueAmount
Days Of Cover=s.DaysOfCover
Obsolescence Provision Amount=s.ObsolescenceProvisionAmount
""", keys=("Snapshot Date Key", "Stock Item Key", "Warehouse Site Key", "Region Code"),
        where=f"""s.PositionDate=COALESCE(NULLIF(CONVERT(date,@SnapshotDate),'19000101'),
            DATEADD(day,-1,CONVERT(date,SYSUTCDATETIME()))) AND {item()}>0""", params=(SNAPSHOT_DATE,))


def gl_posting():
    return fact("GL Posting", "GLPosting", "StagingGlPostingId", "s.GlPostingBusinessKey", f"""
Posting Date Key={date_key("s.PostingDate")}
Region Code=s.RegionCode
Legal Entity Code=s.LegalEntityCode
Journal Number=s.JournalBatchNumber
Journal Line Number=s.JournalLineNumber
Journal Source Code=s.JournalSourceCode
Local Account Code=s.GlAccountCode
Ledger Currency Code=s.TransactionCurrency
GL Account Key={dimension("GL Account", "GL Account Code", "s.GlAccountCode")}
Debit Amount=s.DebitAmount
Credit Amount=s.CreditAmount
Signed Amount=COALESCE(s.DebitAmount,0)-COALESCE(s.CreditAmount,0)
Signed Amount Reporting=s.NetAmountUsd
Fiscal Year=COALESCE(TRY_CONVERT(int,LEFT(s.AccountingPeriodCode,4)),YEAR(s.PostingDate))
Fiscal Period=COALESCE(TRY_CONVERT(int,RIGHT(s.AccountingPeriodCode,2)),MONTH(s.PostingDate))
""", where="s.IsPosted=1")


def loyalty():
    return fact("Loyalty Points", "LoyaltyPoints", "StagingLoyaltyPointsId", "s.LoyaltyEventBusinessKey", f"""
Movement Date Key={date_key("s.EventDate")}
Points Expiry Date Key=s.ExpiryDate
Customer Key={customer()}
Loyalty Tier Key={dimension("Loyalty Tier", "Loyalty Tier Code", "s.TierCode")}
Region Code=s.RegionCode
Loyalty Account Number=s.LoyaltyMemberId
Movement Reference=s.LoyaltyEventBusinessKey
Movement Type Code=s.EventTypeCode
Invoice Number=s.SourceInvoiceNumber
Points Delta=s.PointsQuantity
Points Balance After=s.PointsBalanceAfter
Qualifying Spend Amount=s.QualifyingSpendAmount
Tier At Movement Code=s.TierCode
""")


def web_session():
    return fact("Web Session", "WebSession", "StagingWebSessionId", "s.WebSessionBusinessKey", f"""
Session Start Date Key={date_key("s.SessionStartedUtc")}
Customer Key={customer()}
Region Code=s.RegionCode
Session Id=s.WebSessionBusinessKey
Visitor Id=s.VisitorKeyHashed
Session Start Time=s.SessionStartedUtc
Session End Time=s.SessionEndedUtc
Session Duration Seconds=s.SessionDurationSeconds
Page View Count=s.PageViewCount
Order Placed Flag=s.OrderPlacedFlag
Order Number=s.OrderBusinessKey
Device Type Code=s.DeviceCategoryCode
Browser Family=s.BrowserFamily
Traffic Source Code=s.ReferrerDomain
Campaign Code=s.CampaignCode
Landing Page Path=s.LandingPagePath
Cookie Consent Flag=s.AnalyticsConsentFlag
Anonymous Session Flag=CASE WHEN s.CustomerBusinessKey IS NULL THEN 1 ELSE 0 END
""", where="s.AnalyticsConsentFlag=1 AND s.SuppressedForConsentFlag=0")


REKEY_TARGETS = {
    "Order": ("Customer", "Stock Item", "Salesperson", "City"),
    "Sale": ("Customer", "Stock Item", "Salesperson", "City"),
    "Order Fulfilment": ("Customer", "Stock Item", "Salesperson"),
    "Payment": ("Customer", "Payment Method"),
    "Supplier Payment": ("Supplier", "Payment Method"),
    "Customer Transaction": ("Customer", "Transaction Type"),
    "Supplier Transaction": ("Supplier", "Transaction Type"),
    "Transaction": ("Customer", "Supplier", "Transaction Type"),
    "Purchase": ("Supplier", "Stock Item"),
    "Purchase Receipt": ("Supplier", "Stock Item", "Warehouse Site"),
    "Shipment": ("Customer", "Carrier", "Warehouse Site"),
    "Return": ("Customer", "Stock Item", "Return Reason"),
    "Credit Note": ("Customer",),
    "Movement": ("Stock Item", "Transaction Type", "Warehouse Site"),
    "GL Posting": ("GL Account",),
    "Loyalty Points": ("Customer", "Loyalty Tier"),
    "Web Session": ("Customer",),
}

REKEY_SOURCE_NAMES = {
    ("Order", "Stock Item"): "stg.OrderLine",
    ("Sale", "Stock Item"): "stg.SaleLine",
    ("Shipment", "Customer"): "stg.Shipment",
}


def rekey_fact(fact_name, dim):
    fact = q(fact_name)
    dim_key = q(dim + " Key")
    objects = ["Fact." + fact_name, "Fact." + fact]
    if (fact_name, dim) in REKEY_SOURCE_NAMES:
        objects.append(REKEY_SOURCE_NAMES[fact_name, dim])
    dimension_names = (dim, "Dimension." + dim, "StockItem") if dim == "Stock Item" else (dim, "Dimension." + dim)
    return f"""
;WITH Candidate AS (
    SELECT r.QueueRowId, f.{q(fact_name + ' Key')} AS FactKey, r.CorrectedSurrogateKey,
           ROW_NUMBER() OVER (PARTITION BY f.{q(fact_name + ' Key')} ORDER BY r.RekeyPriority,r.QueueRowId) AS rn
    FROM #Pending r
    JOIN Fact.{fact} f WITH (UPDLOCK,HOLDLOCK)
      ON f.[Natural Key Hash]={source_hash("r.FactBusinessKey")}
     AND (f.{dim_key}=r.CurrentSurrogateKey
          OR (r.RekeyReasonCode=N'LATE_DIM' AND r.CurrentSurrogateKey=-1 AND f.{dim_key}=0))
    JOIN Dimension.{q(dim)} d ON d.{dim_key}=r.CorrectedSurrogateKey
    WHERE r.FactObjectName COLLATE DATABASE_DEFAULT IN ({','.join(map(literal, objects))})
      AND r.DimensionName COLLATE DATABASE_DEFAULT IN ({','.join(map(literal, dimension_names))})
)
UPDATE f SET {dim_key}=c.CorrectedSurrogateKey
OUTPUT c.QueueRowId INTO #Applied
FROM Fact.{fact} f JOIN Candidate c ON c.FactKey=f.{q(fact_name + ' Key')}
WHERE c.rn=1;
SET @RowsUpdated+=@@ROWCOUNT;
"""


def corrections():
    updates = "".join(rekey_fact(fact_name, dim) for fact_name, dims in REKEY_TARGETS.items() for dim in dims)
    return package("Apply_Corrections", "work.FactRekeyQueue", f"""
IF @MaxCorrectionsPerRun<=0 THROW 51000,N'MaxCorrectionsPerRun must be positive.',1;
SELECT TOP (@MaxCorrectionsPerRun) QueueRowId,FactObjectName,FactBusinessKey,DimensionName,
       CurrentSurrogateKey,CorrectedSurrogateKey,RekeyReasonCode,RekeyPriority
INTO #Pending
FROM {STAGING}.work.FactRekeyQueue WITH (UPDLOCK,HOLDLOCK)
WHERE AppliedFlag=0 AND CurrentSurrogateKey IS NOT NULL AND CorrectedSurrogateKey>0
  AND CurrentSurrogateKey<>CorrectedSurrogateKey
  AND (EffectiveDate IS NULL OR EffectiveDate<=CONVERT(date,SYSUTCDATETIME()))
ORDER BY RekeyPriority,QueueRowId;
SET @RowsRead=@@ROWCOUNT;
IF @RowsRead=0 RETURN;
CREATE TABLE #Applied(QueueRowId bigint NOT NULL);
{updates}
UPDATE q SET AppliedFlag=1,AppliedAtUtc=SYSUTCDATETIME(),
    AttemptCount=AttemptCount+1,LastErrorText=NULL
FROM {STAGING}.work.FactRekeyQueue q WHERE EXISTS (SELECT 1 FROM #Applied a WHERE a.QueueRowId=q.QueueRowId);
""", (CORRECTION_LIMIT,))


def packages():
    yield orders()
    yield from (sale(region) for region in ("NA", "EU", "APAC"))
    yield deduplicate()
    yield shipments()
    yield fulfilment()
    yield returns()
    yield credit_notes()
    yield payment()
    yield supplier_payment()
    yield from (party_transaction(party) for party in ("Customer", "Supplier"))
    yield transaction()
    yield purchase()
    yield purchase_receipt()
    yield movement()
    yield stock_holding()
    yield daily_inventory()
    yield snapshot("Load_DailySalesSnapshot", "usp_LoadFactDailySalesSnapshot", "Daily Sales Snapshot")
    yield gl_posting()
    yield loyalty()
    yield web_session()
    yield corrections()


def main():
    names = []
    for pkg in packages():
        names.append(pkg.name)
        print(Path(pkg.write(str(OUT / (pkg.name + ".dtsx")))).relative_to(ROOT))
    for path in project.write_project(str(OUT), PROJECT, sorted(names), CONNECTIONS):
        print(Path(path).relative_to(ROOT))


if __name__ == "__main__":
    main()
