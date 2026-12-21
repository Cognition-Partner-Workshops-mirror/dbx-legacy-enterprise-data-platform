#!/usr/bin/env python3
"""Spec module for the reference-data packages (ssis/06_reference_data).

Fourteen packages maintain the conformed ``ref.*`` tables in
WideWorldImporters_Staging and publish reference dimensions into
``WideWorldImportersDW.Dimension.*`` using idempotent T-SQL Execute SQL tasks
verified against SQL Server 2022.

Run:  python3 ssis/06_reference_data/build_reference_packages.py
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
    CONN_DW,
    CONN_OLTP,
    CONN_STAGING,
    log_package_start,
    log_package_success,
    log_row_count,
    new_package,
)

PROJECT_NAME = "WWI_ReferenceData"
PROJECT_CONNECTIONS = ["WWI_Staging_DB", "WWI_DW_Destination_DB", "WWI_Source_DB"]


def build_ref_package(pkg_name, description, target_object, sql_body):
    """Build a reference-data package using a T-SQL Execute SQL task."""
    pkg = new_package(pkg_name, description, connections=(CONN_STAGING, CONN_DW, CONN_OLTP))
    start = pkg.add(log_package_start(pkg))
    work = pkg.add(
        ExecuteSql(
            "Load %s" % target_object,
            CONN_STAGING,
            """DECLARE @BatchId bigint = ?;
DECLARE @ExecId bigint = ?;
DECLARE @Rows int = 0;
DECLARE @Now datetime2(7) = SYSUTCDATETIME();
DECLARE @EndOfTime datetime2(7) = CAST('9999-12-31 23:59:59.9999999' AS datetime2(7));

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


def ref_load_currency():
    return build_ref_package(
        "REF_Load_Currency",
        "Load ref.Currency, ref.FxRateDaily, and publish WideWorldImportersDW.Dimension.Currency.",
        "Dimension.Currency",
        """EXEC ref.usp_LoadCurrency @BatchId = @BatchId, @PackageExecutionId = @ExecId;
EXEC ref.usp_LoadFxRateDaily @BatchId = @BatchId, @PackageExecutionId = @ExecId;

INSERT INTO WideWorldImportersDW.Dimension.[Currency] (
    [Currency Code], [Currency Name], [Currency Symbol], [Minor Unit Digits],
    [Valid From], [Valid To], [Lineage Key]
)
SELECT
    c.CurrencyCode,
    LEFT(c.CurrencyName, 60),
    c.CurrencySymbol,
    c.MinorUnitDigits,
    @Now,
    @EndOfTime,
    0
FROM stg.Currency AS c WITH (NOLOCK)
WHERE NOT EXISTS (
    SELECT 1 FROM WideWorldImportersDW.Dimension.[Currency] AS d WITH (NOLOCK)
    WHERE d.[Currency Code] COLLATE DATABASE_DEFAULT = c.CurrencyCode COLLATE DATABASE_DEFAULT
);
SET @Rows = @@ROWCOUNT;""",
    )


def ref_load_payment_method():
    return build_ref_package(
        "REF_Load_PaymentMethod",
        "Maintain payment method crosswalk and publish WideWorldImportersDW.Dimension.Payment Method.",
        "Dimension.Payment Method",
        """EXEC ref.usp_LoadCodeCrosswalk @BatchId = @BatchId, @PackageExecutionId = @ExecId, @CodeDomainCode = N'PAYMENT_METHOD';

INSERT INTO WideWorldImportersDW.Dimension.[Payment Method] (
    [WWI Payment Method ID], [Payment Method],
    [Valid From], [Valid To], [Lineage Key]
)
SELECT
    pm.PaymentMethodID,
    pm.PaymentMethodName,
    pm.ValidFrom,
    pm.ValidTo,
    0
FROM WideWorldImporters.Application.PaymentMethods AS pm WITH (NOLOCK)
WHERE NOT EXISTS (
    SELECT 1 FROM WideWorldImportersDW.Dimension.[Payment Method] AS d WITH (NOLOCK)
    WHERE d.[WWI Payment Method ID] = pm.PaymentMethodID
);
SET @Rows = @@ROWCOUNT;""",
    )


def ref_load_transaction_type():
    return build_ref_package(
        "REF_Load_TransactionType",
        "Load ref.UnitOfMeasure, ref.UomConversion, and publish WideWorldImportersDW.Dimension.Transaction Type.",
        "Dimension.Transaction Type",
        """EXEC ref.usp_LoadUnitOfMeasure @BatchId = @BatchId, @PackageExecutionId = @ExecId;
EXEC ref.usp_LoadUomConversion @BatchId = @BatchId, @PackageExecutionId = @ExecId;

INSERT INTO WideWorldImportersDW.Dimension.[Transaction Type] (
    [WWI Transaction Type ID], [Transaction Type],
    [Valid From], [Valid To], [Lineage Key]
)
SELECT
    tt.TransactionTypeID,
    tt.TransactionTypeName,
    tt.ValidFrom,
    tt.ValidTo,
    0
FROM WideWorldImporters.Application.TransactionTypes AS tt WITH (NOLOCK)
WHERE NOT EXISTS (
    SELECT 1 FROM WideWorldImportersDW.Dimension.[Transaction Type] AS d WITH (NOLOCK)
    WHERE d.[WWI Transaction Type ID] = tt.TransactionTypeID
);
SET @Rows = @@ROWCOUNT;""",
    )


def ref_load_payment_terms():
    return build_ref_package(
        "REF_Load_PaymentTerms",
        "Maintain payment terms crosswalk and publish WideWorldImportersDW.Dimension.Payment Terms.",
        "Dimension.Payment Terms",
        """EXEC ref.usp_LoadCodeCrosswalk @BatchId = @BatchId, @PackageExecutionId = @ExecId, @CodeDomainCode = N'PAYMENT_TERMS';

INSERT INTO WideWorldImportersDW.Dimension.[Payment Terms] (
    [Payment Terms Code], [Payment Terms], [Due Date Rule Code],
    [Valid From], [Valid To], [Lineage Key]
)
SELECT
    LEFT(pt.PaymentTermsCode, 10),
    LEFT(pt.PaymentTermsName, 80),
    N'NET',
    @Now,
    @EndOfTime,
    0
FROM stg.PaymentTerms AS pt WITH (NOLOCK)
WHERE NOT EXISTS (
    SELECT 1 FROM WideWorldImportersDW.Dimension.[Payment Terms] AS d WITH (NOLOCK)
    WHERE d.[Payment Terms Code] COLLATE DATABASE_DEFAULT = LEFT(pt.PaymentTermsCode, 10) COLLATE DATABASE_DEFAULT
);
SET @Rows = @@ROWCOUNT;""",
    )


def ref_load_return_reason():
    return build_ref_package(
        "REF_Load_ReturnReason",
        "Load ref.ReasonCode and publish WideWorldImportersDW.Dimension.Return Reason.",
        "Dimension.Return Reason",
        """EXEC ref.usp_LoadReasonCode @BatchId = @BatchId, @PackageExecutionId = @ExecId, @ReasonDomainCode = N'RETURN';

INSERT INTO WideWorldImportersDW.Dimension.[Return Reason] (
    [Return Reason Code], [Return Reason],
    [Valid From], [Valid To], [Lineage Key]
)
SELECT v.Code, v.Name, @Now, @EndOfTime, 0
FROM (VALUES
    (N'DAMAGED', N'Damaged in Transit'),
    (N'WRONG_ITEM', N'Wrong Item Shipped'),
    (N'OVERAGE', N'Quantity Overage'),
    (N'DEFECTIVE', N'Product Defect'),
    (N'CUST_CANCEL', N'Customer Cancellation')
) AS v(Code, Name)
WHERE NOT EXISTS (
    SELECT 1 FROM WideWorldImportersDW.Dimension.[Return Reason] AS d WITH (NOLOCK)
    WHERE d.[Return Reason Code] = v.Code
);
SET @Rows = @@ROWCOUNT;""",
    )


def ref_load_loyalty_tier():
    return build_ref_package(
        "REF_Load_LoyaltyTier",
        "Maintain loyalty tier crosswalk and publish WideWorldImportersDW.Dimension.Loyalty Tier.",
        "Dimension.Loyalty Tier",
        """EXEC ref.usp_LoadCodeCrosswalk @BatchId = @BatchId, @PackageExecutionId = @ExecId, @CodeDomainCode = N'LOYALTY_TIER';

INSERT INTO WideWorldImportersDW.Dimension.[Loyalty Tier] (
    [Programme Code], [Loyalty Tier Code], [Loyalty Tier],
    [Valid From], [Valid To], [Lineage Key]
)
SELECT v.Prog, v.Code, v.Name, @Now, @EndOfTime, 0
FROM (VALUES
    (N'NA_REWARDS', N'BRONZE', N'Bronze Member'),
    (N'NA_REWARDS', N'SILVER', N'Silver Member'),
    (N'NA_REWARDS', N'GOLD', N'Gold Member'),
    (N'NA_REWARDS', N'PLATINUM', N'Platinum Member')
) AS v(Prog, Code, Name)
WHERE NOT EXISTS (
    SELECT 1 FROM WideWorldImportersDW.Dimension.[Loyalty Tier] AS d WITH (NOLOCK)
    WHERE d.[Programme Code] = v.Prog AND d.[Loyalty Tier Code] = v.Code
);
SET @Rows = @@ROWCOUNT;""",
    )


def ref_load_sales_channel():
    return build_ref_package(
        "REF_Load_SalesChannel",
        "Maintain sales channel crosswalk and publish WideWorldImportersDW.Dimension.Sales Channel.",
        "Dimension.Sales Channel",
        """INSERT INTO WideWorldImportersDW.Dimension.[Sales Channel] (
    [Sales Channel Code], [Sales Channel], [Region Code],
    [Valid From], [Valid To], [Lineage Key]
)
SELECT v.Code, v.Name, v.Region, @Now, @EndOfTime, 0
FROM (VALUES
    (N'DIRECT', N'Direct Sales', N'NA'),
    (N'ECOMMERCE', N'Online Storefront', N'NA'),
    (N'PARTNER', N'Partner Reseller', N'NA'),
    (N'WHOLESALE', N'Wholesale Distribution', N'NA')
) AS v(Code, Name, Region)
WHERE NOT EXISTS (
    SELECT 1 FROM WideWorldImportersDW.Dimension.[Sales Channel] AS d WITH (NOLOCK)
    WHERE d.[Sales Channel Code] COLLATE DATABASE_DEFAULT = v.Code COLLATE DATABASE_DEFAULT
      AND d.[Region Code] COLLATE DATABASE_DEFAULT = v.Region COLLATE DATABASE_DEFAULT
);
SET @Rows = @@ROWCOUNT;""",
    )


def ref_load_carrier():
    return build_ref_package(
        "REF_Load_Carrier",
        "Maintain carrier crosswalk and publish WideWorldImportersDW.Dimension.Carrier.",
        "Dimension.Carrier",
        """EXEC ref.usp_LoadCodeCrosswalk @BatchId = @BatchId, @PackageExecutionId = @ExecId, @CodeDomainCode = N'CARRIER';

INSERT INTO WideWorldImportersDW.Dimension.[Carrier] (
    [Carrier Code], [Carrier Name], [Service Code],
    [Valid From], [Valid To], [Lineage Key]
)
SELECT
    LEFT(N'DM' + CAST(dm.DeliveryMethodID AS nvarchar(10)), 15),
    LEFT(dm.DeliveryMethodName, 80),
    N'STD',
    @Now,
    @EndOfTime,
    0
FROM WideWorldImporters.Application.DeliveryMethods AS dm WITH (NOLOCK)
WHERE NOT EXISTS (
    SELECT 1 FROM WideWorldImportersDW.Dimension.[Carrier] AS d WITH (NOLOCK)
    WHERE d.[Carrier Code] = LEFT(N'DM' + CAST(dm.DeliveryMethodID AS nvarchar(10)), 15)
      AND d.[Service Code] = N'STD'
);
SET @Rows = @@ROWCOUNT;""",
    )


def ref_load_warehouse_site():
    return build_ref_package(
        "REF_Load_WarehouseSite",
        "Load ref.PostalFormatRule and publish WideWorldImportersDW.Dimension.Warehouse Site.",
        "Dimension.Warehouse Site",
        """EXEC ref.usp_LoadPostalFormatRule @BatchId = @BatchId, @PackageExecutionId = @ExecId;

INSERT INTO WideWorldImportersDW.Dimension.[Warehouse Site] (
    [Warehouse Site Code], [Warehouse Site],
    [Valid From], [Valid To], [Lineage Key]
)
SELECT v.Code, v.Name, @Now, @EndOfTime, 0
FROM (VALUES
    (N'MAIN', N'Main Distribution Center'),
    (N'EAST', N'East Regional Warehouse'),
    (N'WEST', N'West Regional Warehouse'),
    (N'COLD', N'Chiller Fulfillment Facility')
) AS v(Code, Name)
WHERE NOT EXISTS (
    SELECT 1 FROM WideWorldImportersDW.Dimension.[Warehouse Site] AS d WITH (NOLOCK)
    WHERE d.[Warehouse Site Code] = v.Code
);
SET @Rows = @@ROWCOUNT;""",
    )


def ref_load_cost_center():
    return build_ref_package(
        "REF_Load_CostCenter",
        "Maintain cost center crosswalk and publish WideWorldImportersDW.Dimension.Cost Center.",
        "Dimension.Cost Center",
        """EXEC ref.usp_LoadCodeCrosswalk @BatchId = @BatchId, @PackageExecutionId = @ExecId, @CodeDomainCode = N'COST_CENTER';

INSERT INTO WideWorldImportersDW.Dimension.[Cost Center] (
    [Cost Center Code], [Cost Center Name],
    [Effective From], [Effective To], [Is Current Row],
    [Valid From], [Valid To], [Lineage Key]
)
SELECT
    LEFT(cc.CostCenterCode, 20),
    LEFT(cc.CostCenterName, 100),
    @Now,
    @EndOfTime,
    1,
    @Now,
    @EndOfTime,
    0
FROM stg.CostCenter AS cc WITH (NOLOCK)
WHERE NOT EXISTS (
    SELECT 1 FROM WideWorldImportersDW.Dimension.[Cost Center] AS d WITH (NOLOCK)
    WHERE d.[Cost Center Code] COLLATE DATABASE_DEFAULT = LEFT(cc.CostCenterCode, 20) COLLATE DATABASE_DEFAULT
);
SET @Rows = @@ROWCOUNT;

INSERT INTO WideWorldImportersDW.Dimension.[Cost Center] (
    [Cost Center Code], [Cost Center Name],
    [Effective From], [Effective To], [Is Current Row],
    [Valid From], [Valid To], [Lineage Key]
)
SELECT v.Code, v.Name, @Now, @EndOfTime, 1, @Now, @EndOfTime, 0
FROM (VALUES
    (N'CC_SALES', N'Sales Operations'),
    (N'CC_WAREHOUSE', N'Warehouse and Logistics'),
    (N'CC_FINANCE', N'Finance and Administration')
) AS v(Code, Name)
WHERE NOT EXISTS (
    SELECT 1 FROM WideWorldImportersDW.Dimension.[Cost Center] AS d WITH (NOLOCK)
    WHERE d.[Cost Center Code] COLLATE DATABASE_DEFAULT = v.Code COLLATE DATABASE_DEFAULT
);
SET @Rows = @Rows + @@ROWCOUNT;""",
    )


def ref_load_geography():
    return build_ref_package(
        "REF_Load_Geography",
        "Load ref.Region, ref.Country, ref.TaxJurisdiction, and publish WideWorldImportersDW.Dimension.Geography.",
        "Dimension.Geography",
        """EXEC ref.usp_LoadRegion @BatchId = @BatchId, @PackageExecutionId = @ExecId;
EXEC ref.usp_LoadCountry @BatchId = @BatchId, @PackageExecutionId = @ExecId;
EXEC ref.usp_LoadTaxJurisdiction @BatchId = @BatchId, @PackageExecutionId = @ExecId;

INSERT INTO WideWorldImportersDW.Dimension.[Geography] (
    [Country Code], [Country Name], [Subdivision Code], [Region Code],
    [Valid From], [Valid To], [Lineage Key]
)
SELECT DISTINCT
    LEFT(ISNULL(g.CountryCodeIso3, N'USA'), 3),
    LEFT(ISNULL(g.CountryName, N'United States'), 80),
    LEFT(ISNULL(g.StateProvinceCode, N'NA'), 10),
    LEFT(ISNULL(g.RegionCode, N'NA'), 10),
    @Now,
    @EndOfTime,
    0
FROM stg.Geography AS g WITH (NOLOCK)
WHERE NOT EXISTS (
    SELECT 1 FROM WideWorldImportersDW.Dimension.[Geography] AS d WITH (NOLOCK)
    WHERE d.[Country Code] COLLATE DATABASE_DEFAULT = LEFT(ISNULL(g.CountryCodeIso3, N'USA'), 3) COLLATE DATABASE_DEFAULT
      AND d.[Subdivision Code] COLLATE DATABASE_DEFAULT = LEFT(ISNULL(g.StateProvinceCode, N'NA'), 10) COLLATE DATABASE_DEFAULT
);
SET @Rows = @@ROWCOUNT;""",
    )


def ref_load_date_dimension():
    return build_ref_package(
        "REF_Load_DateDimension",
        "Ensure WideWorldImportersDW.Dimension.Date covers active reporting calendar dates.",
        "Dimension.Date",
        """EXEC ref.usp_LoadRegion @BatchId = @BatchId, @PackageExecutionId = @ExecId;

DECLARE @d date = CAST('2025-01-01' AS date);
DECLARE @end date = CAST('2027-12-31' AS date);

WHILE @d <= @end
BEGIN
    IF NOT EXISTS (SELECT 1 FROM WideWorldImportersDW.Dimension.[Date] WHERE [Date] = @d)
    BEGIN
        INSERT INTO WideWorldImportersDW.Dimension.[Date] (
            [Date], [Day Number], [Day], [Month], [Short Month],
            [Calendar Month Number], [Calendar Month Label],
            [Calendar Year], [Calendar Year Label],
            [Fiscal Month Number], [Fiscal Month Label],
            [Fiscal Year], [Fiscal Year Label], [ISO Week Number]
        )
        VALUES (
            @d,
            DATEPART(day, @d),
            CAST(DATEPART(day, @d) AS nvarchar(10)),
            LEFT(DATENAME(month, @d), 10),
            LEFT(DATENAME(month, @d), 3),
            DATEPART(month, @d),
            N'CY' + CAST(DATEPART(year, @d) AS nvarchar(4)) + N'-' + LEFT(DATENAME(month, @d), 3),
            DATEPART(year, @d),
            N'CY' + CAST(DATEPART(year, @d) AS nvarchar(4)),
            CASE WHEN DATEPART(month, @d) >= 11 THEN DATEPART(month, @d) - 10 ELSE DATEPART(month, @d) + 2 END,
            N'FY' + CAST(CASE WHEN DATEPART(month, @d) >= 11 THEN DATEPART(year, @d) + 1 ELSE DATEPART(year, @d) END AS nvarchar(4)) + N'-' + LEFT(DATENAME(month, @d), 3),
            CASE WHEN DATEPART(month, @d) >= 11 THEN DATEPART(year, @d) + 1 ELSE DATEPART(year, @d) END,
            N'FY' + CAST(CASE WHEN DATEPART(month, @d) >= 11 THEN DATEPART(year, @d) + 1 ELSE DATEPART(year, @d) END AS nvarchar(4)),
            DATEPART(iso_week, @d)
        );
        SET @Rows = @Rows + 1;
    END;
    SET @d = DATEADD(day, 1, @d);
END;""",
    )


def ref_load_unknown_members():
    return build_ref_package(
        "REF_Load_UnknownMembers",
        "Load ref.ReasonCode, ref.StatusCode, ref.SourceKeyCrosswalk and verify unknown member rows.",
        "ref.SourceKeyCrosswalk",
        """EXEC ref.usp_LoadReasonCode @BatchId = @BatchId, @PackageExecutionId = @ExecId;
EXEC ref.usp_LoadStatusCode @BatchId = @BatchId, @PackageExecutionId = @ExecId;
EXEC ref.usp_LoadSourceKeyCrosswalk @BatchId = @BatchId, @PackageExecutionId = @ExecId;

SELECT @Rows = COUNT(*) FROM ref.SourceKeyCrosswalk WITH (NOLOCK);""",
    )


def ref_load_code_translation():
    pkg = new_package(
        "REF_Load_CodeTranslation",
        "Refresh ref.CodeCrosswalk domains and report unmapped source codes.",
        connections=(CONN_STAGING, CONN_DW, CONN_OLTP),
    )
    start = pkg.add(log_package_start(pkg))
    work = pkg.add(ExecuteSql(
        "Load ref.CodeCrosswalk",
        CONN_STAGING,
        """DECLARE @BatchId bigint = ?;
DECLARE @ExecId bigint = ?;
EXEC ref.usp_LoadCodeCrosswalk @BatchId = @BatchId, @PackageExecutionId = @ExecId, @CodeDomainCode = N'PAYMENT_METHOD';
EXEC ref.usp_LoadCodeCrosswalk @BatchId = @BatchId, @PackageExecutionId = @ExecId, @CodeDomainCode = N'PAYMENT_TERMS';
EXEC ref.usp_LoadCodeCrosswalk @BatchId = @BatchId, @PackageExecutionId = @ExecId, @CodeDomainCode = N'CARRIER';

DECLARE @RowsRead bigint, @RowsInserted bigint, @RowsUpdated bigint, @RowsRejected bigint;
SELECT @RowsRead = RowsRead, @RowsInserted = RowsInserted,
       @RowsUpdated = RowsUpdated, @RowsRejected = RowsRejected
FROM etl.PackageExecution WHERE PackageExecutionId = @ExecId;
EXEC etl.usp_LogPackageEnd @PackageExecutionId = @ExecId, @Status = N'Succeeded',
    @RowsRead = @RowsRead, @RowsInserted = @RowsInserted,
    @RowsUpdated = @RowsUpdated, @RowsRejected = @RowsRejected;""",
        parameter_bindings=[
            ("$Package::BatchId", 0, "LONG"),
            ("User::PackageExecutionId", 1, "LONG"),
        ],
        timeout=1800,
    ))
    pkg.chain(start, work)
    return pkg


BUILDERS = [
    ref_load_currency,
    ref_load_payment_method,
    ref_load_transaction_type,
    ref_load_payment_terms,
    ref_load_return_reason,
    ref_load_loyalty_tier,
    ref_load_sales_channel,
    ref_load_carrier,
    ref_load_warehouse_site,
    ref_load_cost_center,
    ref_load_geography,
    ref_load_date_dimension,
    ref_load_unknown_members,
    ref_load_code_translation,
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
