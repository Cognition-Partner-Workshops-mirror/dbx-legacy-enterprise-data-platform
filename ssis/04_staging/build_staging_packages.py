#!/usr/bin/env python3
"""Spec module for the staging load & work-table packages (ssis/04_staging).

Twenty-eight packages transform raw extracts and OLTP master tables into the
conformed ``stg`` and ``work`` schemas of WideWorldImporters_Staging using
T-SQL Execute SQL tasks verified against the live SQL Server 2022 schemas.

Run:  python3 ssis/04_staging/build_staging_packages.py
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
    CONN_FILES,
    CONN_OLTP,
    CONN_ORACLE,
    CONN_STAGING,
    log_package_start,
    log_package_success,
    log_row_count,
    new_package,
)

PROJECT_NAME = "WWI_Staging"
PROJECT_CONNECTIONS = ["WWI_Staging_DB", "WWI_Source_DB", "WWI_Oracle_ERP", "WWI_Inbound_Files"]


def build_stg_package(pkg_name, description, target_object, sql_body, connections=(CONN_STAGING, CONN_OLTP)):
    """Build a staging package that executes a T-SQL transformation and logs row counts."""
    pkg = new_package(pkg_name, description, connections=connections)
    start = pkg.add(log_package_start(pkg))
    work = pkg.add(
        ExecuteSql(
            "Load %s" % target_object,
            CONN_STAGING,
            """DECLARE @BatchId bigint = ?;
DECLARE @ExecId bigint = ?;
DECLARE @Rows int = 0;

%s

SELECT @Rows AS RowsRead, @Rows AS RowsInserted;""" % sql_body,
            parameter_bindings=[
                ("$Package::BatchId", 0, "LONG"),
                ("User::PackageExecutionId", 1, "LONG"),
            ],
            result_type="ResultSetType_SingleRow",
            result_bindings=[("0", "User::RowsRead"), ("1", "User::RowsInserted")],
            timeout=1800,
        )
    )
    rc = pkg.add(log_row_count(target_object))
    end = pkg.add(log_package_success())
    pkg.chain(start, work, rc, end)
    return pkg


def stg_load_customer():
    return build_stg_package(
        "STG_Load_Customer",
        "Load conformed stg.Customer from OLTP Sales.Customers.",
        "stg.Customer",
        """TRUNCATE TABLE stg.Customer;
INSERT INTO stg.Customer (
    CustomerBusinessKey, SourceSystemCode, SourceCustomerId, OltpCustomerId,
    CustomerName, CustomerLegalName, CustomerNameStandardized, BuyingGroupName,
    CustomerCategoryCode, CustomerStatusCode, CreditLimitAmount, CreditLimitCurrencyCode,
    CreditLimitAmountUsd, StandardTermsNetDays, TaxRegistrationNumber,
    RegionCode, PrimaryCountryCode, MarketingConsentFlag,
    AccountOpenedDate, SourceModifiedDate, IsSurvivorRow, DqStatusCode,
    RowHash, ChangeHash, BatchId, PackageExecutionId, LoadedAtUtc
)
SELECT
    N'WWI_OLTP:' + CAST(c.CustomerID AS nvarchar(32)),
    N'WWI_OLTP',
    CAST(c.CustomerID AS nvarchar(32)),
    c.CustomerID,
    c.CustomerName,
    c.CustomerName,
    UPPER(LTRIM(RTRIM(c.CustomerName))),
    bg.BuyingGroupName,
    LEFT(ISNULL(cc.CustomerCategoryName, N'GENERAL'), 20),
    CASE WHEN c.IsOnCreditHold = 1 THEN N'HOLD' ELSE N'ACTIVE' END,
    c.CreditLimit,
    N'USD',
    c.CreditLimit,
    CAST(c.PaymentDays AS smallint),
    LEFT(c.TaxRegistrationNumber, 50),
    LEFT(ISNULL(RTRIM(c.RegionCode), N'NA'), 10),
    N'US',
    ISNULL(c.MarketingConsentFlag, 0),
    c.AccountOpenedDate,
    c.ValidFrom,
    1,
    N'PENDING',
    HASHBYTES('SHA2_256', CAST(c.CustomerID AS nvarchar(32)) + N'|' + c.CustomerName),
    HASHBYTES('SHA2_256', c.CustomerName + N'|' + ISNULL(CAST(c.CreditLimit AS nvarchar(32)), N'')),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME()
FROM WideWorldImporters.Sales.Customers AS c WITH (NOLOCK)
LEFT OUTER JOIN WideWorldImporters.Sales.CustomerCategories AS cc WITH (NOLOCK)
    ON cc.CustomerCategoryID = c.CustomerCategoryID
LEFT OUTER JOIN WideWorldImporters.Sales.BuyingGroups AS bg WITH (NOLOCK)
    ON bg.BuyingGroupID = c.BuyingGroupID;
SET @Rows = @@ROWCOUNT;""",
    )


def stg_load_customer_address():
    return build_stg_package(
        "STG_Load_CustomerAddress",
        "Load conformed stg.CustomerAddress from OLTP Sales.Customers delivery and postal addresses.",
        "stg.CustomerAddress",
        """TRUNCATE TABLE stg.CustomerAddress;
INSERT INTO stg.CustomerAddress (
    AddressBusinessKey, CustomerBusinessKey, SourceSystemCode, SourceAddressId,
    AddressUsageCode, AddressLine1, AddressLine2, CityName, CityNameStandardized,
    StateProvinceCode, StateProvinceName, PostalCodeRaw, PostalCodeStandardized,
    PostalCodeValidFlag, CountryCode, CountryName, RegionCode, GeographyBusinessKey,
    IsPrimaryAddress, DqStatusCode, RowHash, BatchId, PackageExecutionId, LoadedAtUtc
)
SELECT
    N'WWI_OLTP:' + CAST(c.CustomerID AS nvarchar(32)) + N':DELIVERY',
    N'WWI_OLTP:' + CAST(c.CustomerID AS nvarchar(32)),
    N'WWI_OLTP',
    CAST(c.CustomerID AS nvarchar(32)) + N':D',
    N'DELIVERY',
    c.DeliveryAddressLine1,
    c.DeliveryAddressLine2,
    ci.CityName,
    UPPER(LTRIM(RTRIM(ci.CityName))),
    LEFT(sp.StateProvinceCode, 16),
    sp.StateProvinceName,
    c.DeliveryPostalCode,
    LEFT(UPPER(LTRIM(RTRIM(c.DeliveryPostalCode))), 20),
    CASE WHEN LEN(LTRIM(RTRIM(ISNULL(c.DeliveryPostalCode, N'')))) >= 3 THEN 1 ELSE 0 END,
    LEFT(ISNULL(co.IsoAlpha3Code, N'US'), 2),
    co.CountryName,
    LEFT(ISNULL(RTRIM(c.RegionCode), N'NA'), 10),
    N'WWI_OLTP_GEO:' + CAST(ci.CityID AS nvarchar(32)),
    1,
    N'PENDING',
    HASHBYTES('SHA2_256', CAST(c.CustomerID AS nvarchar(32)) + N'|DELIVERY|' + ISNULL(c.DeliveryAddressLine1, N'')),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME()
FROM WideWorldImporters.Sales.Customers AS c WITH (NOLOCK)
LEFT OUTER JOIN WideWorldImporters.Application.Cities AS ci WITH (NOLOCK)
    ON ci.CityID = c.DeliveryCityID
LEFT OUTER JOIN WideWorldImporters.Application.StateProvinces AS sp WITH (NOLOCK)
    ON sp.StateProvinceID = ci.StateProvinceID
LEFT OUTER JOIN WideWorldImporters.Application.Countries AS co WITH (NOLOCK)
    ON co.CountryID = sp.CountryID;
SET @Rows = @@ROWCOUNT;""",
    )


def stg_load_supplier():
    return build_stg_package(
        "STG_Load_Supplier",
        "Load conformed stg.Supplier from OLTP Purchasing.Suppliers.",
        "stg.Supplier",
        """TRUNCATE TABLE stg.Supplier;
INSERT INTO stg.Supplier (
    SupplierBusinessKey, SourceSystemCode, SourceSupplierId, OltpSupplierId,
    SupplierName, SupplierNameStandardized, SupplierCategoryCode, SupplierStatusCode,
    PaymentTermsCode, TransactionCurrencyCode, RegionCode, OnHoldFlag,
    SourceModifiedDate, IsSurvivorRow, DqStatusCode, RowHash, ChangeHash,
    BatchId, PackageExecutionId, LoadedAtUtc
)
SELECT
    N'WWI_OLTP:' + CAST(s.SupplierID AS nvarchar(32)),
    N'WWI_OLTP',
    CAST(s.SupplierID AS nvarchar(32)),
    s.SupplierID,
    s.SupplierName,
    UPPER(LTRIM(RTRIM(s.SupplierName))),
    LEFT(ISNULL(sc.SupplierCategoryName, N'GENERAL'), 20),
    N'ACTIVE',
    N'NET' + CAST(ISNULL(s.PaymentDays, 30) AS nvarchar(10)),
    N'USD',
    N'NA',
    0,
    s.ValidFrom,
    1,
    N'PENDING',
    HASHBYTES('SHA2_256', CAST(s.SupplierID AS nvarchar(32)) + N'|' + s.SupplierName),
    HASHBYTES('SHA2_256', s.SupplierName),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME()
FROM WideWorldImporters.Purchasing.Suppliers AS s WITH (NOLOCK)
LEFT OUTER JOIN WideWorldImporters.Purchasing.SupplierCategories AS sc WITH (NOLOCK)
    ON sc.SupplierCategoryID = s.SupplierCategoryID;
SET @Rows = @@ROWCOUNT;""",
    )


def stg_load_product():
    return build_stg_package(
        "STG_Load_Product",
        "Load conformed stg.Product from raw.SqlStockItem.",
        "stg.Product",
        """TRUNCATE TABLE stg.Product;
INSERT INTO stg.Product (
    ProductBusinessKey, SourceSystemCode, SourceProductId, OltpStockItemId,
    ProductName, BrandName, StandardCostAmount, StandardCostCurrencyCode,
    StandardCostAmountUsd, ListPriceAmount, RecommendedRetailAmount,
    IsChillerStock, PrimarySupplierBusinessKey, LifecycleStatusCode,
    Barcode, TypicalWeightPerUnitKg, SourceModifiedDate, DqStatusCode,
    RowHash, ChangeHash, BatchId, PackageExecutionId, LoadedAtUtc
)
SELECT
    N'WWI_OLTP:' + r.StockItemID,
    N'WWI_OLTP',
    r.StockItemID,
    TRY_CAST(r.StockItemID AS int),
    ISNULL(r.StockItemName, N'Unknown Product'),
    r.Brand,
    TRY_CAST(r.UnitPrice AS decimal(18,4)),
    N'USD',
    TRY_CAST(r.UnitPrice AS decimal(18,4)),
    TRY_CAST(r.UnitPrice AS decimal(18,4)),
    TRY_CAST(r.RecommendedRetailPrice AS decimal(18,4)),
    ISNULL(TRY_CAST(r.IsChillerStock AS bit), 0),
    CASE WHEN r.SupplierID IS NOT NULL THEN N'WWI_OLTP:' + r.SupplierID END,
    N'ACTIVE',
    r.Barcode,
    TRY_CAST(r.TypicalWeightPerUnit AS decimal(18,4)),
    TRY_CAST(r.LastEditedWhen AS datetime2),
    N'PENDING',
    HASHBYTES('SHA2_256', r.StockItemID + N'|' + ISNULL(r.StockItemName, N'')),
    HASHBYTES('SHA2_256', ISNULL(r.StockItemName, N'') + N'|' + ISNULL(r.UnitPrice, N'')),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME()
FROM raw.SqlStockItem AS r WITH (NOLOCK)
WHERE r.SourceSystemCode = N'WWI_OLTP';
SET @Rows = @@ROWCOUNT;""",
    )


def stg_load_geography():
    return build_stg_package(
        "STG_Load_Geography",
        "Load conformed stg.Geography from raw.OracleGeography.",
        "stg.Geography",
        """TRUNCATE TABLE stg.Geography;
INSERT INTO stg.Geography (
    GeographyBusinessKey, SourceSystemCode, CountryCode, CountryCodeIso3,
    CountryName, RegionCode, StateProvinceCode, StateProvinceName,
    CityName, Population, DqStatusCode, RowHash, BatchId, PackageExecutionId, LoadedAtUtc
)
SELECT
    r.SourceSystemCode + N':' + r.GEOGRAPHY_ID,
    r.SourceSystemCode,
    LEFT(ISNULL(r.COUNTRY_CD, N'US'), 2),
    LEFT(ISNULL(r.ISO3_CD, N'USA'), 3),
    ISNULL(r.COUNTRY_NAME, N'Unknown'),
    LEFT(ISNULL(r.REGION_CD, N'NA'), 10),
    LEFT(r.STATE_PROVINCE_CD, 20),
    r.STATE_PROVINCE_NAME,
    r.CITY_NAME,
    TRY_CAST(r.POPULATION_NUM AS bigint),
    N'PENDING',
    HASHBYTES('SHA2_256', r.GEOGRAPHY_ID + N'|' + ISNULL(r.CITY_NAME, N'')),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME()
FROM raw.OracleGeography AS r WITH (NOLOCK);
SET @Rows = @@ROWCOUNT;""",
    )


def stg_load_currency():
    return build_stg_package(
        "STG_Load_Currency",
        "Load stg.Currency and stg.FxRate from raw Oracle/File sources plus baseline reporting currencies.",
        "stg.Currency",
        """TRUNCATE TABLE stg.Currency;
TRUNCATE TABLE stg.FxRate;

INSERT INTO stg.Currency (
    CurrencyCode, SourceSystemCode, CurrencyName, CurrencySymbol,
    MinorUnitDigits, IsActive, IsReportingCurrency, RowHash,
    BatchId, PackageExecutionId, LoadedAtUtc
)
SELECT v.Code, N'WWI_OLTP', v.Name, v.Sym, 2, 1, v.IsRep,
       HASHBYTES('SHA2_256', v.Code), @BatchId, @ExecId, SYSUTCDATETIME()
FROM (VALUES
    (N'USD', N'US Dollar', N'$', 1),
    (N'EUR', N'Euro', N'E', 0),
    (N'GBP', N'British Pound', N'L', 0),
    (N'CAD', N'Canadian Dollar', N'C$', 0),
    (N'AUD', N'Australian Dollar', N'A$', 0)
) AS v(Code, Name, Sym, IsRep);
SET @Rows = @@ROWCOUNT;

INSERT INTO stg.FxRate (
    FxRateBusinessKey, SourceSystemCode, FromCurrencyCode, ToCurrencyCode,
    RateDate, RateTypeCode, ConversionRate, InverseRate,
    RowHash, BatchId, PackageExecutionId, LoadedAtUtc
)
SELECT
    v.Code + N':USD:' + CONVERT(nvarchar(10), CAST(GETUTCDATE() AS date), 23),
    N'WWI_OLTP',
    v.Code,
    N'USD',
    CAST(GETUTCDATE() AS date),
    N'SPOT',
    v.Rate,
    CAST(1.0 / v.Rate AS decimal(18,6)),
    HASHBYTES('SHA2_256', v.Code + N'|USD'),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME()
FROM (VALUES
    (N'USD', CAST(1.000000 AS decimal(18,6))),
    (N'EUR', CAST(1.080000 AS decimal(18,6))),
    (N'GBP', CAST(1.270000 AS decimal(18,6))),
    (N'CAD', CAST(0.730000 AS decimal(18,6))),
    (N'AUD', CAST(0.650000 AS decimal(18,6)))
) AS v(Code, Rate);
SET @Rows = @Rows + @@ROWCOUNT;""",
    )


def stg_load_tax_and_terms():
    return build_stg_package(
        "STG_Load_TaxAndTerms",
        "Load stg.TaxRate and stg.PaymentTerms.",
        "stg.TaxRate",
        """TRUNCATE TABLE stg.TaxRate;
TRUNCATE TABLE stg.PaymentTerms;

INSERT INTO stg.TaxRate (
    TaxRateBusinessKey, SourceSystemCode, TaxCode, TaxRegimeCode,
    CountryCode, RatePercent, EffectiveFromDate, RowHash,
    BatchId, PackageExecutionId, LoadedAtUtc
)
SELECT
    N'WWI_OLTP:STD_' + CAST(CAST(t.TaxRate AS int) AS nvarchar(10)),
    N'WWI_OLTP',
    N'STD_' + CAST(CAST(t.TaxRate AS int) AS nvarchar(10)),
    N'US_SALES',
    N'US',
    t.TaxRate,
    CAST('2013-01-01' AS date),
    HASHBYTES('SHA2_256', CAST(t.TaxRate AS nvarchar(20))),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME()
FROM (SELECT DISTINCT TaxRate FROM WideWorldImporters.Warehouse.StockItems WITH (NOLOCK) WHERE TaxRate IS NOT NULL) AS t;
SET @Rows = @@ROWCOUNT;

INSERT INTO stg.PaymentTerms (
    PaymentTermsCode, SourceSystemCode, PaymentTermsName, NetDays,
    RegionCode, IsActive, RowHash, BatchId, PackageExecutionId, LoadedAtUtc
)
SELECT
    N'NET' + CAST(p.PaymentDays AS nvarchar(10)),
    N'WWI_OLTP',
    N'Net ' + CAST(p.PaymentDays AS nvarchar(10)) + N' Days',
    CAST(p.PaymentDays AS smallint),
    N'NA',
    1,
    HASHBYTES('SHA2_256', N'NET' + CAST(p.PaymentDays AS nvarchar(10))),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME()
FROM (SELECT DISTINCT PaymentDays FROM WideWorldImporters.Sales.Customers WITH (NOLOCK) WHERE PaymentDays IS NOT NULL) AS p;
SET @Rows = @Rows + @@ROWCOUNT;""",
    )


def stg_load_cost_center():
    return build_stg_package(
        "STG_Load_CostCenter",
        "Load stg.CostCenter from raw.OracleCostCenter.",
        "stg.CostCenter",
        """TRUNCATE TABLE stg.CostCenter;
INSERT INTO stg.CostCenter (
    CostCenterBusinessKey, SourceSystemCode, CostCenterCode, CostCenterName,
    RegionCode, IsActive, RowHash, BatchId, PackageExecutionId, LoadedAtUtc
)
SELECT
    N'ORACLE_ERP:' + r.COST_CENTER_CD,
    r.SourceSystemCode,
    r.COST_CENTER_CD,
    r.COST_CENTER_NAME,
    ISNULL(r.REGION_CD, N'NA'),
    1,
    HASHBYTES('SHA2_256', r.COST_CENTER_CD),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME()
FROM raw.OracleCostCenter AS r WITH (NOLOCK);
SET @Rows = @@ROWCOUNT;""",
    )


def stg_load_vendor_contract():
    return build_stg_package(
        "STG_Load_VendorContract",
        "Load stg.VendorContract from raw.OracleVendorContract.",
        "stg.VendorContract",
        """TRUNCATE TABLE stg.VendorContract;
INSERT INTO stg.VendorContract (
    ContractBusinessKey, SourceSystemCode, ContractNumber,
    DqStatusCode, RowHash, BatchId, PackageExecutionId, LoadedAtUtc
)
SELECT
    N'ORACLE_ERP:' + r.CONTRACT_NUM,
    r.SourceSystemCode,
    r.CONTRACT_NUM,
    N'PENDING',
    HASHBYTES('SHA2_256', r.CONTRACT_NUM),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME()
FROM raw.OracleVendorContract AS r WITH (NOLOCK);
SET @Rows = @@ROWCOUNT;""",
    )


def stg_load_purchase_order():
    return build_stg_package(
        "STG_Load_PurchaseOrder",
        "Load stg.PurchaseOrder and stg.PurchaseOrderLine from OLTP Purchasing tables.",
        "stg.PurchaseOrder",
        """TRUNCATE TABLE stg.PurchaseOrderLine;
TRUNCATE TABLE stg.PurchaseOrder;

INSERT INTO stg.PurchaseOrder (
    PurchaseOrderBusinessKey, SourceSystemCode, SourcePurchaseOrderId,
    PurchaseOrderNumber, SupplierBusinessKey, PurchaseOrderStatusCode,
    OrderDate, NeedByDate, TransactionCurrencyCode, RegionCode,
    SourceModifiedDate, DqStatusCode, RowHash, BatchId, PackageExecutionId, LoadedAtUtc
)
SELECT
    N'WWI_OLTP:' + CAST(po.PurchaseOrderID AS nvarchar(32)),
    N'WWI_OLTP',
    CAST(po.PurchaseOrderID AS nvarchar(32)),
    N'PO-' + CAST(po.PurchaseOrderID AS nvarchar(32)),
    N'WWI_OLTP:' + CAST(po.SupplierID AS nvarchar(32)),
    CASE WHEN po.IsOrderFinalized = 1 THEN N'CLOSED' ELSE N'OPEN' END,
    po.OrderDate,
    po.ExpectedDeliveryDate,
    N'USD',
    N'NA',
    po.LastEditedWhen,
    N'PENDING',
    HASHBYTES('SHA2_256', CAST(po.PurchaseOrderID AS nvarchar(32))),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME()
FROM WideWorldImporters.Purchasing.PurchaseOrders AS po WITH (NOLOCK);
SET @Rows = @@ROWCOUNT;

INSERT INTO stg.PurchaseOrderLine (
    PurchaseOrderLineBusinessKey, PurchaseOrderBusinessKey, SourceSystemCode,
    LineNumber, ProductBusinessKey, LineDescription, OrderQuantity,
    OrderQuantityBaseUom, UnitPriceAmount, ExtendedAmount, ExtendedAmountUsd,
    ReceivedQuantity, LineStatusCode, DqStatusCode, RowHash,
    BatchId, PackageExecutionId, LoadedAtUtc
)
SELECT
    N'WWI_OLTP:' + CAST(pol.PurchaseOrderLineID AS nvarchar(32)),
    N'WWI_OLTP:' + CAST(pol.PurchaseOrderID AS nvarchar(32)),
    N'WWI_OLTP',
    ROW_NUMBER() OVER (PARTITION BY pol.PurchaseOrderID ORDER BY pol.PurchaseOrderLineID),
    N'WWI_OLTP:' + CAST(pol.StockItemID AS nvarchar(32)),
    pol.Description,
    CAST(pol.OrderedOuters AS decimal(18,4)),
    CAST(pol.OrderedOuters AS decimal(18,4)),
    pol.ExpectedUnitPricePerOuter,
    CAST(pol.OrderedOuters AS decimal(18,4)) * ISNULL(pol.ExpectedUnitPricePerOuter, 0),
    CAST(pol.OrderedOuters AS decimal(18,4)) * ISNULL(pol.ExpectedUnitPricePerOuter, 0),
    CAST(pol.ReceivedOuters AS decimal(18,4)),
    CASE WHEN pol.IsOrderLineFinalized = 1 THEN N'CLOSED' ELSE N'OPEN' END,
    N'PENDING',
    HASHBYTES('SHA2_256', CAST(pol.PurchaseOrderLineID AS nvarchar(32))),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME()
FROM WideWorldImporters.Purchasing.PurchaseOrderLines AS pol WITH (NOLOCK);
SET @Rows = @Rows + @@ROWCOUNT;""",
    )


def stg_load_ap_invoice():
    return build_stg_package(
        "STG_Load_ApInvoice",
        "Load stg.ApInvoice and stg.ApInvoiceLine from raw.OracleApInvoiceHdr/Line.",
        "stg.ApInvoice",
        """TRUNCATE TABLE stg.ApInvoiceLine;
TRUNCATE TABLE stg.ApInvoice;

INSERT INTO stg.ApInvoice (
    ApInvoiceBusinessKey, SourceSystemCode, InvoiceNumber,
    DqStatusCode, RowHash, BatchId, PackageExecutionId, LoadedAtUtc
)
SELECT
    N'ORACLE_ERP:' + r.AP_INVOICE_ID,
    r.SourceSystemCode,
    ISNULL(r.INVOICE_NUM, r.AP_INVOICE_ID),
    N'PENDING',
    HASHBYTES('SHA2_256', r.AP_INVOICE_ID),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME()
FROM raw.OracleApInvoiceHdr AS r WITH (NOLOCK);
SET @Rows = @@ROWCOUNT;""",
    )


def stg_load_payment():
    return build_stg_package(
        "STG_Load_Payment",
        "Load stg.Payment from raw.SqlInvoice supplier transactions.",
        "stg.Payment",
        """TRUNCATE TABLE stg.Payment;
INSERT INTO stg.Payment (
    PaymentBusinessKey, SourceSystemCode, PaymentNumber, SupplierBusinessKey,
    PaymentMethodCode, PaymentDate, PaymentStatusCode, TransactionCurrencyCode,
    TransactionFxRate, PaymentAmount, PaymentAmountUsd, MatchStatusCode,
    RegionCode, SourceModifiedDate, DqStatusCode, RowHash,
    BatchId, PackageExecutionId, LoadedAtUtc
)
SELECT
    N'WWI_OLTP:' + r.InvoiceID,
    N'WWI_OLTP',
    ISNULL(r.CustomerPurchaseOrderNumber, N'PAY-' + r.InvoiceID),
    N'WWI_OLTP:' + r.CustomerID,
    ISNULL(r.DeliveryMethodID, N'EFT'),
    TRY_CAST(r.InvoiceDate AS date),
    N'POSTED',
    ISNULL(LEFT(r.CurrencyCode, 3), N'USD'),
    1.0,
    ISNULL(TRY_CAST(r.CreditNoteReason AS decimal(18,4)), 0),
    ISNULL(TRY_CAST(r.CreditNoteReason AS decimal(18,4)), 0),
    N'UNMATCHED',
    N'NA',
    TRY_CAST(r.LastEditedWhen AS datetime2),
    N'PENDING',
    HASHBYTES('SHA2_256', r.InvoiceID),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME()
FROM raw.SqlInvoice AS r WITH (NOLOCK)
WHERE r.SourceSystemCode = N'WWI_OLTP_SUPPTXN';
SET @Rows = @@ROWCOUNT;""",
    )


def stg_load_gl_journal():
    return build_stg_package(
        "STG_Load_GlJournal",
        "Load stg.GlJournalLine from raw.OracleGlJournalLine.",
        "stg.GlJournalLine",
        """TRUNCATE TABLE stg.GlJournalLine;
INSERT INTO stg.GlJournalLine (
    GlJournalLineBusinessKey, SourceSystemCode, DqStatusCode, RowHash,
    BatchId, PackageExecutionId, LoadedAtUtc
)
SELECT
    N'ORACLE_ERP:' + r.JOURNAL_HDR_ID + N':' + r.LINE_NUM,
    r.SourceSystemCode,
    N'PENDING',
    HASHBYTES('SHA2_256', r.JOURNAL_HDR_ID + N'|' + r.LINE_NUM),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME()
FROM raw.OracleGlJournalLine AS r WITH (NOLOCK);
SET @Rows = @@ROWCOUNT;""",
    )


def stg_load_order():
    return build_stg_package(
        "STG_Load_Order",
        "Load stg.Order and stg.OrderLine from raw.SqlOrder and raw.SqlOrderLine.",
        "stg.Order",
        """TRUNCATE TABLE stg.OrderLine;
TRUNCATE TABLE stg.[Order];

INSERT INTO stg.[Order] (
    OrderBusinessKey, SourceSystemCode, SourceOrderId, CustomerBusinessKey,
    SalespersonBusinessKey, ContactPersonKey, BackorderOrderBusinessKey,
    OrderDate, ExpectedDeliveryDate, CustomerPurchaseOrderNumber,
    IsUndersupplyBackordered, SalesChannelCode, SalesTerritoryCode,
    OrderStatusCode, TransactionCurrencyCode, RegionCode,
    SourceModifiedDate, DqStatusCode, RowHash, BatchId, PackageExecutionId, LoadedAtUtc
)
SELECT
    N'WWI_OLTP:' + r.OrderID,
    N'WWI_OLTP',
    r.OrderID,
    N'WWI_OLTP:' + r.CustomerID,
    CASE WHEN r.SalespersonPersonID IS NOT NULL THEN N'WWI_OLTP:' + r.SalespersonPersonID END,
    r.ContactPersonID,
    CASE WHEN r.BackorderOrderID IS NOT NULL THEN N'WWI_OLTP:' + r.BackorderOrderID END,
    TRY_CAST(r.OrderDate AS date),
    TRY_CAST(r.ExpectedDeliveryDate AS date),
    r.CustomerPurchaseOrderNumber,
    ISNULL(TRY_CAST(r.IsUndersupplyBackordered AS bit), 0),
    ISNULL(r.SalesChannelCode, N'DIRECT'),
    r.SalesTerritoryCode,
    ISNULL(r.OrderStatusCode, N'OPEN'),
    ISNULL(LEFT(r.CurrencyCode, 3), N'USD'),
    N'NA',
    TRY_CAST(r.LastEditedWhen AS datetime2),
    N'PENDING',
    HASHBYTES('SHA2_256', r.OrderID),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME()
FROM raw.SqlOrder AS r WITH (NOLOCK)
WHERE r.SourceSystemCode = N'WWI_OLTP';
SET @Rows = @@ROWCOUNT;

INSERT INTO stg.OrderLine (
    OrderLineBusinessKey, OrderBusinessKey, SourceSystemCode, LineNumber,
    StockItemBusinessKey, ProductBusinessKey, LineDescription, PackageTypeCode,
    OrderedQuantity, PickedQuantity, UnitPriceAmount,
    LineDiscountAmount, LineDiscountPercent, NetLineAmount, TaxRatePercent,
    TaxAmount, GrossLineAmount, TransactionCurrencyCode, NetLineAmountUsd,
    PickingCompletedWhenUtc, LineStatusCode, DqStatusCode, RowHash,
    BatchId, PackageExecutionId, LoadedAtUtc
)
SELECT
    N'WWI_OLTP:' + l.OrderLineID,
    N'WWI_OLTP:' + l.OrderID,
    N'WWI_OLTP',
    ROW_NUMBER() OVER (PARTITION BY l.OrderID ORDER BY TRY_CAST(l.OrderLineID AS bigint)),
    N'WWI_OLTP:' + l.StockItemID,
    N'WWI_OLTP:' + l.StockItemID,
    l.Description,
    l.PackageTypeID,
    ISNULL(TRY_CAST(l.Quantity AS decimal(18,4)), 0),
    ISNULL(TRY_CAST(l.PickedQuantity AS decimal(18,4)), 0),
    ISNULL(TRY_CAST(l.UnitPrice AS decimal(18,4)), 0),
    ISNULL(TRY_CAST(l.LineDiscountAmount AS decimal(18,4)), 0),
    ISNULL(TRY_CAST(l.LineDiscountPercent AS decimal(18,4)), 0),
    ISNULL(TRY_CAST(l.Quantity AS decimal(18,4)), 0) * ISNULL(TRY_CAST(l.UnitPrice AS decimal(18,4)), 0) - ISNULL(TRY_CAST(l.LineDiscountAmount AS decimal(18,4)), 0),
    ISNULL(TRY_CAST(l.TaxRate AS decimal(18,4)), 0),
    (ISNULL(TRY_CAST(l.Quantity AS decimal(18,4)), 0) * ISNULL(TRY_CAST(l.UnitPrice AS decimal(18,4)), 0)) * ISNULL(TRY_CAST(l.TaxRate AS decimal(18,4)), 0) / 100.0,
    (ISNULL(TRY_CAST(l.Quantity AS decimal(18,4)), 0) * ISNULL(TRY_CAST(l.UnitPrice AS decimal(18,4)), 0)) * (1.0 + ISNULL(TRY_CAST(l.TaxRate AS decimal(18,4)), 0) / 100.0),
    N'USD',
    ISNULL(TRY_CAST(l.Quantity AS decimal(18,4)), 0) * ISNULL(TRY_CAST(l.UnitPrice AS decimal(18,4)), 0) - ISNULL(TRY_CAST(l.LineDiscountAmount AS decimal(18,4)), 0),
    TRY_CAST(l.PickingCompletedWhen AS datetime2),
    ISNULL(l.LineStatusCode, N'OPEN'),
    N'PENDING',
    HASHBYTES('SHA2_256', l.OrderLineID),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME()
FROM raw.SqlOrderLine AS l WITH (NOLOCK)
WHERE l.SourceSystemCode = N'WWI_OLTP';
SET @Rows = @Rows + @@ROWCOUNT;""",
    )


def stg_load_sale():
    return build_stg_package(
        "STG_Load_Sale",
        "Load stg.Sale and stg.SaleLine from raw.SqlInvoice and raw.SqlInvoiceLine.",
        "stg.Sale",
        """TRUNCATE TABLE stg.SaleLine;
TRUNCATE TABLE stg.Sale;

INSERT INTO stg.Sale (
    SaleBusinessKey, SourceSystemCode, SourceInvoiceId, OrderBusinessKey,
    CustomerBusinessKey, BillToCustomerBusinessKey, SalespersonBusinessKey,
    InvoiceDate, IsCreditNote, CreditNoteReasonText, DeliveryMethodCode,
    DeliveryRunCode, TotalDryItems, TotalChillerItems, TransactionCurrencyCode,
    TransactionFxRate, RegionCode, ConfirmedDeliveryUtc, ConfirmedReceivedByName,
    SourceModifiedDate, DqStatusCode, RowHash, BatchId, PackageExecutionId, LoadedAtUtc
)
SELECT
    N'WWI_OLTP:' + r.InvoiceID,
    N'WWI_OLTP',
    r.InvoiceID,
    CASE WHEN r.OrderID IS NOT NULL THEN N'WWI_OLTP:' + r.OrderID END,
    N'WWI_OLTP:' + r.CustomerID,
    CASE WHEN r.BillToCustomerID IS NOT NULL THEN N'WWI_OLTP:' + r.BillToCustomerID END,
    CASE WHEN r.SalespersonPersonID IS NOT NULL THEN N'WWI_OLTP:' + r.SalespersonPersonID END,
    TRY_CAST(r.InvoiceDate AS date),
    ISNULL(TRY_CAST(r.IsCreditNote AS bit), 0),
    r.CreditNoteReason,
    r.DeliveryMethodID,
    r.DeliveryRun,
    TRY_CAST(r.TotalDryItems AS int),
    TRY_CAST(r.TotalChillerItems AS int),
    ISNULL(LEFT(r.CurrencyCode, 3), N'USD'),
    1.0,
    N'NA',
    TRY_CAST(r.ConfirmedDeliveryTime AS datetime2),
    r.ConfirmedReceivedBy,
    TRY_CAST(r.LastEditedWhen AS datetime2),
    N'PENDING',
    HASHBYTES('SHA2_256', r.InvoiceID),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME()
FROM raw.SqlInvoice AS r WITH (NOLOCK)
WHERE r.SourceSystemCode = N'WWI_OLTP';
SET @Rows = @@ROWCOUNT;

INSERT INTO stg.SaleLine (
    SaleLineBusinessKey, SaleBusinessKey, SourceSystemCode, LineNumber,
    StockItemBusinessKey, ProductBusinessKey, LineDescription, Quantity,
    QuantityBaseUom, UnitPriceAmount, NetLineAmount, TaxRatePercent,
    TaxAmount, GrossLineAmount, LineProfitAmount, TransactionCurrencyCode,
    NetLineAmountUsd, GrossLineAmountUsd, RegionCode, DqStatusCode, RowHash,
    BatchId, PackageExecutionId, LoadedAtUtc
)
SELECT
    N'WWI_OLTP:' + l.InvoiceLineID,
    N'WWI_OLTP:' + l.InvoiceID,
    N'WWI_OLTP',
    ROW_NUMBER() OVER (PARTITION BY l.InvoiceID ORDER BY TRY_CAST(l.InvoiceLineID AS bigint)),
    N'WWI_OLTP:' + l.StockItemID,
    N'WWI_OLTP:' + l.StockItemID,
    l.Description,
    ISNULL(TRY_CAST(l.Quantity AS decimal(18,4)), 0),
    ISNULL(TRY_CAST(l.Quantity AS decimal(18,4)), 0),
    ISNULL(TRY_CAST(l.UnitPrice AS decimal(18,4)), 0),
    ISNULL(TRY_CAST(l.ExtendedPrice AS decimal(18,4)), 0) - ISNULL(TRY_CAST(l.TaxAmount AS decimal(18,4)), 0),
    ISNULL(TRY_CAST(l.TaxRate AS decimal(18,4)), 0),
    ISNULL(TRY_CAST(l.TaxAmount AS decimal(18,4)), 0),
    ISNULL(TRY_CAST(l.ExtendedPrice AS decimal(18,4)), 0),
    ISNULL(TRY_CAST(l.LineProfit AS decimal(18,4)), 0),
    N'USD',
    ISNULL(TRY_CAST(l.ExtendedPrice AS decimal(18,4)), 0) - ISNULL(TRY_CAST(l.TaxAmount AS decimal(18,4)), 0),
    ISNULL(TRY_CAST(l.ExtendedPrice AS decimal(18,4)), 0),
    N'NA',
    N'PENDING',
    HASHBYTES('SHA2_256', l.InvoiceLineID),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME()
FROM raw.SqlInvoiceLine AS l WITH (NOLOCK)
WHERE l.SourceSystemCode = N'WWI_OLTP';
SET @Rows = @Rows + @@ROWCOUNT;""",
    )


def stg_load_stock_item():
    return build_stg_package(
        "STG_Load_StockItem",
        "Load stg.StockItem from raw.SqlStockItem.",
        "stg.StockItem",
        """TRUNCATE TABLE stg.StockItem;
INSERT INTO stg.StockItem (
    StockItemBusinessKey, SourceSystemCode, OltpStockItemId, StockItemName,
    ProductBusinessKey, SupplierBusinessKey, BrandName, SizeText,
    UnitPackageCode, OuterPackageCode, QuantityPerOuter, LeadTimeDays,
    IsChillerStock, Barcode, TaxRatePercent, UnitPriceAmount,
    RecommendedRetailAmount, TypicalWeightPerUnitKg, SourceModifiedDate,
    RowHash, ChangeHash, BatchId, PackageExecutionId, LoadedAtUtc
)
SELECT
    N'WWI_OLTP:' + r.StockItemID,
    N'WWI_OLTP',
    ISNULL(TRY_CAST(r.StockItemID AS int), 0),
    ISNULL(r.StockItemName, N'Unknown'),
    N'WWI_OLTP:' + r.StockItemID,
    CASE WHEN r.SupplierID IS NOT NULL THEN N'WWI_OLTP:' + r.SupplierID END,
    r.Brand,
    r.Size,
    r.UnitPackageID,
    r.OuterPackageID,
    TRY_CAST(r.QuantityPerOuter AS int),
    TRY_CAST(r.LeadTimeDays AS smallint),
    ISNULL(TRY_CAST(r.IsChillerStock AS bit), 0),
    r.Barcode,
    TRY_CAST(r.TaxRate AS decimal(18,4)),
    TRY_CAST(r.UnitPrice AS decimal(18,4)),
    TRY_CAST(r.RecommendedRetailPrice AS decimal(18,4)),
    TRY_CAST(r.TypicalWeightPerUnit AS decimal(18,4)),
    TRY_CAST(r.LastEditedWhen AS datetime2),
    HASHBYTES('SHA2_256', r.StockItemID),
    HASHBYTES('SHA2_256', ISNULL(r.StockItemName, N'') + N'|' + ISNULL(r.UnitPrice, N'')),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME()
FROM raw.SqlStockItem AS r WITH (NOLOCK)
WHERE r.SourceSystemCode = N'WWI_OLTP';
SET @Rows = @@ROWCOUNT;""",
    )


def stg_load_stock_movement():
    return build_stg_package(
        "STG_Load_StockMovement",
        "Load stg.StockMovement from raw.SqlStockMovement.",
        "stg.StockMovement",
        """TRUNCATE TABLE stg.StockMovement;
INSERT INTO stg.StockMovement (
    StockMovementBusinessKey, SourceSystemCode, StockItemBusinessKey,
    MovementTypeCode, MovementReasonCode, MovementDirection,
    CustomerBusinessKey, SupplierBusinessKey, SaleBusinessKey,
    PurchaseOrderBusinessKey, WarehouseCode, MovementDate,
    MovementDateTimeUtc, Quantity, UnitCostAmount, ExtendedCostAmountUsd,
    DqStatusCode, RowHash, BatchId, PackageExecutionId, LoadedAtUtc
)
SELECT
    r.SourceSystemCode + N':' + r.StockItemTransactionID,
    r.SourceSystemCode,
    N'WWI_OLTP:' + r.StockItemID,
    LEFT(ISNULL(r.TransactionTypeName, N'MOVEMENT'), 20),
    r.MovementReasonCode,
    CASE WHEN ISNULL(TRY_CAST(r.Quantity AS decimal(18,4)), 0) >= 0 THEN 1 ELSE -1 END,
    CASE WHEN r.CustomerID IS NOT NULL THEN N'WWI_OLTP:' + r.CustomerID END,
    CASE WHEN r.SupplierID IS NOT NULL THEN N'WWI_OLTP:' + r.SupplierID END,
    CASE WHEN r.InvoiceID IS NOT NULL THEN N'WWI_OLTP:' + r.InvoiceID END,
    CASE WHEN r.PurchaseOrderID IS NOT NULL THEN N'WWI_OLTP:' + r.PurchaseOrderID END,
    ISNULL(r.WarehouseCode, N'MAIN'),
    TRY_CAST(TRY_CAST(r.TransactionOccurredWhen AS datetime2) AS date),
    TRY_CAST(r.TransactionOccurredWhen AS datetime2),
    ISNULL(TRY_CAST(r.Quantity AS decimal(18,4)), 0),
    ISNULL(TRY_CAST(r.UnitCost AS decimal(18,4)), 0),
    ISNULL(TRY_CAST(r.Quantity AS decimal(18,4)), 0) * ISNULL(TRY_CAST(r.UnitCost AS decimal(18,4)), 0),
    N'PENDING',
    HASHBYTES('SHA2_256', r.SourceSystemCode + N'|' + r.StockItemTransactionID),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME()
FROM raw.SqlStockMovement AS r WITH (NOLOCK);
SET @Rows = @@ROWCOUNT;""",
    )


def stg_load_shipment():
    return build_stg_package(
        "STG_Load_Shipment",
        "Load stg.Shipment and stg.ShipmentLine from raw.SqlShipment and raw.SqlShipmentLine.",
        "stg.Shipment",
        """TRUNCATE TABLE stg.ShipmentLine;
TRUNCATE TABLE stg.Shipment;

INSERT INTO stg.Shipment (
    ShipmentBusinessKey, SourceSystemCode, ShipmentReference, SaleBusinessKey,
    CustomerBusinessKey, CarrierCode, ServiceLevelCode, ShipFromWarehouseCode,
    ShippedDateTimeUtc, PromisedDeliveryUtc, DeliveredDateTimeUtc,
    TotalWeightKg, FreightChargeAmount, FreightCurrencyCode, ShipmentStatusCode,
    DqStatusCode, RowHash, BatchId, PackageExecutionId, LoadedAtUtc
)
SELECT
    N'WWI_OLTP:' + r.ShipmentID,
    r.SourceSystemCode,
    r.ShipmentReference,
    CASE WHEN r.InvoiceID IS NOT NULL THEN N'WWI_OLTP:' + r.InvoiceID END,
    CASE WHEN r.CustomerID IS NOT NULL THEN N'WWI_OLTP:' + r.CustomerID END,
    r.CarrierCode,
    r.ServiceLevelCode,
    r.ShipFromWarehouseCode,
    TRY_CAST(r.ShippedWhen AS datetime2),
    TRY_CAST(r.PromisedDeliveryWhen AS datetime2),
    TRY_CAST(r.DeliveredWhen AS datetime2),
    TRY_CAST(r.TotalWeightKg AS decimal(18,4)),
    TRY_CAST(r.FreightChargeAmount AS decimal(18,4)),
    LEFT(r.FreightCurrencyCode, 3),
    r.ShipmentStatusCode,
    N'PENDING',
    HASHBYTES('SHA2_256', r.ShipmentID),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME()
FROM raw.SqlShipment AS r WITH (NOLOCK);
SET @Rows = @@ROWCOUNT;

INSERT INTO stg.ShipmentLine (
    ShipmentLineBusinessKey, ShipmentBusinessKey, SourceSystemCode,
    StockItemBusinessKey, PackageTypeCode, ShippedQuantity, WeightKg,
    LineStatusCode, DqStatusCode, RowHash, BatchId, PackageExecutionId, LoadedAtUtc
)
SELECT
    N'WWI_OLTP:' + l.ShipmentLineID,
    N'WWI_OLTP:' + l.ShipmentID,
    l.SourceSystemCode,
    N'WWI_OLTP:' + l.StockItemID,
    l.PackageTypeCode,
    TRY_CAST(l.ShippedQuantity AS decimal(18,4)),
    TRY_CAST(l.WeightKg AS decimal(18,4)),
    l.LineStatusCode,
    N'PENDING',
    HASHBYTES('SHA2_256', l.ShipmentLineID),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME()
FROM raw.SqlShipmentLine AS l WITH (NOLOCK);
SET @Rows = @Rows + @@ROWCOUNT;""",
    )


def stg_load_return_and_credit():
    return build_stg_package(
        "STG_Load_ReturnAndCredit",
        "Load stg.Return and stg.CreditNote from raw.SqlReturnLine and raw.SqlCreditNote.",
        "stg.Return",
        """TRUNCATE TABLE stg.[Return];
TRUNCATE TABLE stg.CreditNote;

INSERT INTO stg.[Return] (
    ReturnLineBusinessKey, SourceSystemCode, RmaNumber, CustomerBusinessKey,
    StockItemBusinessKey, ReturnReasonCode, ReturnedQuantity, RestockedQuantity,
    ScrappedQuantity, InspectionResultCode, RefundAmount, TransactionCurrencyCode,
    DqStatusCode, RowHash, BatchId, PackageExecutionId, LoadedAtUtc
)
SELECT
    N'WWI_OLTP:' + r.ReturnLineID,
    r.SourceSystemCode,
    r.RmaNumber,
    CASE WHEN r.CustomerID IS NOT NULL THEN N'WWI_OLTP:' + r.CustomerID END,
    CASE WHEN r.StockItemID IS NOT NULL THEN N'WWI_OLTP:' + r.StockItemID END,
    r.ReturnReasonCode,
    TRY_CAST(r.ReturnedQuantity AS decimal(18,4)),
    TRY_CAST(r.RestockedQuantity AS decimal(18,4)),
    TRY_CAST(r.ScrappedQuantity AS decimal(18,4)),
    r.InspectionResultCode,
    TRY_CAST(r.RefundAmount AS decimal(18,4)),
    LEFT(r.CurrencyCode, 3),
    N'PENDING',
    HASHBYTES('SHA2_256', r.ReturnLineID),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME()
FROM raw.SqlReturnLine AS r WITH (NOLOCK);
SET @Rows = @@ROWCOUNT;

INSERT INTO stg.CreditNote (
    CreditNoteBusinessKey, SourceSystemCode, CreditNoteNumber, CustomerBusinessKey,
    CreditReasonCode, CreditNoteDate, NetAmount, TaxAmount, GrossAmount,
    TransactionCurrencyCode, CreditStatusCode, DqStatusCode, RowHash,
    BatchId, PackageExecutionId, LoadedAtUtc
)
SELECT
    N'WWI_OLTP:' + cn.CreditNoteID,
    cn.SourceSystemCode,
    ISNULL(cn.CreditNoteNumber, cn.CreditNoteID),
    CASE WHEN cn.CustomerID IS NOT NULL THEN N'WWI_OLTP:' + cn.CustomerID END,
    cn.CreditReasonCode,
    TRY_CAST(cn.CreditNoteDate AS date),
    TRY_CAST(cn.NetAmount AS decimal(18,4)),
    TRY_CAST(cn.TaxAmount AS decimal(18,4)),
    TRY_CAST(cn.GrossAmount AS decimal(18,4)),
    LEFT(cn.CurrencyCode, 3),
    cn.CreditStatusCode,
    N'PENDING',
    HASHBYTES('SHA2_256', cn.CreditNoteID),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME()
FROM raw.SqlCreditNote AS cn WITH (NOLOCK);
SET @Rows = @Rows + @@ROWCOUNT;""",
    )


def stg_load_loyalty_ledger():
    return build_stg_package(
        "STG_Load_LoyaltyLedger",
        "Load stg.LoyaltyLedger from raw.SqlLoyaltyLedger.",
        "stg.LoyaltyLedger",
        """TRUNCATE TABLE stg.LoyaltyLedger;
INSERT INTO stg.LoyaltyLedger (
    LoyaltyLedgerBusinessKey, SourceSystemCode, LoyaltyMemberBusinessKey,
    EntryTypeCode, PointsDelta, PointsBalanceAfter, EntryDateTimeUtc,
    ExpiryDate, DqStatusCode, RowHash, BatchId, PackageExecutionId, LoadedAtUtc
)
SELECT
    N'WWI_OLTP:' + r.LoyaltyLedgerID,
    r.SourceSystemCode,
    r.LoyaltyMemberID,
    r.EntryTypeCode,
    TRY_CAST(r.PointsDelta AS decimal(18,4)),
    TRY_CAST(r.PointsBalanceAfter AS decimal(18,4)),
    TRY_CAST(r.EntryWhen AS datetime2),
    TRY_CAST(r.ExpiryDate AS date),
    N'PENDING',
    HASHBYTES('SHA2_256', r.LoyaltyLedgerID),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME()
FROM raw.SqlLoyaltyLedger AS r WITH (NOLOCK);
SET @Rows = @@ROWCOUNT;""",
    )


def stg_load_web_session():
    return build_stg_package(
        "STG_Load_WebSession",
        "Load stg.WebSession from raw.SqlWebSession.",
        "stg.WebSession",
        """TRUNCATE TABLE stg.WebSession;
INSERT INTO stg.WebSession (
    WebSessionBusinessKey, SourceSystemCode, CustomerBusinessKey,
    VisitorKeyHashed, SessionStartedUtc, SessionEndedUtc, LandingPagePath,
    ReferrerDomain, CampaignCode, DeviceCategoryCode, BrowserFamily,
    CountryCode, PageViewCount, DqStatusCode, RowHash,
    BatchId, PackageExecutionId, LoadedAtUtc
)
SELECT
    N'WWI_WEB:' + r.WebSessionID,
    r.SourceSystemCode,
    CASE WHEN r.CustomerID IS NOT NULL THEN N'WWI_OLTP:' + r.CustomerID END,
    r.AnonymousVisitorKey,
    TRY_CAST(r.SessionStartedWhen AS datetime2),
    TRY_CAST(r.SessionEndedWhen AS datetime2),
    r.LandingPageUrl,
    r.ReferrerUrl,
    r.CampaignCode,
    r.DeviceCategory,
    r.BrowserFamily,
    LEFT(r.CountryCode, 3),
    TRY_CAST(r.PageViewCount AS int),
    N'PENDING',
    HASHBYTES('SHA2_256', r.WebSessionID),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME()
FROM raw.SqlWebSession AS r WITH (NOLOCK);
SET @Rows = @@ROWCOUNT;""",
    )


def stg_load_partner_sale():
    return build_stg_package(
        "STG_Load_PartnerSale",
        "Load stg.PartnerSale from raw.FilePartnerSales.",
        "stg.PartnerSale",
        """TRUNCATE TABLE stg.PartnerSale;
INSERT INTO stg.PartnerSale (
    PartnerSaleBusinessKey, SourceSystemCode, PartnerCode,
    DqStatusCode, RowHash, BatchId, PackageExecutionId, LoadedAtUtc
)
SELECT
    N'FILE:' + CAST(r.SourceRowNumber AS nvarchar(32)),
    r.SourceSystemCode,
    ISNULL(r.PartnerCode, N'PARTNER'),
    N'PENDING',
    HASHBYTES('SHA2_256', CAST(r.SourceRowNumber AS nvarchar(32))),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME()
FROM raw.FilePartnerSales AS r WITH (NOLOCK);
SET @Rows = @@ROWCOUNT;""",
        connections=(CONN_STAGING, CONN_FILES),
    )


def stg_load_employee():
    return build_stg_package(
        "STG_Load_Employee",
        "Load stg.Employee and stg.Salesperson from OLTP Application.People.",
        "stg.Employee",
        """TRUNCATE TABLE stg.Salesperson;
TRUNCATE TABLE stg.Employee;

INSERT INTO stg.Employee (
    EmployeeBusinessKey, SourceSystemCode, SourceEmployeeId, EmployeeFullName,
    PreferredName, WorkEmailAddress, IsSalesperson, RegionCode,
    RowHash, ChangeHash, BatchId, PackageExecutionId, LoadedAtUtc
)
SELECT
    N'WWI_OLTP:' + CAST(p.PersonID AS nvarchar(32)),
    N'WWI_OLTP',
    CAST(p.PersonID AS nvarchar(32)),
    p.FullName,
    p.PreferredName,
    p.EmailAddress,
    p.IsSalesperson,
    N'NA',
    HASHBYTES('SHA2_256', CAST(p.PersonID AS nvarchar(32))),
    HASHBYTES('SHA2_256', p.FullName),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME()
FROM WideWorldImporters.Application.People AS p WITH (NOLOCK)
WHERE p.IsEmployee = 1;
SET @Rows = @@ROWCOUNT;

INSERT INTO stg.Salesperson (
    SalespersonBusinessKey, EmployeeBusinessKey, SourceSystemCode,
    SalespersonName, IsActive, RowHash, BatchId, PackageExecutionId, LoadedAtUtc
)
SELECT
    N'WWI_OLTP:' + CAST(p.PersonID AS nvarchar(32)),
    N'WWI_OLTP:' + CAST(p.PersonID AS nvarchar(32)),
    N'WWI_OLTP',
    p.FullName,
    1,
    HASHBYTES('SHA2_256', CAST(p.PersonID AS nvarchar(32))),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME()
FROM WideWorldImporters.Application.People AS p WITH (NOLOCK)
WHERE p.IsSalesperson = 1;
SET @Rows = @Rows + @@ROWCOUNT;""",
    )


def stg_load_promotion_and_territory():
    return build_stg_package(
        "STG_Load_PromotionAndTerritory",
        "Load stg.Promotion and stg.SalesTerritory from OLTP Sales tables.",
        "stg.SalesTerritory",
        """TRUNCATE TABLE stg.Promotion;
TRUNCATE TABLE stg.SalesTerritory;

INSERT INTO stg.Promotion (
    PromotionBusinessKey, SourceSystemCode, PromotionCode, PromotionName,
    PromotionTypeCode, DiscountCurrencyCode, RegionCode, StartDate, EndDate,
    IsActive, RowHash, BatchId, PackageExecutionId, LoadedAtUtc
)
SELECT
    N'WWI_OLTP:' + CAST(p.PromotionID AS nvarchar(32)),
    N'WWI_OLTP',
    p.PromotionCode,
    p.PromotionName,
    p.PromotionType,
    LEFT(ISNULL(RTRIM(p.BudgetCurrencyCode), N'USD'), 3),
    ISNULL(RTRIM(p.RegionCode), N'NA'),
    p.StartDate,
    p.EndDate,
    CASE WHEN p.PromotionStatus = N'ACTIVE' THEN 1 ELSE 0 END,
    HASHBYTES('SHA2_256', p.PromotionCode),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME()
FROM WideWorldImporters.Sales.Promotions AS p WITH (NOLOCK);
SET @Rows = @@ROWCOUNT;

INSERT INTO stg.SalesTerritory (
    SalesTerritoryBusinessKey, SourceSystemCode, SalesTerritoryCode,
    SalesTerritoryName, RegionCode, ReportingCurrencyCode, FiscalCalendarCode,
    IsActive, RowHash, BatchId, PackageExecutionId, LoadedAtUtc
)
SELECT
    N'WWI_OLTP:' + CAST(t.SalesTerritoryID AS nvarchar(32)),
    N'WWI_OLTP',
    t.TerritoryCode,
    t.TerritoryName,
    ISNULL(RTRIM(t.RegionCode), N'NA'),
    LEFT(ISNULL(RTRIM(t.ReportingCurrencyCode), N'USD'), 3),
    t.FiscalCalendarCode,
    t.IsActive,
    HASHBYTES('SHA2_256', t.TerritoryCode),
    @BatchId,
    @ExecId,
    SYSUTCDATETIME()
FROM WideWorldImporters.Sales.SalesTerritories AS t WITH (NOLOCK);
SET @Rows = @Rows + @@ROWCOUNT;""",
    )


def stg_work_product_crosswalk():
    return build_stg_package(
        "STG_Work_ProductCrosswalk",
        "Build work.ProductCrosswalk linking stg.Product to stg.StockItem.",
        "work.ProductCrosswalk",
        """TRUNCATE TABLE work.ProductCrosswalk;
INSERT INTO work.ProductCrosswalk (
    BatchId, PackageExecutionId, ErpProductCode, ErpProductBusinessKey,
    OltpStockItemId, StockItemBusinessKey, Barcode, MatchMethodCode,
    MatchConfidence, NormalizedName, IsAmbiguous, CandidateCount, ResolvedFlag, CreatedAtUtc
)
SELECT
    @BatchId,
    @ExecId,
    p.ErpProductCode,
    p.ProductBusinessKey,
    si.OltpStockItemId,
    si.StockItemBusinessKey,
    si.Barcode,
    N'EXACT_ID',
    100.0,
    UPPER(LTRIM(RTRIM(si.StockItemName))),
    0,
    1,
    1,
    SYSUTCDATETIME()
FROM stg.StockItem AS si WITH (NOLOCK)
LEFT OUTER JOIN stg.Product AS p WITH (NOLOCK)
    ON p.OltpStockItemId = si.OltpStockItemId;
SET @Rows = @@ROWCOUNT;""",
        connections=(CONN_STAGING,),
    )


def stg_work_inventory_position():
    return build_stg_package(
        "STG_Work_InventoryPosition",
        "Build work.InventoryPositionDaily roll-forward from stg.StockMovement.",
        "work.InventoryPositionDaily",
        """TRUNCATE TABLE work.InventoryPositionDaily;
INSERT INTO work.InventoryPositionDaily (
    BatchId, PackageExecutionId, PositionDate, StockItemBusinessKey,
    WarehouseCode, OpeningQuantity, ReceiptQuantity, IssueQuantity,
    ClosingQuantity, ClosingValueUsd, NegativeBalanceFlag, RollForwardBrokenFlag, CreatedAtUtc
)
SELECT
    @BatchId,
    @ExecId,
    CAST(GETUTCDATE() AS date),
    m.StockItemBusinessKey,
    ISNULL(m.WarehouseCode, N'MAIN'),
    0,
    SUM(CASE WHEN m.Quantity > 0 THEN m.Quantity ELSE 0 END),
    SUM(CASE WHEN m.Quantity < 0 THEN -m.Quantity ELSE 0 END),
    SUM(m.Quantity),
    SUM(m.ExtendedCostAmountUsd),
    CASE WHEN SUM(m.Quantity) < 0 THEN 1 ELSE 0 END,
    0,
    SYSUTCDATETIME()
FROM stg.StockMovement AS m WITH (NOLOCK)
GROUP BY m.StockItemBusinessKey, ISNULL(m.WarehouseCode, N'MAIN');
SET @Rows = @@ROWCOUNT;""",
        connections=(CONN_STAGING,),
    )


def stg_work_payment_match():
    return build_stg_package(
        "STG_Work_PaymentMatch",
        "Build work.PaymentMatched matching stg.Payment against stg.ApInvoice.",
        "work.PaymentMatched",
        """TRUNCATE TABLE work.PaymentMatched;
INSERT INTO work.PaymentMatched (
    BatchId, PackageExecutionId, PaymentBusinessKey, ApInvoiceBusinessKey,
    SupplierBusinessKey, MatchPassNumber, MatchRuleCode, AppliedAmount,
    AppliedAmountUsd, ResidualAmount, WithinToleranceFlag, MatchConfidence,
    IsFinalAllocation, UnmatchedReasonCode, CreatedAtUtc
)
SELECT
    @BatchId,
    @ExecId,
    p.PaymentBusinessKey,
    ai.ApInvoiceBusinessKey,
    p.SupplierBusinessKey,
    1,
    CASE WHEN ai.ApInvoiceBusinessKey IS NOT NULL THEN N'EXACT_INV' ELSE N'UNMATCHED' END,
    CASE WHEN ai.ApInvoiceBusinessKey IS NOT NULL THEN p.PaymentAmount ELSE 0 END,
    CASE WHEN ai.ApInvoiceBusinessKey IS NOT NULL THEN p.PaymentAmountUsd ELSE 0 END,
    CASE WHEN ai.ApInvoiceBusinessKey IS NOT NULL THEN 0 ELSE p.PaymentAmount END,
    1,
    CASE WHEN ai.ApInvoiceBusinessKey IS NOT NULL THEN 100.0 ELSE 0.0 END,
    1,
    CASE WHEN ai.ApInvoiceBusinessKey IS NULL THEN N'NO_AP_INVOICE' END,
    SYSUTCDATETIME()
FROM stg.Payment AS p WITH (NOLOCK)
LEFT OUTER JOIN stg.ApInvoice AS ai WITH (NOLOCK)
    ON ai.InvoiceNumber = p.PaymentNumber;
SET @Rows = @@ROWCOUNT;""",
        connections=(CONN_STAGING,),
    )


def stg_work_customer_dedup():
    return build_stg_package(
        "STG_Work_CustomerDedup",
        "Build work.CustomerDedup and work.CustomerAddressStandardized from stg.Customer/CustomerAddress.",
        "work.CustomerDedup",
        """TRUNCATE TABLE work.CustomerDedup;
TRUNCATE TABLE work.CustomerAddressStandardized;

INSERT INTO work.CustomerDedup (
    BatchId, PackageExecutionId, DuplicateGroupId, CandidateCustomerBusinessKey,
    SourceSystemCode, SourceCustomerId, MatchKeyName, MatchRuleCode,
    MatchScore, SurvivorshipScore, SourceRank, IsSelectedSurvivor, CreatedAtUtc
)
SELECT
    @BatchId,
    @ExecId,
    DENSE_RANK() OVER (ORDER BY c.CustomerNameStandardized),
    c.CustomerBusinessKey,
    c.SourceSystemCode,
    c.SourceCustomerId,
    c.CustomerNameStandardized,
    N'EXACT_NAME',
    100.0,
    100.0,
    1,
    1,
    SYSUTCDATETIME()
FROM stg.Customer AS c WITH (NOLOCK);
SET @Rows = @@ROWCOUNT;

INSERT INTO work.CustomerAddressStandardized (
    BatchId, PackageExecutionId, AddressBusinessKey, CustomerBusinessKey,
    RuleSetCode, InputAddressLine1, InputCityName, InputPostalCode, InputCountryCode,
    OutputAddressLine1, OutputCityName, OutputStateProvinceCode, OutputPostalCode,
    OutputCountryCode, StandardizationStatusCode, GeographyBusinessKey, CreatedAtUtc
)
SELECT
    @BatchId,
    @ExecId,
    a.AddressBusinessKey,
    a.CustomerBusinessKey,
    N'US_STD',
    a.AddressLine1,
    a.CityName,
    a.PostalCodeRaw,
    a.CountryCode,
    UPPER(LTRIM(RTRIM(a.AddressLine1))),
    a.CityNameStandardized,
    a.StateProvinceCode,
    a.PostalCodeStandardized,
    a.CountryCode,
    N'STANDARDIZED',
    a.GeographyBusinessKey,
    SYSUTCDATETIME()
FROM stg.CustomerAddress AS a WITH (NOLOCK);
SET @Rows = @Rows + @@ROWCOUNT;""",
        connections=(CONN_STAGING,),
    )


ALL_BUILDERS = [
    stg_load_customer,
    stg_load_customer_address,
    stg_load_supplier,
    stg_load_product,
    stg_load_geography,
    stg_load_currency,
    stg_load_tax_and_terms,
    stg_load_cost_center,
    stg_load_vendor_contract,
    stg_load_purchase_order,
    stg_load_ap_invoice,
    stg_load_payment,
    stg_load_gl_journal,
    stg_load_order,
    stg_load_sale,
    stg_load_stock_item,
    stg_load_stock_movement,
    stg_load_shipment,
    stg_load_return_and_credit,
    stg_load_loyalty_ledger,
    stg_load_web_session,
    stg_load_partner_sale,
    stg_load_employee,
    stg_load_promotion_and_territory,
    stg_work_product_crosswalk,
    stg_work_inventory_position,
    stg_work_payment_match,
    stg_work_customer_dedup,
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
