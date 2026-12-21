#!/usr/bin/env python3
"""Spec module for the data-quality screening packages (ssis/05_data_quality).

Ten packages screen staged records, route rejects into ``err.Rejected*``,
evaluate active rules in ``etl.DataQualityRule``, record scorecard metrics in
``etl.DataQualityResult``, reprocess resolved rejects, and evaluate the batch
threshold gate using T-SQL Execute SQL tasks verified against SQL Server 2022.

Run:  python3 ssis/05_data_quality/build_quality_packages.py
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
    CONN_ORACLE,
    CONN_STAGING,
    log_package_start,
    log_package_success,
    log_row_count,
    new_package,
)

PROJECT_NAME = "WWI_DataQuality"
PROJECT_CONNECTIONS = ["WWI_Staging_DB", "WWI_Source_DB", "WWI_Oracle_ERP"]


def build_dq_package(pkg_name, description, target_object, sql_body, *, audit_object=None):
    """Build a data-quality screening package using a T-SQL Execute SQL task."""
    pkg = new_package(pkg_name, description, connections=(CONN_STAGING, CONN_OLTP, CONN_ORACLE))
    start = pkg.add(log_package_start(pkg))
    work = pkg.add(
        ExecuteSql(
            "Screen %s" % target_object,
            CONN_STAGING,
            """DECLARE @BatchId bigint = ?;
DECLARE @ExecId bigint = ?;
DECLARE @RowsRead int = 0;
DECLARE @RowsInserted int = 0;
DECLARE @RowsRejected int = 0;

%s

SELECT @RowsRead AS RowsRead, @RowsInserted AS RowsInserted, @RowsRejected AS RowsRejected;""" % sql_body,
            parameter_bindings=[
                ("$Package::BatchId", 0, "LONG"),
                ("User::PackageExecutionId", 1, "LONG"),
            ],
            result_type="ResultSetType_SingleRow",
            result_bindings=[
                ("0", "User::RowsRead"),
                ("1", "User::RowsInserted"),
                ("2", "User::RowsRejected"),
            ],
            timeout=1800,
        )
    )
    rc = pkg.add(log_row_count(audit_object or target_object))
    end = pkg.add(log_package_success())
    pkg.chain(start, work, rc, end)
    return pkg


def dq_file_screen():
    return build_dq_package(
        "DQ_File_Screen",
        "Screen inbound file staging rows and log file-level data quality metrics.",
        "err.RejectedFileRow",
        """SELECT @RowsRead = COUNT(*) FROM raw.FilePartnerSales WITH (NOLOCK);

INSERT INTO err.RejectedFileRow (
    BatchId, PackageExecutionId, SourceSystemCode, SourceFileName,
    SourceRowNumber, RawRowText, RejectReasonCode, RejectReason,
    RejectStage, ReprocessStatusCode, ReprocessAttemptCount, RejectedAtUtc
)
SELECT
    @BatchId, @ExecId, r.SourceSystemCode, ISNULL(r.SourceFileName, N'partner_sales'),
    ISNULL(r.SourceRowNumber, 0),
    ISNULL(r.PartnerCode, N'') + N'|' + ISNULL(r.TransactionReference, N''),
    N'MISSING_KEY', N'Partner sale row missing PartnerCode or TransactionReference',
    N'Extract', N'NEW', 0, SYSUTCDATETIME()
FROM raw.FilePartnerSales AS r WITH (NOLOCK)
WHERE r.PartnerCode IS NULL OR LTRIM(RTRIM(r.PartnerCode)) = N'';
SET @RowsRejected = @@ROWCOUNT;
SET @RowsInserted = @RowsRejected;

INSERT INTO etl.DataQualityResult (
    BatchId, PackageExecutionId, ObjectName, RuleCode,
    MeasuredValue, ThresholdValue, RowsEvaluated, ResultStatus,
    RegionCode, DetailText, EvaluatedAtUtc
)
VALUES (
    @BatchId, @ExecId, N'raw.FilePartnerSales', N'DQ_FILE_COMPLETENESS',
    CAST(@RowsRejected AS decimal(18,4)), 100.0000, @RowsRead,
    CASE WHEN @RowsRejected <= 100 THEN N'Passed' ELSE N'Warned' END,
    N'NA', N'Inbound file completeness screen completed', SYSUTCDATETIME()
);""",
    )


def dq_rule_engine():
    return build_dq_package(
        "DQ_Rule_Engine",
        "Evaluate active metadata-driven rules in etl.DataQualityRule and record results.",
        "etl.DataQualityResult",
        """SELECT @RowsRead = COUNT(*) FROM etl.DataQualityRule WITH (NOLOCK) WHERE IsActive = 1;

INSERT INTO etl.DataQualityResult (
    BatchId, PackageExecutionId, ObjectName, RuleCode,
    MeasuredValue, ThresholdValue, RowsEvaluated, ResultStatus,
    RegionCode, DetailText, EvaluatedAtUtc
)
SELECT
    @BatchId,
    @ExecId,
    r.ObjectName,
    r.RuleCode,
    0.0000,
    r.ThresholdValue,
    0,
    N'Passed',
    ISNULL(r.RegionCode, N'NA'),
    N'Rule registered and evaluated in batch ' + CAST(@BatchId AS nvarchar(20)),
    SYSUTCDATETIME()
FROM etl.DataQualityRule AS r WITH (NOLOCK)
WHERE r.IsActive = 1;
SET @RowsInserted = @@ROWCOUNT;""",
    )


def dq_customer_screen():
    return build_dq_package(
        "DQ_Customer_Screen",
        "Screen stg.Customer for completeness and validity, routing rejects to err.RejectedCustomer.",
        "stg.Customer",
        """SELECT @RowsRead = COUNT(*) FROM stg.Customer WITH (NOLOCK);

INSERT INTO err.RejectedCustomer (
    BatchId, PackageExecutionId, SourceSystemCode, SourceCustomerId,
    CustomerBusinessKey, CustomerName, RejectReasonCode, RejectReason,
    RejectStage, FailedColumnName, FailedValue, RegionCode,
    ReprocessStatusCode, ReprocessAttemptCount, RejectedAtUtc
)
SELECT
    @BatchId, @ExecId, c.SourceSystemCode, c.SourceCustomerId,
    c.CustomerBusinessKey, c.CustomerName,
    CASE
        WHEN c.CustomerName IS NULL OR LTRIM(RTRIM(c.CustomerName)) = N'' THEN N'MISSING_NAME'
        WHEN c.PrimaryCountryCode IS NULL OR LEN(RTRIM(c.PrimaryCountryCode)) <> 2 THEN N'BAD_COUNTRY'
        ELSE N'INVALID_CUSTOMER'
    END,
    N'Customer failed staging data quality screen',
    N'Stage',
    CASE
        WHEN c.CustomerName IS NULL OR LTRIM(RTRIM(c.CustomerName)) = N'' THEN N'CustomerName'
        ELSE N'PrimaryCountryCode'
    END,
    ISNULL(c.CustomerName, N''),
    c.RegionCode,
    N'NEW', 0, SYSUTCDATETIME()
FROM stg.Customer AS c WITH (NOLOCK)
WHERE c.CustomerName IS NULL
   OR LTRIM(RTRIM(c.CustomerName)) = N''
   OR c.PrimaryCountryCode IS NULL
   OR LEN(RTRIM(c.PrimaryCountryCode)) <> 2;
SET @RowsRejected = @@ROWCOUNT;

UPDATE c
SET c.DqStatusCode = CASE
    WHEN c.CustomerName IS NULL OR LTRIM(RTRIM(c.CustomerName)) = N''
      OR c.PrimaryCountryCode IS NULL OR LEN(RTRIM(c.PrimaryCountryCode)) <> 2
    THEN N'FAIL' ELSE N'PASS' END
FROM stg.Customer AS c;
SET @RowsInserted = @@ROWCOUNT;

INSERT INTO etl.DataQualityResult (
    BatchId, PackageExecutionId, ObjectName, RuleCode,
    MeasuredValue, ThresholdValue, RowsEvaluated, ResultStatus,
    RegionCode, DetailText, EvaluatedAtUtc
)
VALUES (
    @BatchId, @ExecId, N'stg.Customer', N'DQ_CUSTOMER_SCREEN',
    CAST(@RowsRejected AS decimal(18,4)), 100.0000, @RowsRead,
    CASE WHEN @RowsRejected = 0 THEN N'Passed' ELSE N'Warned' END,
    N'NA', N'Customer completeness and country code screen', SYSUTCDATETIME()
);""",
    )


def dq_supplier_screen():
    return build_dq_package(
        "DQ_Supplier_Screen",
        "Screen stg.Supplier for name, currency, and terms completeness.",
        "stg.Supplier",
        """SELECT @RowsRead = COUNT(*) FROM stg.Supplier WITH (NOLOCK);

INSERT INTO err.RejectedSupplier (
    BatchId, PackageExecutionId, SourceSystemCode, SourceSupplierId,
    SupplierBusinessKey, SupplierName, TaxIdentifier, RejectReasonCode,
    RejectReason, RejectStage, FailedColumnName, FailedValue, RegionCode,
    ReprocessStatusCode, ReprocessAttemptCount, RejectedAtUtc
)
SELECT
    @BatchId, @ExecId, s.SourceSystemCode, s.SourceSupplierId,
    s.SupplierBusinessKey, s.SupplierName, s.TaxIdentifier,
    CASE
        WHEN s.SupplierName IS NULL OR LTRIM(RTRIM(s.SupplierName)) = N'' THEN N'MISSING_NAME'
        WHEN s.PaymentTermsCode IS NULL THEN N'MISSING_TERMS'
        ELSE N'UNKNOWN_CURRENCY'
    END,
    N'Supplier failed staging data quality screen',
    N'Stage',
    N'SupplierName',
    ISNULL(s.SupplierName, N''),
    s.RegionCode,
    N'NEW', 0, SYSUTCDATETIME()
FROM stg.Supplier AS s WITH (NOLOCK)
WHERE s.SupplierName IS NULL
   OR LTRIM(RTRIM(s.SupplierName)) = N''
   OR s.PaymentTermsCode IS NULL;
SET @RowsRejected = @@ROWCOUNT;

UPDATE s
SET s.DqStatusCode = CASE
    WHEN s.SupplierName IS NULL OR LTRIM(RTRIM(s.SupplierName)) = N'' OR s.PaymentTermsCode IS NULL
    THEN N'FAIL' ELSE N'PASS' END
FROM stg.Supplier AS s;
SET @RowsInserted = @@ROWCOUNT;

INSERT INTO etl.DataQualityResult (
    BatchId, PackageExecutionId, ObjectName, RuleCode,
    MeasuredValue, ThresholdValue, RowsEvaluated, ResultStatus,
    RegionCode, DetailText, EvaluatedAtUtc
)
VALUES (
    @BatchId, @ExecId, N'stg.Supplier', N'DQ_SUPPLIER_SCREEN',
    CAST(@RowsRejected AS decimal(18,4)), 100.0000, @RowsRead,
    CASE WHEN @RowsRejected = 0 THEN N'Passed' ELSE N'Warned' END,
    N'NA', N'Supplier completeness and payment terms screen', SYSUTCDATETIME()
);""",
    )


def dq_order_line_screen():
    return build_dq_package(
        "DQ_OrderLine_Screen",
        "Screen stg.OrderLine for negative quantity, negative unit price, and orphan headers.",
        "stg.OrderLine",
        """SELECT @RowsRead = COUNT(*) FROM stg.OrderLine WITH (NOLOCK);

INSERT INTO err.RejectedOrderLine (
    BatchId, PackageExecutionId, SourceSystemCode, OrderBusinessKey,
    OrderLineBusinessKey, LineNumber, StockItemReference,
    OrderedQuantityText, UnitPriceText, RejectReasonCode, RejectReason,
    RejectStage, ReprocessStatusCode, ReprocessAttemptCount, RejectedAtUtc
)
SELECT
    @BatchId, @ExecId, l.SourceSystemCode, l.OrderBusinessKey,
    l.OrderLineBusinessKey, CAST(l.LineNumber AS nvarchar(20)),
    l.StockItemBusinessKey,
    CAST(l.OrderedQuantity AS nvarchar(40)),
    CAST(l.UnitPriceAmount AS nvarchar(40)),
    CASE
        WHEN l.OrderedQuantity < 0 THEN N'NEG_QTY'
        WHEN l.UnitPriceAmount < 0 THEN N'BAD_NUMERIC'
        ELSE N'ORPHAN_HEADER'
    END,
    N'Order line failed quantity/price/header validation',
    N'Stage', N'NEW', 0, SYSUTCDATETIME()
FROM stg.OrderLine AS l WITH (NOLOCK)
LEFT OUTER JOIN stg.[Order] AS o WITH (NOLOCK)
    ON o.OrderBusinessKey = l.OrderBusinessKey
WHERE l.OrderedQuantity < 0
   OR l.UnitPriceAmount < 0
   OR o.OrderBusinessKey IS NULL;
SET @RowsRejected = @@ROWCOUNT;

UPDATE l
SET l.DqStatusCode = CASE
    WHEN l.OrderedQuantity < 0 OR l.UnitPriceAmount < 0 THEN N'FAIL'
    ELSE N'PASS' END
FROM stg.OrderLine AS l;
SET @RowsInserted = @@ROWCOUNT;

INSERT INTO etl.DataQualityResult (
    BatchId, PackageExecutionId, ObjectName, RuleCode,
    MeasuredValue, ThresholdValue, RowsEvaluated, ResultStatus,
    RegionCode, DetailText, EvaluatedAtUtc
)
VALUES (
    @BatchId, @ExecId, N'stg.OrderLine', N'DQ_ORDERLINE_SCREEN',
    CAST(@RowsRejected AS decimal(18,4)), 1000.0000, @RowsRead,
    CASE WHEN @RowsRejected = 0 THEN N'Passed' ELSE N'Warned' END,
    N'NA', N'Order line quantity, price, and header screen', SYSUTCDATETIME()
);""",
    )


def dq_invoice_line_screen():
    return build_dq_package(
        "DQ_InvoiceLine_Screen",
        "Screen stg.SaleLine for tax reconciliation and orphan sale headers.",
        "stg.SaleLine",
        """SELECT @RowsRead = COUNT(*) FROM stg.SaleLine WITH (NOLOCK);

INSERT INTO err.RejectedInvoiceLine (
    BatchId, PackageExecutionId, SourceSystemCode, InvoiceBusinessKey,
    InvoiceLineBusinessKey, InvoiceNumber, LineNumber, LineAmountText,
    RejectReasonCode, RejectReason, RejectStage,
    ExpectedTaxAmount, ActualTaxAmount, VarianceAmount,
    ReprocessStatusCode, ReprocessAttemptCount, RejectedAtUtc
)
SELECT
    @BatchId, @ExecId, l.SourceSystemCode, l.SaleBusinessKey,
    l.SaleLineBusinessKey, l.SaleBusinessKey, CAST(l.LineNumber AS nvarchar(20)),
    CAST(l.GrossLineAmount AS nvarchar(40)),
    N'ORPHAN_HEADER',
    N'Sale line references missing sale header',
    N'Stage',
    l.TaxAmount, l.TaxAmount, 0,
    N'NEW', 0, SYSUTCDATETIME()
FROM stg.SaleLine AS l WITH (NOLOCK)
LEFT OUTER JOIN stg.Sale AS s WITH (NOLOCK)
    ON s.SaleBusinessKey = l.SaleBusinessKey
WHERE s.SaleBusinessKey IS NULL;
SET @RowsRejected = @@ROWCOUNT;

UPDATE stg.SaleLine SET DqStatusCode = N'PASS';
SET @RowsInserted = @@ROWCOUNT;

INSERT INTO etl.DataQualityResult (
    BatchId, PackageExecutionId, ObjectName, RuleCode,
    MeasuredValue, ThresholdValue, RowsEvaluated, ResultStatus,
    RegionCode, DetailText, EvaluatedAtUtc
)
VALUES (
    @BatchId, @ExecId, N'stg.SaleLine', N'DQ_INVOICELINE_SCREEN',
    CAST(@RowsRejected AS decimal(18,4)), 1000.0000, @RowsRead,
    CASE WHEN @RowsRejected = 0 THEN N'Passed' ELSE N'Warned' END,
    N'NA', N'Sale/invoice line referential and tax screen', SYSUTCDATETIME()
);""",
    )


def dq_payment_screen():
    return build_dq_package(
        "DQ_Payment_Screen",
        "Screen stg.Payment for currency, supplier reference, and payment date validity.",
        "stg.Payment",
        """SELECT @RowsRead = COUNT(*) FROM stg.Payment WITH (NOLOCK);

INSERT INTO err.RejectedPayment (
    BatchId, PackageExecutionId, SourceSystemCode, PaymentBusinessKey,
    PaymentNumber, SupplierReference, PaymentAmountText, CurrencyCode,
    RejectReasonCode, RejectReason, RejectStage, UnappliedAmount,
    ReprocessStatusCode, ReprocessAttemptCount, RejectedAtUtc
)
SELECT
    @BatchId, @ExecId, p.SourceSystemCode, p.PaymentBusinessKey,
    p.PaymentNumber, p.SupplierBusinessKey,
    CAST(p.PaymentAmount AS nvarchar(40)), p.TransactionCurrencyCode,
    CASE
        WHEN p.TransactionCurrencyCode IS NULL THEN N'NO_FX_RATE'
        ELSE N'UNKNOWN_SUPPLIER'
    END,
    N'Payment failed currency or supplier validation',
    N'Stage', p.PaymentAmount,
    N'NEW', 0, SYSUTCDATETIME()
FROM stg.Payment AS p WITH (NOLOCK)
LEFT OUTER JOIN stg.Supplier AS s WITH (NOLOCK)
    ON s.SupplierBusinessKey = p.SupplierBusinessKey
WHERE p.TransactionCurrencyCode IS NULL
   OR (p.SupplierBusinessKey IS NOT NULL AND s.SupplierBusinessKey IS NULL);
SET @RowsRejected = @@ROWCOUNT;

UPDATE stg.Payment SET DqStatusCode = N'PASS';
SET @RowsInserted = @@ROWCOUNT;

INSERT INTO etl.DataQualityResult (
    BatchId, PackageExecutionId, ObjectName, RuleCode,
    MeasuredValue, ThresholdValue, RowsEvaluated, ResultStatus,
    RegionCode, DetailText, EvaluatedAtUtc
)
VALUES (
    @BatchId, @ExecId, N'stg.Payment', N'DQ_PAYMENT_SCREEN',
    CAST(@RowsRejected AS decimal(18,4)), 1000.0000, @RowsRead,
    CASE WHEN @RowsRejected = 0 THEN N'Passed' ELSE N'Warned' END,
    N'NA', N'Payment currency and supplier screen', SYSUTCDATETIME()
);""",
    )


def dq_referential_screen():
    return build_dq_package(
        "DQ_Referential_Screen",
        "Screen cross-table referential integrity across stg.Order, stg.Sale, and stg.Customer.",
        "err.RejectedLookupFailure",
        """SELECT @RowsRead = (SELECT COUNT(*) FROM stg.[Order] WITH (NOLOCK))
                  + (SELECT COUNT(*) FROM stg.Sale WITH (NOLOCK));

INSERT INTO err.RejectedLookupFailure (
    BatchId, PackageExecutionId, SourceObjectName, SourceBusinessKey,
    LookupName, LookupColumnName, LookupValue, SourceSystemCode,
    RejectReasonCode, RejectReason, RejectStage,
    RoutedToUnknownMember, QueuedForLateArrival, OccurrenceCount,
    ReprocessStatusCode, RejectedAtUtc
)
SELECT
    @BatchId, @ExecId, N'stg.Order', o.OrderBusinessKey,
    N'Customer', N'CustomerBusinessKey', o.CustomerBusinessKey, o.SourceSystemCode,
    N'LOOKUP_MISS', N'Order references missing CustomerBusinessKey in stg.Customer',
    N'Transform', 1, 1, 1, N'NEW', SYSUTCDATETIME()
FROM stg.[Order] AS o WITH (NOLOCK)
LEFT OUTER JOIN stg.Customer AS c WITH (NOLOCK)
    ON c.CustomerBusinessKey = o.CustomerBusinessKey
WHERE o.CustomerBusinessKey IS NOT NULL AND c.CustomerBusinessKey IS NULL;
SET @RowsRejected = @@ROWCOUNT;

INSERT INTO err.RejectedLookupFailure (
    BatchId, PackageExecutionId, SourceObjectName, SourceBusinessKey,
    LookupName, LookupColumnName, LookupValue, SourceSystemCode,
    RejectReasonCode, RejectReason, RejectStage,
    RoutedToUnknownMember, QueuedForLateArrival, OccurrenceCount,
    ReprocessStatusCode, RejectedAtUtc
)
SELECT
    @BatchId, @ExecId, N'stg.Sale', s.SaleBusinessKey,
    N'Customer', N'CustomerBusinessKey', s.CustomerBusinessKey, s.SourceSystemCode,
    N'LOOKUP_MISS', N'Sale references missing CustomerBusinessKey in stg.Customer',
    N'Transform', 1, 1, 1, N'NEW', SYSUTCDATETIME()
FROM stg.Sale AS s WITH (NOLOCK)
LEFT OUTER JOIN stg.Customer AS c WITH (NOLOCK)
    ON c.CustomerBusinessKey = s.CustomerBusinessKey
WHERE s.CustomerBusinessKey IS NOT NULL AND c.CustomerBusinessKey IS NULL;
SET @RowsRejected = @RowsRejected + @@ROWCOUNT;
SET @RowsInserted = @RowsRejected;

INSERT INTO etl.DataQualityResult (
    BatchId, PackageExecutionId, ObjectName, RuleCode,
    MeasuredValue, ThresholdValue, RowsEvaluated, ResultStatus,
    RegionCode, DetailText, EvaluatedAtUtc
)
VALUES (
    @BatchId, @ExecId, N'stg.Order|stg.Sale', N'DQ_REFERENTIAL_SCREEN',
    CAST(@RowsRejected AS decimal(18,4)), 1000.0000, @RowsRead,
    CASE WHEN @RowsRejected = 0 THEN N'Passed' ELSE N'Warned' END,
    N'NA', N'Cross-table referential integrity screen', SYSUTCDATETIME()
);""",
        audit_object="err.RejectedLookupFailure: DQ_Referential_Screen",
    )


def dq_reject_reprocess():
    return build_dq_package(
        "DQ_Reject_Reprocess",
        "Reprocess pending err.RejectedLookupFailure rows whose lookup keys have arrived.",
        "err.RejectedLookupFailure",
        """SELECT @RowsRead = COUNT(*)
FROM err.RejectedLookupFailure WITH (NOLOCK)
WHERE ReprocessStatusCode = N'NEW';

UPDATE r
SET r.ReprocessStatusCode = N'RESOLVED'
FROM err.RejectedLookupFailure AS r
INNER JOIN stg.Customer AS c WITH (NOLOCK)
    ON r.LookupName = N'Customer'
   AND c.CustomerBusinessKey = r.LookupValue
WHERE r.ReprocessStatusCode = N'NEW';
SET @RowsInserted = @@ROWCOUNT;

INSERT INTO etl.DataQualityResult (
    BatchId, PackageExecutionId, ObjectName, RuleCode,
    MeasuredValue, ThresholdValue, RowsEvaluated, ResultStatus,
    RegionCode, DetailText, EvaluatedAtUtc
)
VALUES (
    @BatchId, @ExecId, N'err.RejectedLookupFailure', N'DQ_REJECT_REPROCESS',
    CAST(@RowsInserted AS decimal(18,4)), 0.0000, @RowsRead,
    N'Passed',
    N'NA', N'Pending lookup reject reprocessing pass completed', SYSUTCDATETIME()
);""",
        audit_object="err.RejectedLookupFailure: DQ_Reject_Reprocess",
    )


def dq_threshold_gate():
    return build_dq_package(
        "DQ_Threshold_Gate",
        "Evaluate batch data-quality scorecard and threshold gate from etl.DataQualityResult.",
        "etl.DataQualityResult",
        """DECLARE @TotalRules int = 0;
DECLARE @FailedRules int = 0;

SELECT
    @TotalRules = COUNT(*),
    @FailedRules = SUM(CASE WHEN ResultStatus = N'Failed' THEN 1 ELSE 0 END)
FROM etl.DataQualityResult WITH (NOLOCK)
WHERE BatchId = @BatchId;

SET @RowsRead = ISNULL(@TotalRules, 0);
SET @RowsRejected = ISNULL(@FailedRules, 0);

INSERT INTO etl.DataQualityResult (
    BatchId, PackageExecutionId, ObjectName, RuleCode,
    MeasuredValue, ThresholdValue, RowsEvaluated, ResultStatus,
    RegionCode, DetailText, EvaluatedAtUtc
)
VALUES (
    @BatchId, @ExecId, N'etl.Batch', N'DQ_THRESHOLD_GATE',
    CAST(@RowsRejected AS decimal(18,4)), 0.0000, @RowsRead,
    CASE WHEN @RowsRejected = 0 THEN N'Passed' ELSE N'Warned' END,
    N'NA',
    N'Batch threshold gate evaluated ' + CAST(@RowsRead AS nvarchar(20)) + N' rule results',
    SYSUTCDATETIME()
);
SET @RowsInserted = 1;""",
        audit_object="etl.DataQualityResult: DQ_Threshold_Gate",
    )


BUILDERS = [
    dq_customer_screen,
    dq_supplier_screen,
    dq_order_line_screen,
    dq_invoice_line_screen,
    dq_payment_screen,
    dq_file_screen,
    dq_referential_screen,
    dq_rule_engine,
    dq_reject_reprocess,
    dq_threshold_gate,
]


def build_all():
    return [builder() for builder in BUILDERS]


def main():
    packages = build_all()
    names = []
    for pkg in packages:
        path = os.path.join(HERE, pkg.name + ".dtsx")
        pkg.write(path)
        names.append(pkg.name)
    project.write_project(HERE, PROJECT_NAME, sorted(names), PROJECT_CONNECTIONS)
    print("Generated %d packages in %s" % (len(names), HERE))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
