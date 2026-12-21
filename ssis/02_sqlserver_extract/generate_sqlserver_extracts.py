#!/usr/bin/env python3
"""Spec module for the SQL Server OLTP extract packages (ssis/02_sqlserver_extract).

Twenty-two packages extract from the WideWorldImporters OLTP database into the
``raw`` schema of WideWorldImporters_Staging using T-SQL Execute SQL tasks that
are verified against the deployed SQL Server 2022 schemas.

Run:  python3 ssis/02_sqlserver_extract/generate_sqlserver_extracts.py
"""

from __future__ import annotations

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(REPO_ROOT, "tools", "ssisgen"))

import project  # noqa: E402
from ssisgen import ExecuteSql  # noqa: E402
from patterns import (  # noqa: E402
    CONN_OLTP,
    CONN_STAGING,
    get_watermark,
    log_package_start,
    log_package_success,
    log_row_count,
    new_package,
    set_watermark,
)

PROJECT_NAME = "WWI_Extract_SqlServer"
PROJECT_CONNECTIONS = ["WWI_Source_DB", "WWI_Staging_DB"]

SRC_OLTP = "WWI_OLTP"
SRC_WEB = "WWI_WEB"


def read_max_key(name, table, key_column):
    """Read the current source maximum for a numeric-key incremental."""
    return ExecuteSql(
        name,
        CONN_OLTP,
        "SELECT CAST(ISNULL(MAX(%s), 0) AS nvarchar(64)) AS MaxKey FROM %s WITH (NOLOCK);"
        % (key_column, table),
        result_type="ResultSetType_SingleRow",
        result_bindings=[("0", "User::WatermarkTo")],
        timeout=300,
    )


def read_max_ts(name, table, ts_column):
    """Read the current source maximum timestamp."""
    return ExecuteSql(
        name,
        CONN_OLTP,
        "SELECT CONVERT(nvarchar(30), ISNULL(MAX(%s), CAST('1900-01-01' AS datetime2)), 126) AS MaxTs "
        "FROM %s WITH (NOLOCK);" % (ts_column, table),
        result_type="ResultSetType_SingleRow",
        result_bindings=[("0", "User::WatermarkTo")],
        timeout=300,
    )


def build_numeric_extract(
    pkg_name,
    description,
    watermark_object,
    source_table,
    key_col,
    target_table,
    source_tag,
    insert_sql,
    source_system=SRC_OLTP,
):
    """Build a numeric-key incremental extract package into a raw.* table."""
    pkg = new_package(
        pkg_name,
        description,
        source_system=source_system,
        connections=(CONN_OLTP, CONN_STAGING),
    )
    start = pkg.add(log_package_start(pkg))
    getwm = pkg.add(get_watermark(object_name=watermark_object))
    read_max = pkg.add(read_max_key("Read Source Max %s" % key_col, source_table, key_col))
    extract = pkg.add(
        ExecuteSql(
            "Extract %s" % watermark_object,
            CONN_STAGING,
            """DECLARE @BatchId bigint = ?;
DECLARE @ExecId bigint = ?;
DECLARE @FromKey bigint = ISNULL(TRY_CAST(? AS bigint), 0);
DECLARE @ToKey bigint = ISNULL(TRY_CAST(? AS bigint), 0);
DECLARE @Reload bit = ?;

IF @Reload = 1
    SET @FromKey = 0;

IF @FromKey = 0
    DELETE FROM %s WHERE SourceSystemCode = N'%s';

%s

DECLARE @cnt int = @@ROWCOUNT;
SELECT @cnt AS RowsRead, @cnt AS RowsInserted;"""
            % (target_table, source_tag, insert_sql),
            parameter_bindings=[
                ("$Package::BatchId", 0, "LONG"),
                ("User::PackageExecutionId", 1, "LONG"),
                ("User::WatermarkFrom", 2, "NVARCHAR"),
                ("User::WatermarkTo", 3, "NVARCHAR"),
                ("$Package::ReloadFullHistory", 4, "BYTE"),
            ],
            result_type="ResultSetType_SingleRow",
            result_bindings=[("0", "User::RowsRead"), ("1", "User::RowsInserted")],
            timeout=1800,
        )
    )
    setwm = pkg.add(set_watermark(watermark_object))
    rc = pkg.add(log_row_count(target_table))
    end = pkg.add(log_package_success())
    pkg.chain(start, getwm, read_max, extract, setwm, rc, end)
    return pkg


def build_ts_extract(
    pkg_name,
    description,
    watermark_object,
    source_table,
    ts_col,
    target_table,
    source_tag,
    insert_sql,
    source_system=SRC_OLTP,
):
    """Build a timestamp-watermark extract package into a raw.* table."""
    pkg = new_package(
        pkg_name,
        description,
        source_system=source_system,
        connections=(CONN_OLTP, CONN_STAGING),
    )
    start = pkg.add(log_package_start(pkg))
    getwm = pkg.add(get_watermark(object_name=watermark_object))
    read_max = pkg.add(read_max_ts("Read Source Max %s" % ts_col, source_table, ts_col))
    extract = pkg.add(
        ExecuteSql(
            "Extract %s" % watermark_object,
            CONN_STAGING,
            """DECLARE @BatchId bigint = ?;
DECLARE @ExecId bigint = ?;
DECLARE @FromTs datetime2 = ISNULL(TRY_CAST(? AS datetime2), CAST('1900-01-01' AS datetime2));
DECLARE @ToTs datetime2 = ISNULL(TRY_CAST(? AS datetime2), SYSUTCDATETIME());
DECLARE @Reload bit = ?;

IF @Reload = 1
    SET @FromTs = CAST('1900-01-01' AS datetime2);

DELETE FROM %s WHERE SourceSystemCode = N'%s';

%s

DECLARE @cnt int = @@ROWCOUNT;
SELECT @cnt AS RowsRead, @cnt AS RowsInserted;"""
            % (target_table, source_tag, insert_sql),
            parameter_bindings=[
                ("$Package::BatchId", 0, "LONG"),
                ("User::PackageExecutionId", 1, "LONG"),
                ("User::WatermarkFrom", 2, "NVARCHAR"),
                ("User::WatermarkTo", 3, "NVARCHAR"),
                ("$Package::ReloadFullHistory", 4, "BYTE"),
            ],
            result_type="ResultSetType_SingleRow",
            result_bindings=[("0", "User::RowsRead"), ("1", "User::RowsInserted")],
            timeout=1800,
        )
    )
    setwm = pkg.add(set_watermark(watermark_object))
    rc = pkg.add(log_row_count(target_table))
    end = pkg.add(log_package_success())
    pkg.chain(start, getwm, read_max, extract, setwm, rc, end)
    return pkg


def build_full_extract(
    pkg_name,
    description,
    label,
    target_table,
    source_tag,
    insert_sql,
    source_system=SRC_OLTP,
):
    """Build a full refresh extract package into a raw.* table."""
    pkg = new_package(
        pkg_name,
        description,
        source_system=source_system,
        connections=(CONN_OLTP, CONN_STAGING),
    )
    start = pkg.add(log_package_start(pkg))
    extract = pkg.add(
        ExecuteSql(
            "Load %s" % label,
            CONN_STAGING,
            """DECLARE @BatchId bigint = ?;
DECLARE @ExecId bigint = ?;

DELETE FROM %s WHERE SourceSystemCode = N'%s';

%s

DECLARE @cnt int = @@ROWCOUNT;
SELECT @cnt AS RowsRead, @cnt AS RowsInserted;"""
            % (target_table, source_tag, insert_sql),
            parameter_bindings=[
                ("$Package::BatchId", 0, "LONG"),
                ("User::PackageExecutionId", 1, "LONG"),
            ],
            result_type="ResultSetType_SingleRow",
            result_bindings=[("0", "User::RowsRead"), ("1", "User::RowsInserted")],
            timeout=1800,
        )
    )
    rc = pkg.add(log_row_count(target_table))
    end = pkg.add(log_package_success())
    pkg.chain(start, extract, rc, end)
    return pkg


# ---------------------------------------------------------------------------
# Sales (7 packages)
# ---------------------------------------------------------------------------


def ext_sql_orders():
    return build_numeric_extract(
        "EXT_SQL_Orders",
        "Numeric-key incremental order header extract from Sales.Orders into raw.SqlOrder.",
        "Sales.Orders",
        "Sales.Orders",
        "OrderID",
        "raw.SqlOrder",
        SRC_OLTP,
        """INSERT INTO raw.SqlOrder (
    OrderID, CustomerID, SalespersonPersonID, PickedByPersonID, ContactPersonID,
    BackorderOrderID, OrderDate, ExpectedDeliveryDate, CustomerPurchaseOrderNumber,
    IsUndersupplyBackordered, SalesChannelCode, SalesTerritoryCode, PromotionCode,
    OrderStatusCode, CurrencyCode, Comments, DeliveryInstructions, InternalComments,
    LastEditedBy, LastEditedWhen, BatchId, PackageExecutionId, LoadedAtUtc,
    SourceSystemCode, SourceRowNumber
)
SELECT
    CAST(o.OrderID AS nvarchar(64)),
    CAST(o.CustomerID AS nvarchar(64)),
    CAST(o.SalespersonPersonID AS nvarchar(64)),
    CAST(o.PickedByPersonID AS nvarchar(64)),
    CAST(o.ContactPersonID AS nvarchar(64)),
    CAST(o.BackorderOrderID AS nvarchar(64)),
    CONVERT(nvarchar(30), o.OrderDate, 23),
    CONVERT(nvarchar(30), o.ExpectedDeliveryDate, 23),
    o.CustomerPurchaseOrderNumber,
    CAST(o.IsUndersupplyBackordered AS nvarchar(10)),
    ISNULL(sc.ChannelCode, N'DIRECT'),
    st.TerritoryCode,
    NULL,
    ISNULL(o.OrderStatusCode, N'OPEN'),
    ISNULL(RTRIM(o.CurrencyCode), N'USD'),
    LEFT(o.Comments, 1000),
    LEFT(o.DeliveryInstructions, 1000),
    LEFT(o.InternalComments, 1000),
    CAST(o.LastEditedBy AS nvarchar(64)),
    CONVERT(nvarchar(30), o.LastEditedWhen, 126),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME(),
    N'WWI_OLTP',
    ROW_NUMBER() OVER (ORDER BY o.OrderID)
FROM WideWorldImporters.Sales.Orders AS o WITH (NOLOCK)
LEFT OUTER JOIN WideWorldImporters.Sales.SalesTerritories AS st WITH (NOLOCK)
    ON st.SalesTerritoryID = o.SalesTerritoryID
LEFT OUTER JOIN WideWorldImporters.Sales.SalesChannels AS sc WITH (NOLOCK)
    ON sc.SalesChannelID = o.SalesChannelID
WHERE o.OrderID > @FromKey AND o.OrderID <= @ToKey;""",
    )


def ext_sql_order_lines():
    return build_numeric_extract(
        "EXT_SQL_OrderLines",
        "Numeric-key incremental order line extract from Sales.OrderLines into raw.SqlOrderLine.",
        "Sales.OrderLines",
        "Sales.OrderLines",
        "OrderLineID",
        "raw.SqlOrderLine",
        SRC_OLTP,
        """INSERT INTO raw.SqlOrderLine (
    OrderLineID, OrderID, StockItemID, Description, PackageTypeID,
    Quantity, UnitPrice, TaxRate, LineDiscountAmount, LineDiscountPercent,
    PromotionLineID, PickedQuantity, PickingCompletedWhen, LineStatusCode,
    LastEditedBy, LastEditedWhen, BatchId, PackageExecutionId, LoadedAtUtc,
    SourceSystemCode, SourceRowNumber
)
SELECT
    CAST(ol.OrderLineID AS nvarchar(64)),
    CAST(ol.OrderID AS nvarchar(64)),
    CAST(ol.StockItemID AS nvarchar(64)),
    ol.Description,
    CAST(ol.PackageTypeID AS nvarchar(64)),
    CAST(ol.Quantity AS nvarchar(64)),
    CAST(ol.UnitPrice AS nvarchar(64)),
    CAST(ol.TaxRate AS nvarchar(64)),
    CAST(ISNULL(ol.DiscountAmount, 0) AS nvarchar(64)),
    CAST(ISNULL(ol.DiscountPercent, 0) AS nvarchar(64)),
    CAST(ol.PromotionID AS nvarchar(64)),
    CAST(ol.PickedQuantity AS nvarchar(64)),
    CONVERT(nvarchar(30), ol.PickingCompletedWhen, 126),
    ISNULL(ol.LineStatusCode, N'OPEN'),
    CAST(ol.LastEditedBy AS nvarchar(64)),
    CONVERT(nvarchar(30), ol.LastEditedWhen, 126),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME(),
    N'WWI_OLTP',
    ROW_NUMBER() OVER (ORDER BY ol.OrderLineID)
FROM WideWorldImporters.Sales.OrderLines AS ol WITH (NOLOCK)
WHERE ol.OrderLineID > @FromKey AND ol.OrderLineID <= @ToKey;""",
    )


def ext_sql_invoices():
    return build_numeric_extract(
        "EXT_SQL_Invoices",
        "Numeric-key incremental invoice header extract from Sales.Invoices into raw.SqlInvoice.",
        "Sales.Invoices",
        "Sales.Invoices",
        "InvoiceID",
        "raw.SqlInvoice",
        SRC_OLTP,
        """INSERT INTO raw.SqlInvoice (
    InvoiceID, CustomerID, BillToCustomerID, OrderID, DeliveryMethodID,
    ContactPersonID, AccountsPersonID, SalespersonPersonID, PackedByPersonID,
    InvoiceDate, CustomerPurchaseOrderNumber, IsCreditNote, CreditNoteReason,
    TotalDryItems, TotalChillerItems, DeliveryRun, RunPosition, CurrencyCode,
    ConfirmedDeliveryTime, ConfirmedReceivedBy, LastEditedBy, LastEditedWhen,
    BatchId, PackageExecutionId, LoadedAtUtc, SourceSystemCode, SourceRowNumber
)
SELECT
    CAST(i.InvoiceID AS nvarchar(64)),
    CAST(i.CustomerID AS nvarchar(64)),
    CAST(i.BillToCustomerID AS nvarchar(64)),
    CAST(i.OrderID AS nvarchar(64)),
    CAST(i.DeliveryMethodID AS nvarchar(64)),
    CAST(i.ContactPersonID AS nvarchar(64)),
    CAST(i.AccountsPersonID AS nvarchar(64)),
    CAST(i.SalespersonPersonID AS nvarchar(64)),
    CAST(i.PackedByPersonID AS nvarchar(64)),
    CONVERT(nvarchar(30), i.InvoiceDate, 23),
    i.CustomerPurchaseOrderNumber,
    CAST(i.IsCreditNote AS nvarchar(10)),
    i.CreditNoteReason,
    CAST(i.TotalDryItems AS nvarchar(64)),
    CAST(i.TotalChillerItems AS nvarchar(64)),
    i.DeliveryRun,
    i.RunPosition,
    ISNULL(RTRIM(i.CurrencyCode), N'USD'),
    CONVERT(nvarchar(30), i.ConfirmedDeliveryTime, 126),
    i.ConfirmedReceivedBy,
    CAST(i.LastEditedBy AS nvarchar(64)),
    CONVERT(nvarchar(30), i.LastEditedWhen, 126),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME(),
    N'WWI_OLTP',
    ROW_NUMBER() OVER (ORDER BY i.InvoiceID)
FROM WideWorldImporters.Sales.Invoices AS i WITH (NOLOCK)
WHERE i.InvoiceID > @FromKey AND i.InvoiceID <= @ToKey;""",
    )


def ext_sql_invoice_lines():
    return build_numeric_extract(
        "EXT_SQL_InvoiceLines",
        "Numeric-key incremental invoice line extract from Sales.InvoiceLines into raw.SqlInvoiceLine.",
        "Sales.InvoiceLines",
        "Sales.InvoiceLines",
        "InvoiceLineID",
        "raw.SqlInvoiceLine",
        SRC_OLTP,
        """INSERT INTO raw.SqlInvoiceLine (
    InvoiceLineID, InvoiceID, StockItemID, Description, PackageTypeID,
    Quantity, UnitPrice, TaxRate, TaxAmount, LineProfit, ExtendedPrice,
    PromotionLineID, CommissionRate, LastEditedBy, LastEditedWhen,
    BatchId, PackageExecutionId, LoadedAtUtc, SourceSystemCode, SourceRowNumber
)
SELECT
    CAST(il.InvoiceLineID AS nvarchar(64)),
    CAST(il.InvoiceID AS nvarchar(64)),
    CAST(il.StockItemID AS nvarchar(64)),
    il.Description,
    CAST(il.PackageTypeID AS nvarchar(64)),
    CAST(il.Quantity AS nvarchar(64)),
    CAST(il.UnitPrice AS nvarchar(64)),
    CAST(il.TaxRate AS nvarchar(64)),
    CAST(il.TaxAmount AS nvarchar(64)),
    CAST(il.LineProfit AS nvarchar(64)),
    CAST(il.ExtendedPrice AS nvarchar(64)),
    NULL,
    NULL,
    CAST(il.LastEditedBy AS nvarchar(64)),
    CONVERT(nvarchar(30), il.LastEditedWhen, 126),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME(),
    N'WWI_OLTP',
    ROW_NUMBER() OVER (ORDER BY il.InvoiceLineID)
FROM WideWorldImporters.Sales.InvoiceLines AS il WITH (NOLOCK)
WHERE il.InvoiceLineID > @FromKey AND il.InvoiceLineID <= @ToKey;""",
    )


def ext_sql_promotions():
    return build_full_extract(
        "EXT_SQL_Promotions",
        "Full extract of Sales.Promotions into raw.SqlOrder (tagged WWI_OLTP_PROMO).",
        "Promotions",
        "raw.SqlOrder",
        "WWI_OLTP_PROMO",
        """INSERT INTO raw.SqlOrder (
    OrderID, PromotionCode, OrderDate, ExpectedDeliveryDate, OrderStatusCode,
    CurrencyCode, Comments, LastEditedBy, LastEditedWhen,
    BatchId, PackageExecutionId, LoadedAtUtc, SourceSystemCode, SourceRowNumber
)
SELECT
    CAST(p.PromotionID AS nvarchar(64)),
    p.PromotionCode,
    CONVERT(nvarchar(30), p.StartDate, 23),
    CONVERT(nvarchar(30), p.EndDate, 23),
    p.PromotionStatus,
    RTRIM(p.BudgetCurrencyCode),
    p.PromotionName,
    CAST(p.LastEditedBy AS nvarchar(64)),
    CONVERT(nvarchar(30), p.LastEditedWhen, 126),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME(),
    N'WWI_OLTP_PROMO',
    ROW_NUMBER() OVER (ORDER BY p.PromotionID)
FROM WideWorldImporters.Sales.Promotions AS p WITH (NOLOCK);""",
    )


def ext_sql_sales_territories():
    return build_full_extract(
        "EXT_SQL_SalesTerritories",
        "Full extract of Sales.SalesTerritories into raw.SqlOrder (tagged WWI_OLTP_TERR).",
        "Sales Territories",
        "raw.SqlOrder",
        "WWI_OLTP_TERR",
        """INSERT INTO raw.SqlOrder (
    OrderID, SalesTerritoryCode, CurrencyCode, OrderStatusCode, Comments,
    LastEditedBy, LastEditedWhen, BatchId, PackageExecutionId, LoadedAtUtc,
    SourceSystemCode, SourceRowNumber
)
SELECT
    CAST(t.SalesTerritoryID AS nvarchar(64)),
    t.TerritoryCode,
    RTRIM(t.ReportingCurrencyCode),
    CASE WHEN t.IsActive = 1 THEN N'ACTIVE' ELSE N'INACTIVE' END,
    t.TerritoryName,
    CAST(t.LastEditedBy AS nvarchar(64)),
    CONVERT(nvarchar(30), t.LastEditedWhen, 126),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME(),
    N'WWI_OLTP_TERR',
    ROW_NUMBER() OVER (ORDER BY t.SalesTerritoryID)
FROM WideWorldImporters.Sales.SalesTerritories AS t WITH (NOLOCK);""",
    )


def ext_sql_customer_segments():
    return build_full_extract(
        "EXT_SQL_CustomerSegments",
        "Full extract of Sales.CustomerSegments into raw.SqlOrder (tagged WWI_OLTP_SEG).",
        "Customer Segments",
        "raw.SqlOrder",
        "WWI_OLTP_SEG",
        """INSERT INTO raw.SqlOrder (
    OrderID, SalesChannelCode, Comments, LastEditedBy, LastEditedWhen,
    BatchId, PackageExecutionId, LoadedAtUtc, SourceSystemCode, SourceRowNumber
)
SELECT
    CAST(s.CustomerSegmentID AS nvarchar(64)),
    s.SegmentCode,
    s.SegmentName,
    CAST(s.LastEditedBy AS nvarchar(64)),
    CONVERT(nvarchar(30), s.LastEditedWhen, 126),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME(),
    N'WWI_OLTP_SEG',
    ROW_NUMBER() OVER (ORDER BY s.CustomerSegmentID)
FROM WideWorldImporters.Sales.CustomerSegments AS s WITH (NOLOCK);""",
    )


# ---------------------------------------------------------------------------
# Warehouse (3 packages)
# ---------------------------------------------------------------------------


def ext_sql_stock_items():
    return build_ts_extract(
        "EXT_SQL_StockItems",
        "Temporal ValidFrom extract of Warehouse.StockItems into raw.SqlStockItem.",
        "Warehouse.StockItems",
        "Warehouse.StockItems",
        "ValidFrom",
        "raw.SqlStockItem",
        SRC_OLTP,
        """INSERT INTO raw.SqlStockItem (
    StockItemID, StockItemName, SupplierID, ColorID, UnitPackageID, OuterPackageID,
    Brand, Size, LeadTimeDays, QuantityPerOuter, IsChillerStock, Barcode,
    TaxRate, UnitPrice, RecommendedRetailPrice, TypicalWeightPerUnit,
    MarketingComments, InternalComments, CustomFields, ErpProductCode,
    LastEditedBy, LastEditedWhen, BatchId, PackageExecutionId, LoadedAtUtc,
    SourceSystemCode, SourceRowNumber
)
SELECT
    CAST(si.StockItemID AS nvarchar(64)),
    si.StockItemName,
    CAST(si.SupplierID AS nvarchar(64)),
    CAST(si.ColorID AS nvarchar(64)),
    CAST(si.UnitPackageID AS nvarchar(64)),
    CAST(si.OuterPackageID AS nvarchar(64)),
    si.Brand,
    si.Size,
    CAST(si.LeadTimeDays AS nvarchar(64)),
    CAST(si.QuantityPerOuter AS nvarchar(64)),
    CAST(si.IsChillerStock AS nvarchar(10)),
    si.Barcode,
    CAST(si.TaxRate AS nvarchar(64)),
    CAST(si.UnitPrice AS nvarchar(64)),
    CAST(si.RecommendedRetailPrice AS nvarchar(64)),
    CAST(si.TypicalWeightPerUnit AS nvarchar(64)),
    LEFT(si.MarketingComments, 1000),
    LEFT(si.InternalComments, 1000),
    LEFT(si.CustomFields, 1000),
    NULL,
    CAST(si.LastEditedBy AS nvarchar(64)),
    CONVERT(nvarchar(30), si.ValidFrom, 126),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME(),
    N'WWI_OLTP',
    ROW_NUMBER() OVER (ORDER BY si.StockItemID)
FROM WideWorldImporters.Warehouse.StockItems AS si WITH (NOLOCK)
WHERE si.ValidFrom <= @ToTs;""",
    )


def ext_sql_stock_movements():
    return build_numeric_extract(
        "EXT_SQL_StockMovements",
        "Numeric-key incremental extract of Warehouse.StockItemTransactions into raw.SqlStockMovement.",
        "Warehouse.StockItemTransactions",
        "Warehouse.StockItemTransactions",
        "StockItemTransactionID",
        "raw.SqlStockMovement",
        SRC_OLTP,
        """INSERT INTO raw.SqlStockMovement (
    StockItemTransactionID, StockItemID, TransactionTypeID, TransactionTypeName,
    CustomerID, InvoiceID, SupplierID, PurchaseOrderID, WarehouseCode, BinCode,
    TransactionOccurredWhen, Quantity, UnitCost, MovementReasonCode,
    LastEditedBy, LastEditedWhen, BatchId, PackageExecutionId, LoadedAtUtc,
    SourceSystemCode, SourceRowNumber
)
SELECT
    CAST(t.StockItemTransactionID AS nvarchar(64)),
    CAST(t.StockItemID AS nvarchar(64)),
    CAST(t.TransactionTypeID AS nvarchar(64)),
    tt.TransactionTypeName,
    CAST(t.CustomerID AS nvarchar(64)),
    CAST(t.InvoiceID AS nvarchar(64)),
    CAST(t.SupplierID AS nvarchar(64)),
    CAST(t.PurchaseOrderID AS nvarchar(64)),
    N'MAIN',
    NULL,
    CONVERT(nvarchar(30), t.TransactionOccurredWhen, 126),
    CAST(t.Quantity AS nvarchar(64)),
    CAST(si.UnitPrice AS nvarchar(64)),
    LEFT(tt.TransactionTypeName, 16),
    CAST(t.LastEditedBy AS nvarchar(64)),
    CONVERT(nvarchar(30), t.LastEditedWhen, 126),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME(),
    N'WWI_OLTP',
    ROW_NUMBER() OVER (ORDER BY t.StockItemTransactionID)
FROM WideWorldImporters.Warehouse.StockItemTransactions AS t WITH (NOLOCK)
LEFT OUTER JOIN WideWorldImporters.Application.TransactionTypes AS tt WITH (NOLOCK)
    ON tt.TransactionTypeID = t.TransactionTypeID
LEFT OUTER JOIN WideWorldImporters.Warehouse.StockItems AS si WITH (NOLOCK)
    ON si.StockItemID = t.StockItemID
WHERE t.StockItemTransactionID > @FromKey AND t.StockItemTransactionID <= @ToKey;""",
    )


def ext_sql_stock_transfers():
    return build_ts_extract(
        "EXT_SQL_StockTransfers",
        "Timestamp-watermark extract of Warehouse.StockTransferLines into raw.SqlStockMovement.",
        "Warehouse.StockTransfers",
        "Warehouse.StockTransferLines",
        "LastEditedWhen",
        "raw.SqlStockMovement",
        "WWI_OLTP_XFER",
        """INSERT INTO raw.SqlStockMovement (
    StockItemTransactionID, StockItemID, TransactionTypeName, WarehouseCode,
    TransactionOccurredWhen, Quantity, UnitCost, MovementReasonCode,
    LastEditedBy, LastEditedWhen, BatchId, PackageExecutionId, LoadedAtUtc,
    SourceSystemCode, SourceRowNumber
)
SELECT
    CAST(stl.StockTransferLineID AS nvarchar(64)),
    CAST(stl.StockItemID AS nvarchar(64)),
    N'TRANSFER',
    CAST(st.FromWarehouseSiteID AS nvarchar(64)),
    CONVERT(nvarchar(30), st.DespatchedWhen, 126),
    CAST(stl.QuantityDespatched AS nvarchar(64)),
    CAST(stl.UnitCostAtDespatch AS nvarchar(64)),
    stl.VarianceReasonCode,
    CAST(stl.LastEditedBy AS nvarchar(64)),
    CONVERT(nvarchar(30), stl.LastEditedWhen, 126),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME(),
    N'WWI_OLTP_XFER',
    ROW_NUMBER() OVER (ORDER BY stl.StockTransferLineID)
FROM WideWorldImporters.Warehouse.StockTransferLines AS stl WITH (NOLOCK)
INNER JOIN WideWorldImporters.Warehouse.StockTransfers AS st WITH (NOLOCK)
    ON st.StockTransferID = stl.StockTransferID
WHERE stl.LastEditedWhen >= @FromTs AND stl.LastEditedWhen <= @ToTs;""",
    )


# ---------------------------------------------------------------------------
# Shipping, Returns & Ecommerce (6 packages)
# ---------------------------------------------------------------------------


def ext_sql_shipments():
    return build_numeric_extract(
        "EXT_SQL_Shipments",
        "Numeric-key incremental extract of Shipping.vw_ShipmentExtract into raw.SqlShipment.",
        "Shipping.Shipments",
        "Shipping.vw_ShipmentExtract",
        "ShipmentID",
        "raw.SqlShipment",
        SRC_OLTP,
        """INSERT INTO raw.SqlShipment (
    ShipmentID, ShipmentReference, InvoiceID, CustomerID, CarrierCode,
    ServiceLevelCode, ShippedWhen, PromisedDeliveryWhen, DeliveredWhen,
    ShipFromWarehouseCode, TotalWeightKg, FreightChargeAmount, FreightCurrencyCode,
    ShipmentStatusCode, LastEditedWhen, BatchId, PackageExecutionId, LoadedAtUtc,
    SourceSystemCode, SourceRowNumber
)
SELECT
    CAST(s.ShipmentID AS nvarchar(64)),
    s.ShipmentReference,
    CAST(s.InvoiceID AS nvarchar(64)),
    CAST(s.CustomerID AS nvarchar(64)),
    s.CarrierCode,
    s.ServiceLevelCode,
    CONVERT(nvarchar(30), s.DespatchedWhen, 126),
    CONVERT(nvarchar(30), s.PromisedDeliveryWhen, 126),
    CONVERT(nvarchar(30), s.DeliveredWhen, 126),
    s.SiteCode,
    CAST(s.TotalGrossWeightKg AS nvarchar(64)),
    CAST(s.FreightChargeAmount AS nvarchar(64)),
    RTRIM(s.FreightCurrencyCode),
    s.ShipmentStatus,
    CONVERT(nvarchar(30), s.ChangedWhen, 126),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME(),
    N'WWI_OLTP',
    ROW_NUMBER() OVER (ORDER BY s.ShipmentID)
FROM WideWorldImporters.Shipping.vw_ShipmentExtract AS s WITH (NOLOCK)
WHERE s.ShipmentID > @FromKey AND s.ShipmentID <= @ToKey;""",
    )


def ext_sql_shipment_lines():
    return build_numeric_extract(
        "EXT_SQL_ShipmentLines",
        "Numeric-key incremental extract of Shipping.ShipmentLines into raw.SqlShipmentLine.",
        "Shipping.ShipmentLines",
        "Shipping.ShipmentLines",
        "ShipmentLineID",
        "raw.SqlShipmentLine",
        SRC_OLTP,
        """INSERT INTO raw.SqlShipmentLine (
    ShipmentLineID, ShipmentID, InvoiceLineID, StockItemID, PackageTypeCode,
    ShippedQuantity, WeightKg, SerialNumbers, LineStatusCode, LastEditedWhen,
    BatchId, PackageExecutionId, LoadedAtUtc, SourceSystemCode, SourceRowNumber
)
SELECT
    CAST(sl.ShipmentLineID AS nvarchar(64)),
    CAST(sl.ShipmentID AS nvarchar(64)),
    CAST(sl.OrderLineID AS nvarchar(64)),
    CAST(sl.StockItemID AS nvarchar(64)),
    CAST(sl.PackagingTypeID AS nvarchar(64)),
    CAST(sl.QuantityShipped AS nvarchar(64)),
    CAST(sl.PackageGrossWeightKg AS nvarchar(64)),
    LEFT(sl.SerialNumberList, 1000),
    sl.LineStatus,
    CONVERT(nvarchar(30), sl.LastEditedWhen, 126),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME(),
    N'WWI_OLTP',
    ROW_NUMBER() OVER (ORDER BY sl.ShipmentLineID)
FROM WideWorldImporters.Shipping.ShipmentLines AS sl WITH (NOLOCK)
WHERE sl.ShipmentLineID > @FromKey AND sl.ShipmentLineID <= @ToKey;""",
    )


def ext_sql_returns():
    return build_ts_extract(
        "EXT_SQL_Returns",
        "Timestamp-watermark extract of Returns.vw_ReturnExtract into raw.SqlReturnLine.",
        "Returns.ReturnLines",
        "Returns.vw_ReturnExtract",
        "ChangedWhen",
        "raw.SqlReturnLine",
        SRC_OLTP,
        """INSERT INTO raw.SqlReturnLine (
    ReturnLineID, ReturnAuthorizationID, RmaNumber, InvoiceLineID, CustomerID,
    StockItemID, ReturnReasonCode, ReturnedQuantity, RestockedQuantity,
    ScrappedQuantity, InspectionResultCode, RestockingFeeAmount, RefundAmount,
    CurrencyCode, ReturnedWhen, ProcessedWhen, LastEditedWhen,
    BatchId, PackageExecutionId, LoadedAtUtc, SourceSystemCode, SourceRowNumber
)
SELECT
    CAST(r.ReturnLineID AS nvarchar(64)),
    CAST(r.ReturnAuthorizationID AS nvarchar(64)),
    r.RmaNumber,
    CAST(r.OriginalInvoiceID AS nvarchar(64)),
    CAST(r.CustomerID AS nvarchar(64)),
    CAST(r.StockItemID AS nvarchar(64)),
    r.ReasonCode,
    CAST(r.QuantityReceived AS nvarchar(64)),
    CAST(r.QuantityAccepted AS nvarchar(64)),
    CAST(r.QuantityScrapped AS nvarchar(64)),
    r.LatestInspectionDisposition,
    CAST(r.RestockingPercent AS nvarchar(64)),
    CAST(r.GrossCreditAmount AS nvarchar(64)),
    RTRIM(r.CreditCurrencyCode),
    CONVERT(nvarchar(30), r.GoodsReceivedWhen, 126),
    CONVERT(nvarchar(30), r.AuthorizedWhen, 126),
    CONVERT(nvarchar(30), r.ChangedWhen, 126),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME(),
    N'WWI_OLTP',
    ROW_NUMBER() OVER (ORDER BY r.ReturnLineID)
FROM WideWorldImporters.Returns.vw_ReturnExtract AS r WITH (NOLOCK)
WHERE r.ChangedWhen >= @FromTs AND r.ChangedWhen <= @ToTs;""",
    )


def ext_sql_credit_notes():
    return build_ts_extract(
        "EXT_SQL_CreditNotes",
        "Timestamp-watermark extract of Returns.vw_CreditNoteExtract into raw.SqlCreditNote.",
        "Returns.CreditNotes",
        "Returns.vw_CreditNoteExtract",
        "ChangedWhen",
        "raw.SqlCreditNote",
        SRC_OLTP,
        """INSERT INTO raw.SqlCreditNote (
    CreditNoteID, CreditNoteNumber, CustomerID, OriginalInvoiceID,
    ReturnAuthorizationID, CreditReasonCode, CreditNoteDate, NetAmount,
    TaxAmount, GrossAmount, CurrencyCode, CreditStatusCode, LastEditedWhen,
    BatchId, PackageExecutionId, LoadedAtUtc, SourceSystemCode, SourceRowNumber
)
SELECT
    CAST(cn.CreditNoteID AS nvarchar(64)),
    cn.CreditNoteNumber,
    CAST(cn.CustomerID AS nvarchar(64)),
    CAST(cn.OriginalInvoiceID AS nvarchar(64)),
    CAST(cn.ReturnAuthorizationID AS nvarchar(64)),
    cn.CreditReasonCode,
    CONVERT(nvarchar(30), cn.IssuedDate, 23),
    CAST(cn.NetAmount AS nvarchar(64)),
    CAST(cn.TaxAmount AS nvarchar(64)),
    CAST(cn.TotalAmount AS nvarchar(64)),
    RTRIM(cn.CurrencyCode),
    cn.CreditNoteStatus,
    CONVERT(nvarchar(30), cn.ChangedWhen, 126),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME(),
    N'WWI_OLTP',
    ROW_NUMBER() OVER (ORDER BY cn.CreditNoteID)
FROM WideWorldImporters.Returns.vw_CreditNoteExtract AS cn WITH (NOLOCK)
WHERE cn.ChangedWhen >= @FromTs AND cn.ChangedWhen <= @ToTs;""",
    )


def ext_sql_web_sessions():
    return build_ts_extract(
        "EXT_SQL_WebSessions",
        "Bounded date-window extract of Ecommerce.WebSessions into raw.SqlWebSession.",
        "Ecommerce.WebSessions",
        "Ecommerce.WebSessions",
        "StartedWhen",
        "raw.SqlWebSession",
        SRC_WEB,
        """INSERT INTO raw.SqlWebSession (
    WebSessionID, CustomerID, AnonymousVisitorKey, SessionStartedWhen, SessionEndedWhen,
    LandingPageUrl, ReferrerUrl, CampaignCode, DeviceCategory, BrowserFamily,
    CountryCode, PageViewCount, ConsentCategories, LastEditedWhen,
    BatchId, PackageExecutionId, LoadedAtUtc, SourceSystemCode, SourceRowNumber
)
SELECT
    CAST(ws.WebSessionID AS nvarchar(64)),
    CAST(ws.CustomerID AS nvarchar(64)),
    CAST(ws.SessionGuid AS nvarchar(64)),
    CONVERT(nvarchar(30), ws.StartedWhen, 126),
    CONVERT(nvarchar(30), ws.EndedWhen, 126),
    ws.LandingPageUrl,
    ws.ReferrerUrl,
    ws.CampaignCode,
    ws.DeviceCategory,
    ws.BrowserFamily,
    RTRIM(ws.CountryISO3),
    CAST(ws.PageViewCount AS nvarchar(64)),
    ws.ConsentStateCode,
    CONVERT(nvarchar(30), ws.StartedWhen, 126),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME(),
    N'WWI_WEB',
    ROW_NUMBER() OVER (ORDER BY ws.WebSessionID)
FROM WideWorldImporters.Ecommerce.WebSessions AS ws WITH (NOLOCK)
WHERE ws.StartedWhen >= @FromTs AND ws.StartedWhen <= @ToTs;""",
        source_system=SRC_WEB,
    )


def ext_sql_loyalty_ledger():
    return build_ts_extract(
        "EXT_SQL_LoyaltyLedger",
        "Timestamp-watermark extract of Loyalty.LoyaltyPointsLedger into raw.SqlLoyaltyLedger.",
        "Loyalty.LoyaltyPointsLedger",
        "Loyalty.LoyaltyPointsLedger",
        "EntryWhen",
        "raw.SqlLoyaltyLedger",
        SRC_OLTP,
        """INSERT INTO raw.SqlLoyaltyLedger (
    LoyaltyLedgerID, LoyaltyMemberID, EntryTypeCode, PointsDelta, PointsBalanceAfter,
    SourceInvoiceID, RedemptionReference, EntryWhen, ExpiryDate, LastEditedWhen,
    BatchId, PackageExecutionId, LoadedAtUtc, SourceSystemCode, SourceRowNumber
)
SELECT
    CAST(l.LoyaltyLedgerID AS nvarchar(64)),
    CAST(l.LoyaltyMemberID AS nvarchar(64)),
    l.EntryTypeCode,
    CAST(l.PointsDelta AS nvarchar(64)),
    CAST(l.PointsRemaining AS nvarchar(64)),
    CAST(l.SourceInvoiceID AS nvarchar(64)),
    l.SourceReference,
    CONVERT(nvarchar(30), l.EntryWhen, 126),
    CONVERT(nvarchar(30), l.ExpiresOnDate, 23),
    CONVERT(nvarchar(30), l.EntryWhen, 126),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME(),
    N'WWI_OLTP',
    ROW_NUMBER() OVER (ORDER BY l.LoyaltyLedgerID)
FROM WideWorldImporters.Loyalty.LoyaltyPointsLedger AS l WITH (NOLOCK)
WHERE l.EntryWhen >= @FromTs AND l.EntryWhen <= @ToTs;""",
    )


# ---------------------------------------------------------------------------
# Ledger Transactions & Application Reference Extracts (6 packages)
# ---------------------------------------------------------------------------


def ext_sql_customer_transactions():
    return build_numeric_extract(
        "EXT_SQL_CustomerTransactions",
        "Numeric-key incremental extract of Sales.CustomerTransactions into raw.SqlInvoice (tagged WWI_OLTP_CUSTTXN).",
        "Sales.CustomerTransactions",
        "Sales.CustomerTransactions",
        "CustomerTransactionID",
        "raw.SqlInvoice",
        "WWI_OLTP_CUSTTXN",
        """INSERT INTO raw.SqlInvoice (
    InvoiceID, CustomerID, OrderID, DeliveryMethodID, InvoiceDate,
    IsCreditNote, CreditNoteReason, CurrencyCode, LastEditedBy, LastEditedWhen,
    BatchId, PackageExecutionId, LoadedAtUtc, SourceSystemCode, SourceRowNumber
)
SELECT
    CAST(ct.CustomerTransactionID AS nvarchar(64)),
    CAST(ct.CustomerID AS nvarchar(64)),
    CAST(ct.InvoiceID AS nvarchar(64)),
    CAST(ct.PaymentMethodID AS nvarchar(64)),
    CONVERT(nvarchar(30), ct.TransactionDate, 23),
    CASE WHEN ct.TransactionAmount < 0 THEN N'1' ELSE N'0' END,
    CAST(ct.TransactionAmount AS nvarchar(64)),
    N'USD',
    CAST(ct.LastEditedBy AS nvarchar(64)),
    CONVERT(nvarchar(30), ct.LastEditedWhen, 126),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME(),
    N'WWI_OLTP_CUSTTXN',
    ROW_NUMBER() OVER (ORDER BY ct.CustomerTransactionID)
FROM WideWorldImporters.Sales.CustomerTransactions AS ct WITH (NOLOCK)
WHERE ct.CustomerTransactionID > @FromKey AND ct.CustomerTransactionID <= @ToKey;""",
    )


def ext_sql_supplier_transactions():
    return build_numeric_extract(
        "EXT_SQL_SupplierTransactions",
        "Numeric-key incremental extract of Purchasing.SupplierTransactions into raw.SqlInvoice (tagged WWI_OLTP_SUPPTXN).",
        "Purchasing.SupplierTransactions",
        "Purchasing.SupplierTransactions",
        "SupplierTransactionID",
        "raw.SqlInvoice",
        "WWI_OLTP_SUPPTXN",
        """INSERT INTO raw.SqlInvoice (
    InvoiceID, CustomerID, OrderID, DeliveryMethodID, InvoiceDate,
    CustomerPurchaseOrderNumber, CreditNoteReason, CurrencyCode, LastEditedBy, LastEditedWhen,
    BatchId, PackageExecutionId, LoadedAtUtc, SourceSystemCode, SourceRowNumber
)
SELECT
    CAST(st.SupplierTransactionID AS nvarchar(64)),
    CAST(st.SupplierID AS nvarchar(64)),
    CAST(st.PurchaseOrderID AS nvarchar(64)),
    CAST(st.PaymentMethodID AS nvarchar(64)),
    CONVERT(nvarchar(30), st.TransactionDate, 23),
    st.SupplierInvoiceNumber,
    CAST(st.TransactionAmount AS nvarchar(64)),
    N'USD',
    CAST(st.LastEditedBy AS nvarchar(64)),
    CONVERT(nvarchar(30), st.LastEditedWhen, 126),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME(),
    N'WWI_OLTP_SUPPTXN',
    ROW_NUMBER() OVER (ORDER BY st.SupplierTransactionID)
FROM WideWorldImporters.Purchasing.SupplierTransactions AS st WITH (NOLOCK)
WHERE st.SupplierTransactionID > @FromKey AND st.SupplierTransactionID <= @ToKey;""",
    )


def ext_sql_people():
    return build_full_extract(
        "EXT_SQL_People",
        "Full extract of Application.People into raw.SqlOrder (tagged WWI_OLTP_PEOPLE).",
        "People",
        "raw.SqlOrder",
        "WWI_OLTP_PEOPLE",
        """INSERT INTO raw.SqlOrder (
    OrderID, Comments, DeliveryInstructions, InternalComments, OrderStatusCode,
    LastEditedBy, LastEditedWhen, BatchId, PackageExecutionId, LoadedAtUtc,
    SourceSystemCode, SourceRowNumber
)
SELECT
    CAST(p.PersonID AS nvarchar(64)),
    p.FullName,
    p.EmailAddress,
    p.LogonName,
    CASE WHEN p.IsEmployee = 1 THEN N'EMPLOYEE' ELSE N'CONTACT' END,
    CAST(p.LastEditedBy AS nvarchar(64)),
    CONVERT(nvarchar(30), p.ValidFrom, 126),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME(),
    N'WWI_OLTP_PEOPLE',
    ROW_NUMBER() OVER (ORDER BY p.PersonID)
FROM WideWorldImporters.Application.People AS p WITH (NOLOCK);""",
    )


def ext_sql_cities():
    return build_full_extract(
        "EXT_SQL_Cities",
        "Full extract of Application.Cities + StateProvinces + Countries into raw.OracleGeography (tagged WWI_OLTP_GEO).",
        "Cities",
        "raw.OracleGeography",
        "WWI_OLTP_GEO",
        """INSERT INTO raw.OracleGeography (
    GEOGRAPHY_ID, CITY_NAME, STATE_PROVINCE_CD, STATE_PROVINCE_NAME,
    COUNTRY_CD, ISO3_CD, COUNTRY_NAME, REGION_CD, POPULATION_NUM, LAST_UPDATE_DT,
    BatchId, PackageExecutionId, LoadedAtUtc, SourceSystemCode, SourceRowNumber
)
SELECT
    CAST(c.CityID AS nvarchar(64)),
    c.CityName,
    LEFT(sp.StateProvinceCode, 16),
    sp.StateProvinceName,
    LEFT(co.IsoAlpha3Code, 16),
    LEFT(co.IsoAlpha3Code, 16),
    co.CountryName,
    LEFT(co.Region, 16),
    CAST(c.LatestRecordedPopulation AS nvarchar(64)),
    CONVERT(nvarchar(30), c.ValidFrom, 126),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME(),
    N'WWI_OLTP_GEO',
    ROW_NUMBER() OVER (ORDER BY c.CityID)
FROM WideWorldImporters.Application.Cities AS c WITH (NOLOCK)
INNER JOIN WideWorldImporters.Application.StateProvinces AS sp WITH (NOLOCK)
    ON sp.StateProvinceID = c.StateProvinceID
INNER JOIN WideWorldImporters.Application.Countries AS co WITH (NOLOCK)
    ON co.CountryID = sp.CountryID;""",
    )


def ext_sql_payment_methods():
    return build_full_extract(
        "EXT_SQL_PaymentMethods",
        "Full extract of Application.PaymentMethods into raw.SqlInvoice (tagged WWI_OLTP_PM).",
        "Payment Methods",
        "raw.SqlInvoice",
        "WWI_OLTP_PM",
        """INSERT INTO raw.SqlInvoice (
    InvoiceID, CreditNoteReason, LastEditedBy, LastEditedWhen,
    BatchId, PackageExecutionId, LoadedAtUtc, SourceSystemCode, SourceRowNumber
)
SELECT
    CAST(pm.PaymentMethodID AS nvarchar(64)),
    pm.PaymentMethodName,
    CAST(pm.LastEditedBy AS nvarchar(64)),
    CONVERT(nvarchar(30), pm.ValidFrom, 126),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME(),
    N'WWI_OLTP_PM',
    ROW_NUMBER() OVER (ORDER BY pm.PaymentMethodID)
FROM WideWorldImporters.Application.PaymentMethods AS pm WITH (NOLOCK);""",
    )


def ext_sql_transaction_types():
    return build_full_extract(
        "EXT_SQL_TransactionTypes",
        "Full extract of Application.TransactionTypes into raw.SqlInvoice (tagged WWI_OLTP_TT).",
        "Transaction Types",
        "raw.SqlInvoice",
        "WWI_OLTP_TT",
        """INSERT INTO raw.SqlInvoice (
    InvoiceID, CreditNoteReason, LastEditedBy, LastEditedWhen,
    BatchId, PackageExecutionId, LoadedAtUtc, SourceSystemCode, SourceRowNumber
)
SELECT
    CAST(tt.TransactionTypeID AS nvarchar(64)),
    tt.TransactionTypeName,
    CAST(tt.LastEditedBy AS nvarchar(64)),
    CONVERT(nvarchar(30), tt.ValidFrom, 126),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME(),
    N'WWI_OLTP_TT',
    ROW_NUMBER() OVER (ORDER BY tt.TransactionTypeID)
FROM WideWorldImporters.Application.TransactionTypes AS tt WITH (NOLOCK);""",
    )


ALL_BUILDERS = [
    ext_sql_orders,
    ext_sql_order_lines,
    ext_sql_invoices,
    ext_sql_invoice_lines,
    ext_sql_promotions,
    ext_sql_sales_territories,
    ext_sql_customer_segments,
    ext_sql_stock_items,
    ext_sql_stock_movements,
    ext_sql_stock_transfers,
    ext_sql_shipments,
    ext_sql_shipment_lines,
    ext_sql_returns,
    ext_sql_credit_notes,
    ext_sql_web_sessions,
    ext_sql_customer_transactions,
    ext_sql_supplier_transactions,
    ext_sql_people,
    ext_sql_cities,
    ext_sql_payment_methods,
    ext_sql_transaction_types,
    ext_sql_loyalty_ledger,
]


def main():
    names = []
    for builder in ALL_BUILDERS:
        pkg = builder()
        names.append(pkg.name)
        pkg.write(os.path.join(HERE, pkg.name + ".dtsx"))
    project.write_project(HERE, PROJECT_NAME, names, PROJECT_CONNECTIONS)
    print("Generated %d packages in %s" % (len(names), HERE))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
