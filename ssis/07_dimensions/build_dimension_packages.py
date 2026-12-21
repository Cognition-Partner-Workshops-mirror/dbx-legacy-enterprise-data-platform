#!/usr/bin/env python3
"""Emit the WWI_Dimensions SSIS project from the conformed staging schema."""

from pathlib import Path
import sys

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[1]
sys.path.insert(0, str(ROOT / "tools" / "ssisgen"))

import project  # noqa: E402
from patterns import CONN_DW, CONN_STAGING, standard_parameters  # noqa: E402
from ssisgen import ExecuteSql, Package  # noqa: E402

STAGING = "[WideWorldImporters_Staging]"
CONNECTIONS = (CONN_STAGING, CONN_DW)
PROJECT = "WWI_Dimensions"


def q(name):
    return "[" + name.replace("]", "]]") + "]"


def literal(value):
    return "N'" + value.replace("'", "''") + "'"


def load(target, source, row_id, keys, mappings, *, versioned=False, inferred=False,
         type1=(), where="1=1", joins="", after=""):
    table, key = "Dimension." + q(target), q(target + " Key")
    fields = dict(line.split("=", 1) for line in mappings.strip().splitlines())
    match = " AND ".join(f"d.{q(c)}=s.{q(c)}" for c in keys)
    if target == "Customer":
        match = match.replace("d.[Region Code]=s.[Region Code]",
                              "(d.[Region Code]=s.[Region Code] OR d.[Region Code] IS NULL)")
    projected = ",\n        ".join(f"{expr} AS {q(c)}" for c, expr in fields.items())
    cols = list(fields)
    source_keys = ", ".join(fields[c] for c in keys)
    where += "".join(f" AND ({fields[c]}) IS NOT NULL" for c in keys)
    updates = ", ".join(f"{q(c)}=s.{q(c)}" for c in cols)

    def changed(columns):
        if not columns:
            return "1=0"
        left = ", ".join("s." + q(c) for c in columns)
        right = ", ".join("d." + q(c) for c in columns)
        return f"EXISTS (SELECT {left} EXCEPT SELECT {right})"

    nonkeys = [c for c in cols if c not in keys]
    sql = f"""
DECLARE @Now datetime2(7)=SYSUTCDATETIME(), @End datetime2(7)='9999-12-31T23:59:59.9999999';
;WITH Ranked AS (
    SELECT {projected},
           ROW_NUMBER() OVER (PARTITION BY {source_keys} ORDER BY s.{q(row_id)} DESC) AS rn
    FROM {STAGING}.stg.{q(source)} s
    {joins}
    WHERE {where}
)
SELECT {', '.join(map(q, cols))} INTO #Source FROM Ranked WHERE rn=1;
SET @RowsRead=@@ROWCOUNT;

DECLARE @LineageKey int;
IF @RowsRead > 0
BEGIN
    DECLARE @Lineage table (Id int);
    INSERT Integration.Lineage ([Data Load Started], [Table Name], [Was Successful], [Source System Cutoff Time])
        OUTPUT inserted.[Lineage Key] INTO @Lineage VALUES (@Now, {literal(target)}, 0, @Now);
    SELECT @LineageKey=Id FROM @Lineage;
END;
"""
    insert_cols = cols + ["Valid From", "Valid To", "Lineage Key", "Last Load Batch Id"]
    vals = ["s." + q(c) for c in cols] + ["@Now", "@End", "@LineageKey", "@BatchId"]
    audit = "[Lineage Key]=@LineageKey, [Last Load Batch Id]=@BatchId"
    if versioned:
        insert_cols += ["Effective From", "Effective To", "Effective From Date",
                        "Effective Sequence", "Is Current Row", "Version Number"]
        vals += ["@Now", "@End", "CONVERT(date,@Now)", "1", "1", "s.NextVersion"]
        if inferred:
            insert_cols += ["Is Inferred Member"]
            vals += ["0"]
        promote = "WHEN d.[Is Inferred Member]=1 THEN 'U'" if inferred else ""
        clear_inferred = ", [Is Inferred Member]=0" if inferred else ""
        sql += f"""
SELECT s.*, d.{key} AS MemberKey,
    CASE WHEN d.{key} IS NULL THEN 1 ELSE ISNULL(d.[Version Number],1)+1 END AS NextVersion,
    CASE WHEN d.{key} IS NULL THEN 'I' {promote}
         WHEN {changed([c for c in nonkeys if c not in type1])} THEN 'V'
         WHEN {changed(nonkeys)} THEN 'U' END AS [Action]
INTO #Changes FROM #Source s
OUTER APPLY (
    SELECT TOP (1) * FROM {table} d WITH (UPDLOCK,HOLDLOCK)
    WHERE {match} AND d.{key}>0
      AND (d.[Is Current Row]=1 OR (d.[Is Current Row] IS NULL AND d.[Valid To]>=CONVERT(date,@End)))
    ORDER BY d.[Valid From] DESC, d.{key} DESC
) d
OPTION (MAXDOP 1);
UPDATE d SET [Valid To]=@Now, [Effective To]=@Now, [Is Current Row]=0, [Last Load Batch Id]=@BatchId
FROM {table} d JOIN #Changes s ON s.MemberKey=d.{key} WHERE s.[Action]='V'
OPTION (MAXDOP 1);
SET @RowsUpdated=@@ROWCOUNT;
UPDATE d SET {updates}, {audit}{clear_inferred}
FROM {table} d JOIN #Changes s ON s.MemberKey=d.{key} WHERE s.[Action]='U'
OPTION (MAXDOP 1);
SET @RowsUpdated+=@@ROWCOUNT;
"""
        source_clause = "#Changes s WHERE s.[Action] IN ('I','V')"
    else:
        sql += f"""
UPDATE d SET {updates}, {audit} FROM {table} d JOIN #Source s ON {match}
WHERE d.{key}>0 AND {changed(nonkeys)}
OPTION (MAXDOP 1);
SET @RowsUpdated=@@ROWCOUNT;
"""
        source_clause = f"#Source s WHERE NOT EXISTS (SELECT 1 FROM {table} d WITH (UPDLOCK,HOLDLOCK) WHERE {match})"
    landed = (f"AND d.{key}>0 AND (d.[Is Current Row]=1 OR "
              "(d.[Is Current Row] IS NULL AND d.[Valid To]>=CONVERT(date,@End)))") if versioned else ""
    return sql + f"""
INSERT {table} ({', '.join(map(q, insert_cols))})
SELECT {', '.join(vals)} FROM {source_clause}
OPTION (MAXDOP 1);
SET @RowsInserted=@@ROWCOUNT;
{after}
SELECT @RowsLanded=COUNT_BIG(*) FROM #Source s
WHERE EXISTS (SELECT 1 FROM {table} d WHERE {match} {landed})
OPTION (MAXDOP 1);
UPDATE Integration.Lineage SET [Was Successful]=1, [Data Load Completed]=SYSUTCDATETIME()
WHERE [Lineage Key]=@LineageKey;
"""


def package(name, target, sql, params=()):
    pkg = Package("DIM_" + name, "Load " + target + " from the conformed staging schema.")
    standard_parameters(pkg, source_system="SQLSTG")
    pkg.use_connection(*CONNECTIONS)
    declarations = []
    args = ["@BatchId bigint", "@PackageExecutionId bigint", "@RowsRead bigint OUTPUT", "@RowsLanded bigint OUTPUT",
            "@RowsInserted bigint OUTPUT", "@RowsUpdated bigint OUTPUT"]
    values = ["@BatchId", "@PackageExecutionId", "@RowsRead OUTPUT", "@RowsLanded OUTPUT",
              "@RowsInserted OUTPUT", "@RowsUpdated OUTPUT"]
    bindings = [("$Package::BatchId", 0, "LONG")]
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
        @RowsRead bigint=0, @RowsLanded bigint=NULL, @RowsInserted bigint=0, @RowsUpdated bigint=0;
{chr(10).join(declarations)}
EXEC {STAGING}.etl.usp_LogPackageStart @BatchId=@BatchId, @PackageName={literal(pkg.name)},
     @ProjectName=N'{PROJECT}', @PackageExecutionId=@PackageExecutionId OUTPUT;
BEGIN TRY
    BEGIN TRANSACTION;
    EXEC sys.sp_executesql {literal(sql)}, {literal(', '.join(args))}, {', '.join(values)};
    EXEC {STAGING}.etl.usp_LogRowCount @PackageExecutionId=@PackageExecutionId,
         @ObjectName={literal(target)}, @SourceRowCount=@RowsRead, @TargetRowCount=@RowsLanded,
         @InsertRowCount=@RowsInserted, @UpdateRowCount=@RowsUpdated;
    EXEC {STAGING}.etl.usp_LogPackageEnd @PackageExecutionId=@PackageExecutionId,
         @Status=N'Succeeded', @RowsRead=@RowsRead, @RowsInserted=@RowsInserted, @RowsUpdated=@RowsUpdated;
    COMMIT TRANSACTION;
END TRY
BEGIN CATCH
    IF XACT_STATE()<>0 ROLLBACK TRANSACTION;
    DECLARE @Code int=ERROR_NUMBER(), @Message nvarchar(max)=ERROR_MESSAGE();
    EXEC {STAGING}.etl.usp_LogError @PackageExecutionId=@PackageExecutionId, @BatchId=@BatchId,
         @SourceName={literal(pkg.name)}, @ErrorCode=@Code, @ErrorDescription=@Message;
    EXEC {STAGING}.etl.usp_LogPackageEnd @PackageExecutionId=@PackageExecutionId, @Status=N'Failed';
    THROW;
END CATCH;"""
    pkg.add(ExecuteSql("Load and Audit " + target, CONN_DW, task_sql, parameter_bindings=bindings, timeout=1800))
    return pkg


def dimension(source, target, row_id, keys, mappings, *, name=None, params=(), **kwargs):
    return package(name or "Load_" + source, "Dimension." + target,
                   load(target, source, row_id, keys, mappings, **kwargs), params)


def packages():
    yield dimension("City", "City", "StagingCityId", ("WWI City ID",), """
WWI City ID=s.WWICityID
City=CONVERT(nvarchar(50),LEFT(s.CityName,50)) COLLATE DATABASE_DEFAULT
State Province=CONVERT(nvarchar(50),LEFT(COALESCE(s.StateProvince,N''),50)) COLLATE DATABASE_DEFAULT
Country=CONVERT(nvarchar(60),COALESCE(g.[Country Name],s.CountryCode COLLATE DATABASE_DEFAULT,N''))
Continent=CONVERT(nvarchar(30),LEFT(COALESCE(s.Continent,N''),30)) COLLATE DATABASE_DEFAULT
Sales Territory=CONVERT(nvarchar(50),LEFT(COALESCE(s.SalesTerritoryCode,N''),50)) COLLATE DATABASE_DEFAULT
Region=CONVERT(nvarchar(30),COALESCE(s.RegionCode,N'')) COLLATE DATABASE_DEFAULT
Subregion=CONVERT(nvarchar(30),LEFT(COALESCE(s.Subregion,N''),30)) COLLATE DATABASE_DEFAULT
Latest Recorded Population=COALESCE(s.LatestRecordedPopulation,0)
Country Code=CONVERT(nvarchar(3),s.CountryCode) COLLATE DATABASE_DEFAULT
Region Code=CONVERT(nvarchar(10),s.RegionCode) COLLATE DATABASE_DEFAULT
Source System Code=CONVERT(nvarchar(20),s.SourceSystemCode) COLLATE DATABASE_DEFAULT
Local Script City Name=CONVERT(nvarchar(120),LEFT(s.LocalScriptCityName,100)) COLLATE DATABASE_DEFAULT
Geography Key=g.[Geography Key]
""", versioned=True, inferred=True, where="s.DqStatusCode=N'PASS'", joins="""
OUTER APPLY (SELECT TOP (1) [Geography Key],[Country Name] FROM Dimension.Geography
    WHERE [Country Code]=s.CountryCode COLLATE DATABASE_DEFAULT ORDER BY [Valid To] DESC,[Geography Key]) g""")

    yield dimension("CustomerCategory", "Customer Category", "StagingCustomerCategoryId", ("Category Code",), """
Category Code=CONVERT(nvarchar(3),s.CustomerCategoryCode) COLLATE DATABASE_DEFAULT
Customer Category=CONVERT(nvarchar(60),LEFT(s.CustomerCategoryName,60)) COLLATE DATABASE_DEFAULT
Category Group=CONVERT(nvarchar(60),s.CategoryGroupCode) COLLATE DATABASE_DEFAULT
Default Discount Percentage=s.DiscountEligiblePercent
Is Active=s.IsActive
Source System Code=CONVERT(nvarchar(20),s.SourceSystemCode) COLLATE DATABASE_DEFAULT
""", where="s.DqStatusCode=N'PASS' AND LEN(s.CustomerCategoryCode)<=3")

    yield dimension("CustomerSegment", "Customer Segment", "StagingCustomerSegmentId", ("Segment Code", "Region Code"), """
Segment Code=CONVERT(nvarchar(15),s.SegmentCode) COLLATE DATABASE_DEFAULT
Region Code=CONVERT(nvarchar(10),s.RegionCode) COLLATE DATABASE_DEFAULT
WWI Customer Segment ID=s.WWICustomerSegmentID
Customer Segment=CONVERT(nvarchar(60),s.SegmentName) COLLATE DATABASE_DEFAULT
Segment Family Code=CONVERT(nvarchar(10),s.SegmentFamilyCode) COLLATE DATABASE_DEFAULT
Scoring Model Code=CONVERT(nvarchar(20),s.ScoringModelCode) COLLATE DATABASE_DEFAULT
Scoring Model Version=CONVERT(nvarchar(10),s.ScoringModelVersion) COLLATE DATABASE_DEFAULT
Scoring Frequency Code=CONVERT(nvarchar(10),s.ScoringFrequencyCode) COLLATE DATABASE_DEFAULT
Last Scored On=s.LastScoredOn
Recency Band=CONVERT(nvarchar(10),s.RecencyBand) COLLATE DATABASE_DEFAULT
Frequency Band=CONVERT(nvarchar(10),s.FrequencyBand) COLLATE DATABASE_DEFAULT
Monetary Band=CONVERT(nvarchar(10),s.MonetaryBand) COLLATE DATABASE_DEFAULT
Churn Risk Band=CONVERT(nvarchar(10),s.ChurnRiskBand) COLLATE DATABASE_DEFAULT
Lifetime Value Band=CONVERT(nvarchar(10),s.LifetimeValueBand) COLLATE DATABASE_DEFAULT
Minimum Score=s.MinimumScore
Maximum Score=s.MaximumScore
Target Contact Frequency=s.TargetContactFrequency
Requires Profiling Consent=s.RequiresProfilingConsent
Marketplace Only=s.MarketplaceOnly
Source System Code=CONVERT(nvarchar(20),s.SourceSystemCode) COLLATE DATABASE_DEFAULT
""", where="s.DqStatusCode=N'PASS'", versioned=True, after=f"""
;WITH Assignments AS (
    SELECT a.*, ROW_NUMBER() OVER (PARTITION BY WWICustomerID,RegionCode ORDER BY AssignedOn DESC,StagingSegmentAssignmentId DESC) AS rn
    FROM {STAGING}.stg.CustomerSegmentAssignment a WHERE a.DqStatusCode=N'PASS'
)
UPDATE c SET [Customer Segment Key]=CASE WHEN a.IsSuppressedForConsent=0 THEN d.[Customer Segment Key] END,
             [Last Load Batch Id]=@BatchId
FROM Dimension.Customer c
JOIN Assignments a ON a.WWICustomerID=c.[WWI Customer ID] AND a.RegionCode COLLATE DATABASE_DEFAULT=c.[Region Code] AND a.rn=1
LEFT JOIN Dimension.[Customer Segment] d ON d.[Region Code]=a.RegionCode COLLATE DATABASE_DEFAULT AND d.[Segment Code]=a.SegmentCode COLLATE DATABASE_DEFAULT AND d.[Is Current Row]=1
WHERE c.[Is Current Row]=1 AND EXISTS (
    SELECT c.[Customer Segment Key] EXCEPT SELECT CASE WHEN a.IsSuppressedForConsent=0 THEN d.[Customer Segment Key] END);
SET @RowsUpdated+=@@ROWCOUNT;
""")

    for region in ("NA", "EU", "APAC"):
        yield dimension("Customer", "Customer", "StagingCustomerId", ("WWI Customer ID", "Region Code"), """
WWI Customer ID=COALESCE(s.OltpCustomerId,TRY_CONVERT(int,s.SourceCustomerId))
Region Code=CONVERT(nvarchar(10),s.RegionCode) COLLATE DATABASE_DEFAULT
Customer=CONVERT(nvarchar(100),LEFT(COALESCE(s.CustomerNameStandardized,s.CustomerName),100)) COLLATE DATABASE_DEFAULT
Bill To Customer=CONVERT(nvarchar(100),LEFT(COALESCE(p.CustomerNameStandardized,p.CustomerName,s.CustomerNameStandardized,s.CustomerName),100)) COLLATE DATABASE_DEFAULT
Category=CONVERT(nvarchar(50),COALESCE(c.[Customer Category],s.CustomerCategoryCode COLLATE DATABASE_DEFAULT,N''))
Customer Category Key=c.[Customer Category Key]
Buying Group=CONVERT(nvarchar(50),LEFT(COALESCE(s.BuyingGroupName,N''),50)) COLLATE DATABASE_DEFAULT
Primary Contact=CONVERT(nvarchar(50),N'') COLLATE DATABASE_DEFAULT
Postal Code=CONVERT(nvarchar(10),LEFT(COALESCE(a.PostalCodeStandardized,a.PostalCodeRaw,N''),10)) COLLATE DATABASE_DEFAULT
Country Code=CONVERT(nvarchar(3),s.PrimaryCountryCode) COLLATE DATABASE_DEFAULT
Source System Code=CONVERT(nvarchar(20),s.SourceSystemCode) COLLATE DATABASE_DEFAULT
Source Customer Reference=CONVERT(nvarchar(50),s.SourceCustomerId) COLLATE DATABASE_DEFAULT
Account Status Code=CONVERT(nvarchar(10),s.CustomerStatusCode) COLLATE DATABASE_DEFAULT
Account Opened Date=s.AccountOpenedDate
Credit Limit Amount=s.CreditLimitAmount
Credit Limit Currency Code=CONVERT(nvarchar(3),s.CreditLimitCurrencyCode) COLLATE DATABASE_DEFAULT
Payment Terms Code=CONVERT(nvarchar(10),s.PaymentTermsCode) COLLATE DATABASE_DEFAULT
VAT Registration Number=CONVERT(nvarchar(20),CASE WHEN s.RegionCode=N'EU' THEN s.TaxRegistrationNumber END) COLLATE DATABASE_DEFAULT
GST Registration Number=CONVERT(nvarchar(20),CASE WHEN s.RegionCode=N'APAC' THEN s.TaxRegistrationNumber END) COLLATE DATABASE_DEFAULT
Marketing Consent Flag=s.MarketingConsentFlag
Retention Expiry Date=s.RetentionExpiryDate
""", name=region + "_Load_Customer", params=(("RegionCode", region, "string"),),
            versioned=True, inferred=True, where="s.RegionCode=@RegionCode AND s.IsSurvivorRow=1 AND s.DqStatusCode=N'PASS'", joins=f"""
OUTER APPLY (SELECT TOP (1) a.PostalCodeStandardized,a.PostalCodeRaw FROM {STAGING}.stg.CustomerAddress a
    WHERE a.CustomerBusinessKey=s.CustomerBusinessKey AND a.SourceSystemCode=s.SourceSystemCode
      AND a.IsPrimaryAddress=1 AND (a.ValidToDate IS NULL OR a.ValidToDate>=CONVERT(date,@Now))
    ORDER BY a.ValidFromDate DESC,a.StagingCustomerAddressId DESC) a
OUTER APPLY (SELECT TOP (1) p.CustomerName,p.CustomerNameStandardized FROM {STAGING}.stg.Customer p
    WHERE p.CustomerBusinessKey=s.ParentCustomerBusinessKey AND p.SourceSystemCode=s.SourceSystemCode
      AND p.IsSurvivorRow=1 ORDER BY p.StagingCustomerId DESC) p
LEFT JOIN Dimension.[Customer Category] c ON c.[Category Code]=s.CustomerCategoryCode COLLATE DATABASE_DEFAULT""")

    yield dimension("StockItem", "Stock Item", "StagingStockItemId", ("WWI Stock Item ID",), """
WWI Stock Item ID=s.OltpStockItemId
Stock Item=CONVERT(nvarchar(100),LEFT(s.StockItemName,100)) COLLATE DATABASE_DEFAULT
Stock Item Code=CONVERT(nvarchar(50),LEFT(s.StockItemBusinessKey,30)) COLLATE DATABASE_DEFAULT
Color=CONVERT(nvarchar(20),N'') COLLATE DATABASE_DEFAULT
Selling Package=CONVERT(nvarchar(50),COALESCE(s.UnitPackageCode,N'')) COLLATE DATABASE_DEFAULT
Buying Package=CONVERT(nvarchar(50),COALESCE(s.OuterPackageCode,N'')) COLLATE DATABASE_DEFAULT
Brand=CONVERT(nvarchar(50),LEFT(COALESCE(s.BrandName,N''),50)) COLLATE DATABASE_DEFAULT
Size=CONVERT(nvarchar(20),LEFT(COALESCE(s.SizeText,N''),20)) COLLATE DATABASE_DEFAULT
Lead Time Days=COALESCE(s.LeadTimeDays,0)
Quantity Per Outer=COALESCE(s.QuantityPerOuter,1)
Is Chiller Stock=COALESCE(s.IsChillerStock,0)
Barcode=CONVERT(nvarchar(50),LEFT(s.Barcode,50)) COLLATE DATABASE_DEFAULT
Tax Rate=COALESCE(s.TaxRatePercent,0)
Unit Price=COALESCE(s.UnitPriceAmount,0)
Recommended Retail Price=s.RecommendedRetailAmount
Typical Weight Per Unit=COALESCE(s.TypicalWeightPerUnitKg,0)
Source System Code=CONVERT(nvarchar(20),s.SourceSystemCode) COLLATE DATABASE_DEFAULT
""", versioned=True, inferred=True, type1=("Barcode", "Stock Item", "Recommended Retail Price"))

    yield dimension("ProductCategory", "Product Category", "StagingProductCategoryId", ("Category Code",), """
Category Code=CONVERT(nvarchar(20),s.ProductCategoryCode) COLLATE DATABASE_DEFAULT
Product Category=CONVERT(nvarchar(80),s.ProductCategoryName) COLLATE DATABASE_DEFAULT
Category Path=CONVERT(nvarchar(300),COALESCE(s.HierarchyPath,CONCAT(NULLIF(s.ParentCategoryCode,N'')+N'>',s.ProductCategoryCode))) COLLATE DATABASE_DEFAULT
Is Active=s.IsActive
Source System Code=CONVERT(nvarchar(20),s.SourceSystemCode) COLLATE DATABASE_DEFAULT
""", where="s.DqStatusCode=N'PASS' AND LEN(s.ProductCategoryCode)<=20")

    yield dimension("Supplier", "Supplier", "StagingSupplierId", ("WWI Supplier ID",), """
WWI Supplier ID=COALESCE(s.OltpSupplierId,TRY_CONVERT(int,s.SourceSupplierId))
Supplier=CONVERT(nvarchar(100),LEFT(COALESCE(s.SupplierNameStandardized,s.SupplierName),100)) COLLATE DATABASE_DEFAULT
Category=CONVERT(nvarchar(50),LEFT(COALESCE(s.SupplierCategoryCode,N''),50)) COLLATE DATABASE_DEFAULT
Primary Contact=CONVERT(nvarchar(50),N'') COLLATE DATABASE_DEFAULT
Payment Days=0
Postal Code=CONVERT(nvarchar(10),N'') COLLATE DATABASE_DEFAULT
Supplier Reference=CONVERT(nvarchar(20),LEFT(s.SourceSupplierId,20)) COLLATE DATABASE_DEFAULT
Source Supplier Reference=CONVERT(nvarchar(10),LEFT(s.SourceSupplierId,10)) COLLATE DATABASE_DEFAULT
Source System Code=CONVERT(nvarchar(20),s.SourceSystemCode) COLLATE DATABASE_DEFAULT
Supplier Status Code=CONVERT(nvarchar(10),s.SupplierStatusCode) COLLATE DATABASE_DEFAULT
Payment Terms Code=CONVERT(nvarchar(10),s.PaymentTermsCode) COLLATE DATABASE_DEFAULT
Settlement Currency Code=CONVERT(nvarchar(3),s.TransactionCurrencyCode) COLLATE DATABASE_DEFAULT
Contract Lead Time Days=s.LeadTimeDays
Region Code=CONVERT(nvarchar(10),s.RegionCode) COLLATE DATABASE_DEFAULT
""", where="s.IsSurvivorRow=1 AND s.DqStatusCode=N'PASS'", versioned=True, inferred=True,
        type1=("Supplier", "Primary Contact", "Postal Code"))

    yield dimension("VendorContract", "Vendor Contract", "StagingVendorContractId", ("Contract Number", "Amendment Number"), """
Contract Number=CONVERT(nvarchar(30),s.ContractNumber) COLLATE DATABASE_DEFAULT
Amendment Number=0
Supplier Key=d.[Supplier Key]
Source Supplier Reference=CONVERT(nvarchar(10),d.[Source Supplier Reference]) COLLATE DATABASE_DEFAULT
Contract Type Code=CONVERT(nvarchar(10),s.ContractTypeCode) COLLATE DATABASE_DEFAULT
Contract Status Code=CONVERT(nvarchar(10),s.ContractStatusCode) COLLATE DATABASE_DEFAULT
Contract Start Date=s.StartDate
Contract End Date=s.EndDate
Auto Renew Flag=s.AutoRenewFlag
Renewal Notice Days=COALESCE(s.NoticePeriodDays,@RenewalNoticeDays)
Committed Spend Amount=s.CommittedAmount
Contract Currency Code=CONVERT(nvarchar(3),s.TransactionCurrencyCode) COLLATE DATABASE_DEFAULT
Region Code=CONVERT(nvarchar(10),s.RegionCode) COLLATE DATABASE_DEFAULT
Signed On=s.SignedDate
Source System Code=CONVERT(nvarchar(20),s.SourceSystemCode) COLLATE DATABASE_DEFAULT
""", params=(("RenewalNoticeDays", 90, "int"),), versioned=True, where="s.DqStatusCode=N'PASS'", joins=f"""
OUTER APPLY (SELECT TOP (1) d.[Supplier Key],d.[Source Supplier Reference]
    FROM {STAGING}.stg.Supplier t JOIN Dimension.Supplier d ON d.[WWI Supplier ID]=t.OltpSupplierId
    WHERE t.SupplierBusinessKey=s.SupplierBusinessKey AND t.IsSurvivorRow=1
    ORDER BY d.[Valid To] DESC,d.[Supplier Key]) d""")

    yield dimension("Employee", "Employee", "StagingEmployeeId", ("WWI Employee ID",), """
WWI Employee ID=TRY_CONVERT(int,s.SourceEmployeeId)
Employee=CONVERT(nvarchar(50),LEFT(s.EmployeeFullName,50)) COLLATE DATABASE_DEFAULT
Preferred Name=CONVERT(nvarchar(50),LEFT(COALESCE(s.PreferredName,s.EmployeeFullName),50)) COLLATE DATABASE_DEFAULT
Is Salesperson=COALESCE(s.IsSalesperson,0)
Employee Number=CONVERT(nvarchar(20),s.SourceEmployeeId) COLLATE DATABASE_DEFAULT
Department Name=CONVERT(nvarchar(60),s.DepartmentName) COLLATE DATABASE_DEFAULT
Job Title=CONVERT(nvarchar(60),s.JobTitle) COLLATE DATABASE_DEFAULT
Hire Date=s.HireDate
Termination Date=s.TerminationDate
Region Code=CONVERT(nvarchar(10),s.RegionCode) COLLATE DATABASE_DEFAULT
Source System Code=CONVERT(nvarchar(20),s.SourceSystemCode) COLLATE DATABASE_DEFAULT
""", versioned=True, inferred=True)

    yield dimension("Salesperson", "Salesperson", "StagingSalespersonId", ("WWI Employee ID",), """
WWI Employee ID=COALESCE(e.[WWI Employee ID],TRY_CONVERT(int,s.EmployeeBusinessKey))
Employee Key=e.[Employee Key]
Salesperson=CONVERT(nvarchar(50),LEFT(s.SalespersonName,50)) COLLATE DATABASE_DEFAULT
Salesperson Code=CONVERT(nvarchar(20),LEFT(s.SalespersonBusinessKey,30)) COLLATE DATABASE_DEFAULT
Sales Territory Key=t.[Sales Territory Key]
Sales Territory=CONVERT(nvarchar(50),t.[Sales Territory]) COLLATE DATABASE_DEFAULT
Region Code=CONVERT(nvarchar(10),t.[Region Code]) COLLATE DATABASE_DEFAULT
Commission Plan Code=CONVERT(nvarchar(20),s.CommissionPlanCode) COLLATE DATABASE_DEFAULT
Commission Rate=s.CommissionRatePercent
Annual Quota Amount=s.QuotaAmount
Quota Currency Code=CONVERT(nvarchar(3),s.QuotaCurrencyCode) COLLATE DATABASE_DEFAULT
Quota Fiscal Year=TRY_CONVERT(smallint,REPLACE(@QuotaFiscalYear,N'FY',N''))
Sales Start Date=s.EffectiveFromDate
Sales End Date=s.EffectiveToDate
Is Active=s.IsActive
Source System Code=CONVERT(nvarchar(20),s.SourceSystemCode) COLLATE DATABASE_DEFAULT
""", params=(("QuotaFiscalYear", "FY2024", "string"),), versioned=True, inferred=True, joins=f"""
OUTER APPLY (SELECT TOP (1) d.[WWI Employee ID],d.[Employee Key]
    FROM {STAGING}.stg.Employee e JOIN Dimension.Employee d ON d.[WWI Employee ID]=TRY_CONVERT(int,e.SourceEmployeeId)
    WHERE e.EmployeeBusinessKey=s.EmployeeBusinessKey ORDER BY d.[Valid To] DESC,d.[Employee Key]) e
OUTER APPLY (SELECT TOP (1) [Sales Territory Key],[Sales Territory],[Region Code]
    FROM Dimension.[Sales Territory] WHERE [Sales Territory Code]=s.SalesTerritoryCode COLLATE DATABASE_DEFAULT
    ORDER BY [Valid To] DESC,[Sales Territory Key]) t""")

    yield dimension("SalesTerritory", "Sales Territory", "StagingSalesTerritoryId", ("Sales Territory Code", "Region Code"), """
Sales Territory Code=CONVERT(nvarchar(20),s.SalesTerritoryCode) COLLATE DATABASE_DEFAULT
Sales Territory=CONVERT(nvarchar(60),s.SalesTerritoryName) COLLATE DATABASE_DEFAULT
Region Code=CONVERT(nvarchar(10),s.RegionCode) COLLATE DATABASE_DEFAULT
Region Key=r.[Region Key]
Target Currency Code=CONVERT(nvarchar(3),s.ReportingCurrencyCode) COLLATE DATABASE_DEFAULT
Is Active=s.IsActive
Source System Code=CONVERT(nvarchar(20),s.SourceSystemCode) COLLATE DATABASE_DEFAULT
""", joins="""OUTER APPLY (SELECT TOP (1) [Region Key] FROM Dimension.Region
    WHERE [Region Code]=s.RegionCode COLLATE DATABASE_DEFAULT ORDER BY [Valid To] DESC,[Region Key]) r""")

    yield dimension("Promotion", "Promotion", "StagingPromotionId", ("Promotion Code", "Region Code"), """
Promotion Code=CONVERT(nvarchar(20),s.PromotionCode) COLLATE DATABASE_DEFAULT
Promotion Name=CONVERT(nvarchar(120),s.PromotionName) COLLATE DATABASE_DEFAULT
Promotion Type Code=CONVERT(nvarchar(10),s.PromotionTypeCode) COLLATE DATABASE_DEFAULT
Parameter 1=s.DiscountPercent
Parameter 2=s.DiscountAmount
Parameter Currency Code=CONVERT(nvarchar(3),s.DiscountCurrencyCode) COLLATE DATABASE_DEFAULT
Region Code=CONVERT(nvarchar(10),s.RegionCode) COLLATE DATABASE_DEFAULT
Product Category Key=c.[Product Category Key]
Channel Scope Code=CONVERT(nvarchar(10),s.AppliesToChannelCode) COLLATE DATABASE_DEFAULT
Start Date=s.StartDate
End Date=s.EndDate
Budget Amount=s.BudgetAmountUsd
Source System Code=CONVERT(nvarchar(20),s.SourceSystemCode) COLLATE DATABASE_DEFAULT
""", versioned=True, inferred=True, joins="""
OUTER APPLY (SELECT TOP (1) [Product Category Key] FROM Dimension.[Product Category]
    WHERE [Category Code]=s.AppliesToCategoryCode COLLATE DATABASE_DEFAULT ORDER BY [Valid To] DESC,[Product Category Key]) c""")

    yield package("Rekey_LateArriving", "Fact.Fact Load Hold", """
DECLARE @WarehouseExecutionId bigint;
EXEC etl.usp_LogPackageStart @BatchId=NULL, @PackageName=N'DIM_Rekey_LateArriving',
     @ProjectName=N'WWI_Dimensions', @PackageExecutionId=@WarehouseExecutionId OUTPUT;
EXEC Integration.usp_RekeyLateArrivingDimensions
    @BatchId=@BatchId, @PackageExecutionId=@WarehouseExecutionId;
SELECT @RowsRead=COALESCE(SUM(SourceRowCount),0), @RowsInserted=COALESCE(SUM(InsertRowCount),0),
       @RowsUpdated=COALESCE(SUM(UpdateRowCount),0)
FROM etl.RowCountAudit WHERE PackageExecutionId=@WarehouseExecutionId;
EXEC etl.usp_LogPackageEnd @PackageExecutionId=@WarehouseExecutionId,
     @Status=N'Succeeded', @RowsRead=@RowsRead, @RowsInserted=@RowsInserted, @RowsUpdated=@RowsUpdated;
""")


def main():
    names = []
    for pkg in packages():
        names.append(pkg.name)
        print(Path(pkg.write(str(OUT / (pkg.name + ".dtsx")))).relative_to(ROOT))
    for path in project.write_project(str(OUT), PROJECT, sorted(names), CONNECTIONS):
        print(Path(path).relative_to(ROOT))


if __name__ == "__main__":
    main()
