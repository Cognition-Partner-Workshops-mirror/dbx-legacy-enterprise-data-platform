"""Emit the WWI_Finance domain packages (ssis/10_finance).

The finance mart builds the AP aging snapshot, loads posted GL journals
within their open ledger period, and compares the GL with the subledgers.

Run:  python3 ssis/10_finance/build_finance_packages.py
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

PROJECT_NAME = "WWI_Finance"
CONNECTIONS = ["WWI_Staging_DB", "WWI_DW_Destination_DB", "WWI_Quarantine_Files"]


# ---------------------------------------------------------------------------
# FIN_Load_ApAging
# ---------------------------------------------------------------------------

AP_AGING_SQL = """
SET NOCOUNT ON;
SET XACT_ABORT ON;

DECLARE @BatchId bigint = ?, @AsOf date = CONVERT(date, NULLIF(?, N'1900-01-01'));
DECLARE @IncludeDisputed bit = ?, @RowsInserted int, @RowsRejected int;
SELECT @AsOf = COALESCE(@AsOf, BusinessDate)
FROM WideWorldImporters_Staging.etl.Batch WHERE BatchId = @BatchId;
DECLARE @MonthEnd date = EOMONTH(@AsOf);

SELECT a.ApInvoiceBusinessKey, a.RegionCode, a.TransactionCurrencyCode, a.OpenAmount,
       a.IsOnHold, a.DiscountDueDate, a.DueDate, terms.DiscountPercent,
       dim.[Supplier Key],
       CASE WHEN a.TransactionCurrencyCode = N'USD' THEN 1 ELSE a.TransactionFxRate END AS FxRate,
       CASE a.RegionCode WHEN N'EU' THEN COALESCE(a.VatRecoverableAmount, 0)
                         WHEN N'APAC' THEN COALESCE(a.GstInputCreditAmount, 0) ELSE 0 END AS RecoverableTax,
       CASE WHEN a.DueDate >= @AsOf THEN 0 WHEN DATEDIFF(day, a.DueDate, @AsOf) <= 30 THEN 1
            WHEN DATEDIFF(day, a.DueDate, @AsOf) <= 60 THEN 2
            WHEN DATEDIFF(day, a.DueDate, @AsOf) <= 90 THEN 3 ELSE 4 END AS Bucket
INTO #OpenItems
FROM WideWorldImporters_Staging.stg.ApInvoice AS a
OUTER APPLY (
    SELECT TOP (1) s.OltpSupplierId, s.SourceSupplierId
    FROM WideWorldImporters_Staging.stg.Supplier AS s
    WHERE s.SupplierBusinessKey = a.SupplierBusinessKey AND s.IsSurvivorRow = 1
    ORDER BY s.BatchId DESC, s.StagingSupplierId DESC
) AS supplier
OUTER APPLY (
    SELECT TOP (1) d.[Supplier Key]
    FROM Dimension.Supplier AS d
    WHERE ((supplier.OltpSupplierId IS NOT NULL AND d.[WWI Supplier ID] = supplier.OltpSupplierId)
           OR (supplier.OltpSupplierId IS NULL AND d.[Source Supplier Reference] =
               supplier.SourceSupplierId COLLATE DATABASE_DEFAULT))
      AND @AsOf >= d.[Valid From] AND @AsOf < d.[Valid To]
    ORDER BY d.[Valid From] DESC, d.[Supplier Key] DESC
) AS dim
OUTER APPLY (
    SELECT TOP (1) t.DiscountPercent
    FROM WideWorldImporters_Staging.stg.PaymentTerms AS t
    WHERE t.PaymentTermsCode = a.PaymentTermsCode AND t.SourceSystemCode = a.SourceSystemCode
      AND (t.RegionCode = a.RegionCode OR t.RegionCode IS NULL)
    ORDER BY CASE WHEN t.RegionCode = a.RegionCode THEN 0 ELSE 1 END, t.BatchId DESC, t.StagingPaymentTermsId DESC
) AS terms
WHERE a.BatchId = @BatchId AND a.InvoiceDate <= @AsOf AND a.OpenAmount <> 0
  AND a.InvoiceStatusCode NOT IN (N'CANC', N'CANCELLED', N'VOID', N'DRAFT')
  AND (@IncludeDisputed = 1 OR a.InvoiceStatusCode NOT IN (N'DISPUTED', N'DISPUTE'));

BEGIN TRANSACTION;

INSERT INTO WideWorldImporters_Staging.etl.RejectedRecord
    (BatchId, ObjectName, BusinessKey, RejectReasonCode, RejectReason, RejectStage)
SELECT @BatchId, N'stg.ApInvoice', ApInvoiceBusinessKey, N'AGING_LOOKUP',
       N'Open invoice has no supplier, region, due date, or positive reporting FX rate.', N'Fact'
FROM #OpenItems
WHERE [Supplier Key] IS NULL OR RegionCode IS NULL OR LEN(RegionCode) > 4
   OR DueDate IS NULL OR COALESCE(FxRate, 0) <= 0;
SET @RowsRejected = @@ROWCOUNT;

WITH balances AS (
    SELECT [Supplier Key], Bucket, COUNT(*) AS Invoices,
           CASE WHEN COUNT(DISTINCT RegionCode) = 1 THEN MAX(RegionCode) ELSE N'UNKN' END AS RegionCode,
           CASE WHEN COUNT(DISTINCT TransactionCurrencyCode) = 1 THEN SUM(OpenAmount) END AS TransactionBalance,
           SUM((OpenAmount - RecoverableTax) * FxRate) AS ReportingBalance,
           SUM(CASE WHEN IsOnHold = 1 THEN (OpenAmount - RecoverableTax) * FxRate ELSE 0 END) AS BlockedBalance,
           SUM(CASE WHEN DiscountDueDate >= @AsOf THEN OpenAmount * FxRate * DiscountPercent / 100.0 END) AS DiscountCapturable,
           SUM(RecoverableTax * FxRate) AS RecoverableTaxReporting
    FROM #OpenItems
    WHERE [Supplier Key] IS NOT NULL AND LEN(RegionCode) <= 4 AND DueDate IS NOT NULL AND FxRate > 0
    GROUP BY [Supplier Key], Bucket
)
SELECT *, CHOOSE(Bucket + 1, N'CURRENT', N'B030', N'B060', N'B090', N'B090P') AS BucketCode
INTO #Balances
FROM balances;

DELETE target
FROM Fact.[Monthly Ap Aging] AS target
WHERE target.[Month End Date Key] = @MonthEnd AND target.[Snapshot Frozen Flag] = 0
  AND EXISTS (SELECT 1 FROM #Balances AS b WHERE b.[Supplier Key] = target.[Supplier Key]);

INSERT INTO Fact.[Monthly Ap Aging]
    ([Month End Date Key], [Supplier Key], [Region Code], [Aging Bucket Code], [Aging Bucket Sort Order],
     [Open Invoice Count], [Balance Transaction Currency], [Balance Reporting], [Not Yet Due Reporting],
     [Blocked For Payment Reporting], [Discount Still Capturable], [Recoverable Tax Reporting],
     [Lineage Key], [Batch Id], [Load Datetime])
SELECT @MonthEnd, b.[Supplier Key], b.RegionCode, b.BucketCode, b.Bucket, b.Invoices,
       b.TransactionBalance, b.ReportingBalance, CASE WHEN b.Bucket = 0 THEN b.ReportingBalance ELSE 0 END,
       b.BlockedBalance, b.DiscountCapturable, b.RecoverableTaxReporting, 0, @BatchId, SYSUTCDATETIME()
FROM #Balances AS b
WHERE NOT EXISTS (
    SELECT 1 FROM Fact.[Monthly Ap Aging] AS f WITH (UPDLOCK, HOLDLOCK)
    WHERE f.[Month End Date Key] = @MonthEnd AND f.[Supplier Key] = b.[Supplier Key]
      AND f.[Aging Bucket Code] = b.BucketCode COLLATE DATABASE_DEFAULT
);
SET @RowsInserted = @@ROWCOUNT;
COMMIT TRANSACTION;

SELECT @RowsInserted, (SELECT COUNT(*) FROM #OpenItems), @RowsRejected;
""".strip()


def build_fin_load_apaging():
    pkg = new_package(
        "FIN_Load_ApAging",
        "Refreshes the monthly AP aging snapshot from open invoices in the batch. Regional "
        "amount rules diverge: NA gross of sales tax, EU net of recoverable VAT, APAC net of "
        "GST input credit.",
        source_system="ORAERP",
        connections=(CONN_DW,),
    )
    pkg.add_parameter("AgingAsOfDate", "1900-01-01", dtype="string",
                      description="Aging as-of date; defaults to the batch business date.")
    pkg.add_parameter("IncludeDisputedInvoices", "False", dtype="bool",
                      description="Disputed invoices are excluded from aging unless the controller asks for them.")

    start = pkg.add(log_package_start(pkg))
    refresh = pkg.add(ExecuteSql(
        "Refresh Monthly AP Aging",
        CONN_DW,
        AP_AGING_SQL,
        result_type="ResultSetType_SingleRow",
        parameter_bindings=[
            ("$Package::BatchId", 0, "LONG"),
            ("$Package::AgingAsOfDate", 1, "NVARCHAR"),
            ("$Package::IncludeDisputedInvoices", 2, "BYTE"),
        ],
        result_bindings=[
            ("0", "User::RowsInserted"),
            ("1", "User::RowsRead"),
            ("2", "User::RowsRejected"),
        ],
        timeout=1800,
    ))
    counts = pkg.add(log_row_count("Fact.Monthly Ap Aging"))
    done = pkg.add(log_package_success())

    pkg.chain(start, refresh, counts, done)
    return pkg

# ---------------------------------------------------------------------------
# FIN_Load_GlPostings
# ---------------------------------------------------------------------------

GL_SQL = """
SET NOCOUNT ON;
SET XACT_ABORT ON;
DECLARE @BatchId bigint = ?, @Period nvarchar(20) = NULLIF(?, N'1900-01');
DECLARE @AllowUnbalanced bit = ?;
DECLARE @Environment nvarchar(10), @BusinessDate date, @RowsInserted int;
SELECT @Environment = EnvironmentCode, @BusinessDate = BusinessDate
FROM WideWorldImporters_Staging.etl.Batch WHERE BatchId = @BatchId;

SELECT gl.*,
       COALESCE(gl.PostedDate, gl.EffectiveDate) AS PostingDate,
       COALESCE(gl.AccountedDebitAmount, gl.EnteredDebitAmount, 0) AS Debit,
       COALESCE(gl.AccountedCreditAmount, gl.EnteredCreditAmount, 0) AS Credit,
       CASE WHEN gl.RegionCode = N'EU' THEN gl.LedgerCode
            ELSE COALESCE(gl.GlAccountSegment1, LEFT(gl.LedgerCode, 4)) END AS LegalEntity,
       cfg.ConfigurationValue AS OpenPeriod
INTO #Posted
FROM WideWorldImporters_Staging.stg.GlJournalLine AS gl
OUTER APPLY (
    SELECT TOP (1) c.ConfigurationValue
    FROM WideWorldImporters_Staging.etl.Configuration AS c
    WHERE c.ConfigurationKey = N'Finance.OpenPeriod.' + gl.LedgerCode
      AND c.EnvironmentCode IN (@Environment, N'ALL')
    ORDER BY CASE WHEN c.EnvironmentCode = @Environment THEN 0 ELSE 1 END
) AS cfg
WHERE gl.BatchId = @BatchId AND gl.IsPosted = 1;

IF @AllowUnbalanced = 0 AND EXISTS (
    SELECT 1 FROM #Posted
    WHERE FiscalPeriodLabel = OpenPeriod AND (@Period IS NULL OR FiscalPeriodLabel = @Period)
    GROUP BY LedgerCode, JournalName, FiscalPeriodLabel
    HAVING ABS(SUM(Debit - Credit)) > 0.005
)
    THROW 50000, 'Posted journal does not balance in its ledger period.', 1;

BEGIN TRANSACTION;

INSERT INTO Fact.[GL Posting] (
    [Posting Date Key], [Effective Date Key], [GL Account Key], [Region Code],
    [Legal Entity Code], [Journal Number], [Journal Line Number], [Journal Source Code],
    [Journal Category Code], [Local Account Code], [Group Account Code], [Statutory Account Code],
    [Ledger Code], [Debit Amount], [Credit Amount], [Signed Amount], [Signed Amount Reporting],
    [Fiscal Year], [Fiscal Period], [Period Status Code], [Reversal Flag], [Manual Journal Flag],
    [Lineage Key], [Batch Id], [Load Datetime]
)
SELECT p.PostingDate, p.EffectiveDate, a.[GL Account Key], p.RegionCode,
       p.LegalEntity, p.JournalName, p.LineNumber, p.JournalSourceCode, p.JournalCategoryCode,
       p.GlAccountCode, a.[Consolidation Account Code], a.[Statutory Account Code],
       p.LedgerCode, p.Debit, p.Credit, p.Debit - p.Credit, p.NetAmountUsd,
       p.FiscalYear, p.FiscalPeriodNumber, N'OPEN', p.IsReversal,
       CASE WHEN p.JournalSourceCode = N'MANUAL' THEN 1 ELSE 0 END,
       0, @BatchId, SYSUTCDATETIME()
FROM #Posted AS p
OUTER APPLY (
    SELECT TOP (1) d.[GL Account Key], d.[Consolidation Account Code], d.[Statutory Account Code]
    FROM Dimension.[GL Account] AS d
    WHERE d.[GL Account Code] = p.GlAccountCode COLLATE DATABASE_DEFAULT
      AND p.PostingDate >= d.[Valid From] AND p.PostingDate < d.[Valid To]
    ORDER BY d.[Valid From] DESC, d.[GL Account Key] DESC
) AS a
WHERE p.FiscalPeriodLabel = p.OpenPeriod AND (@Period IS NULL OR p.FiscalPeriodLabel = @Period)
  AND p.PostingDate <= @BusinessDate
  AND NOT EXISTS (
      SELECT 1 FROM Fact.[GL Posting] AS f WITH (UPDLOCK, HOLDLOCK)
      WHERE f.[Legal Entity Code] = p.LegalEntity COLLATE DATABASE_DEFAULT
        AND f.[Journal Number] = p.JournalName COLLATE DATABASE_DEFAULT
        AND f.[Journal Line Number] = p.LineNumber
        AND f.[Posting Date Key] = p.PostingDate
  );
SET @RowsInserted = @@ROWCOUNT;

INSERT INTO WideWorldImporters_Staging.etl.RejectedRecord
    (BatchId, ObjectName, BusinessKey, RejectReasonCode, RejectReason, RejectStage)
SELECT @BatchId, N'stg.GlJournalLine', GlJournalLineBusinessKey, N'PERIOD_NOT_OPEN',
       N'Posted line does not match the configured open ledger period.', N'Fact'
FROM #Posted
WHERE FiscalPeriodLabel IS NULL OR OpenPeriod IS NULL OR FiscalPeriodLabel <> OpenPeriod
   OR (@Period IS NOT NULL AND FiscalPeriodLabel <> @Period);

DECLARE @RowsRejected int = @@ROWCOUNT;
COMMIT TRANSACTION;

SELECT @RowsInserted, (SELECT COUNT(*) FROM #Posted), @RowsRejected;
""".strip()


def build_fin_load_glpostings():
    pkg = new_package(
        "FIN_Load_GlPostings",
        "Loads posted GL journal lines in the configured open ledger period, "
        "rejecting out-of-period lines and guarding against unbalanced journals.",
        source_system="ORAERP",
        connections=(CONN_DW,),
    )
    pkg.add_parameter("AccountingPeriod", "1900-01", dtype="string",
                      description="Optional fiscal period filter; 1900-01 uses each ledger's open period.")
    pkg.add_parameter("AllowUnbalancedJournals", "False", dtype="bool",
                      description="Legacy switch used when the ERP ships a known one-sided correction.")

    start = pkg.add(log_package_start(pkg))
    load = pkg.add(ExecuteSql(
        "Load Posted Journal Lines",
        CONN_DW,
        GL_SQL,
        result_type="ResultSetType_SingleRow",
        parameter_bindings=[
            ("$Package::BatchId", 0, "LONG"),
            ("$Package::AccountingPeriod", 1, "NVARCHAR"),
            ("$Package::AllowUnbalancedJournals", 2, "BYTE"),
        ],
        result_bindings=[("0", "User::RowsInserted"), ("1", "User::RowsRead"), ("2", "User::RowsRejected")],
        timeout=3600,
    ))
    counts = pkg.add(log_row_count("Fact.GL Posting"))
    done = pkg.add(log_package_success())

    pkg.link(start, load)
    pkg.link(load, counts)
    pkg.link(counts, done)
    return pkg


# ---------------------------------------------------------------------------
# FIN_Reconcile_SubledgerToGl
# ---------------------------------------------------------------------------


RECONCILE_SQL = """
SET NOCOUNT ON;
SET XACT_ABORT ON;
DECLARE @BatchId bigint = ?, @PeriodLabel nvarchar(20) = NULLIF(?, N'1900-01'), @Tolerance int = ?;
DECLARE @Period date = TRY_CONVERT(date, @PeriodLabel + N'-01', 23);
IF @PeriodLabel IS NOT NULL AND @Period IS NULL
    THROW 50000, 'AccountingPeriod must be in YYYY-MM format.', 1;
SELECT @Period = EOMONTH(COALESCE(@Period, BusinessDate))
FROM WideWorldImporters_Staging.etl.Batch WHERE BatchId = @BatchId;

WITH ledger AS (
    SELECT g.[Ledger Code] AS LedgerCode, g.[Region Code] AS RegionCode, a.[Account Class Code] AS AccountClass,
           SUM(CASE WHEN a.[Account Class Code] = N'AP' THEN -g.[Signed Amount Reporting]
                    ELSE g.[Signed Amount Reporting] END) AS Balance,
           COUNT(*) OVER (PARTITION BY g.[Region Code], a.[Account Class Code]) AS LedgerCount
    FROM Fact.[GL Posting] AS g
    JOIN Dimension.[GL Account] AS a ON a.[GL Account Key] = g.[GL Account Key]
    WHERE g.[Effective Date Key] <= @Period AND g.[Ledger Code] IS NOT NULL
      AND a.[Account Class Code] IN (N'AR', N'AP')
    GROUP BY g.[Ledger Code], g.[Region Code], a.[Account Class Code]
), subledger AS (
    SELECT [Region Code] AS RegionCode, N'AR' AS AccountClass, SUM([Balance Reporting]) AS Balance
    FROM Fact.[Monthly Ar Aging] WHERE [Month End Date Key] = @Period GROUP BY [Region Code]
    UNION ALL
    SELECT [Region Code], N'AP', SUM([Balance Reporting])
    FROM Fact.[Monthly Ap Aging] WHERE [Month End Date Key] = @Period GROUP BY [Region Code]
)
SELECT l.LedgerCode, COALESCE(l.RegionCode, s.RegionCode) AS RegionCode,
       COALESCE(l.AccountClass, s.AccountClass) AS AccountClass, s.Balance AS SourceAmount, l.Balance AS TargetAmount,
       s.Balance - l.Balance AS Variance,
       CASE WHEN s.Balance IS NULL OR l.Balance IS NULL OR l.LedgerCount > 1 THEN N'Incomplete'
            WHEN ABS(s.Balance - l.Balance) <= @Tolerance THEN N'Within tolerance' ELSE N'Variance' END AS Status
INTO #Reconciliation
FROM ledger AS l
FULL JOIN subledger AS s ON l.RegionCode = s.RegionCode AND l.AccountClass = s.AccountClass;

BEGIN TRANSACTION;
DELETE FROM WideWorldImporters_Staging.etl.ReconciliationResult
WHERE BatchId = @BatchId AND ReconciliationName = N'Subledger to GL';

INSERT INTO WideWorldImporters_Staging.etl.ReconciliationResult
    (BatchId, ReconciliationName, ObjectName, LedgerCode, AccountingPeriod, AccountCode, RegionCode,
     SourceAmount, TargetAmount, VarianceAmount, VarianceStatus, ExplanationCode)
SELECT @BatchId, N'Subledger to GL', N'Fact.GL Posting', r.LedgerCode, CONVERT(char(7), @Period, 126),
       r.AccountClass, r.RegionCode, r.SourceAmount, r.TargetAmount, r.Variance,
       CASE WHEN r.Status = N'Variance' AND c.ConfigurationValue IS NOT NULL THEN N'Explained' ELSE r.Status END,
       CASE WHEN r.Status = N'Variance' THEN c.ConfigurationValue END
FROM #Reconciliation AS r
OUTER APPLY (
    SELECT TOP (1) cfg.ConfigurationValue
    FROM WideWorldImporters_Staging.etl.Configuration AS cfg
    JOIN WideWorldImporters_Staging.etl.Batch AS batch ON batch.BatchId = @BatchId
    WHERE cfg.ConfigurationKey = CONCAT(N'Finance.KnownVariance.', r.LedgerCode, N'.', r.AccountClass) COLLATE DATABASE_DEFAULT
      AND cfg.EnvironmentCode IN (batch.EnvironmentCode, N'ALL')
    ORDER BY CASE WHEN cfg.EnvironmentCode = batch.EnvironmentCode THEN 0 ELSE 1 END
) AS c;
DECLARE @Written int = @@ROWCOUNT;

INSERT INTO WideWorldImporters_Staging.etl.RejectedRecord
    (BatchId, ObjectName, BusinessKey, RejectReasonCode, RejectReason, RejectStage)
SELECT @BatchId, N'etl.ReconciliationResult', CONCAT(LedgerCode, N'|', RegionCode, N'|', AccountCode),
       N'SUBLEDGER_VARIANCE', N'Subledger comparison is incomplete or outside tolerance.', N'Fact'
FROM WideWorldImporters_Staging.etl.ReconciliationResult
WHERE BatchId = @BatchId AND ReconciliationName = N'Subledger to GL' AND VarianceStatus IN (N'Incomplete', N'Variance');
DECLARE @Rejected int = @@ROWCOUNT;
COMMIT TRANSACTION;
SELECT @Written, @Written, @Rejected;
""".strip()


def build_fin_reconcile_subledger_to_gl():
    pkg = new_package(
        "FIN_Reconcile_SubledgerToGl",
        "Compares the month-end AP and AR aging balances to the corresponding GL account classes "
        "in reporting currency. A missing source or an ambiguous regional ledger is not treated as zero.",
        source_system="ORAERP",
        connections=(CONN_DW,),
    )
    pkg.add_parameter("AccountingPeriod", "1900-01", dtype="string",
                      description="Calendar month end, YYYY-MM; defaults to the batch business month.")
    pkg.add_parameter("VarianceTolerance", 1, dtype="int",
                      description="Absolute reporting-currency tolerance per ledger and account class.")
    start = pkg.add(log_package_start(pkg))
    compare = pkg.add(ExecuteSql(
        "Compare Subledger and GL Balances",
        CONN_DW,
        RECONCILE_SQL,
        result_type="ResultSetType_SingleRow",
        parameter_bindings=[
            ("$Package::BatchId", 0, "LONG"),
            ("$Package::AccountingPeriod", 1, "NVARCHAR"),
            ("$Package::VarianceTolerance", 2, "LONG"),
        ],
        result_bindings=[
            ("0", "User::RowsInserted"),
            ("1", "User::RowsRead"),
            ("2", "User::RowsRejected"),
        ],
    ))
    counts = pkg.add(log_row_count("etl.ReconciliationResult"))
    done = pkg.add(log_package_success())
    pkg.chain(start, compare, counts, done)
    return pkg


BUILDERS = [
    build_fin_load_apaging,
    build_fin_load_glpostings,
    build_fin_reconcile_subledger_to_gl,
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
