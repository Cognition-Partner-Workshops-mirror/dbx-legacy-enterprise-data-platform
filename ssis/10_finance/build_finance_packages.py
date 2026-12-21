"""Emit the WWI_Finance domain packages (ssis/10_finance).

The finance mart is the oldest part of the warehouse and still carries the
rules the controllers wrote when the ERP was cut over: aging buckets are
30/60/90 with a separate "not yet due" bucket, the EU entities are VAT
exclusive, APAC reports on a 4-4-5 calendar, and nothing may post into a
locked period.

Run:  python3 ssis/10_finance/build_finance_packages.py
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
from ssisgen import (Column, DataFlow, DataFlowTask, ExecuteSql,  # noqa: E402
                     date_col, int_col, money_col, str_col)

PROJECT_NAME = "WWI_Finance"
CONNECTIONS = ["WWI_Staging_DB", "WWI_DW_Destination_DB", "WWI_Quarantine_Files"]


def bool_col(name):
    return Column(name, "bool")


def rate_col(name):
    return Column(name, "numeric", precision=18, scale=8)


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


# ---------------------------------------------------------------------------
# FIN_Close_PeriodLock
# ---------------------------------------------------------------------------


def build_fin_close_periodlock():
    pkg = new_package(
        "FIN_Close_PeriodLock",
        "Closes the accounting period once the close sequence has completed: asserts there is no "
        "open reconciliation variance, flips the period status configuration rows per ledger, and "
        "stamps the closing batch. NA and EU close on the calendar month; APAC closes on the last "
        "day of its 4-4-5 period, so the three ledgers are locked separately.",
        source_system="ORAERP",
        connections=(CONN_DW,),
        extra_variables=[("OpenVarianceCount", 0, "int"), ("LockedLedgerCount", 0, "int")],
    )
    pkg.add_parameter("AccountingPeriod", "1900-01", dtype="string", description="Period to lock.")
    pkg.add_parameter("LedgerScope", "ALL", dtype="string",
                      description="ALL, or a single ledger code when one region closes late.")

    start = pkg.add(log_package_start(pkg))
    guard = pkg.add(ExecuteSql(
        "Count Open Variances",
        CONN_DW,
        "SELECT COUNT(*) AS OpenVariances FROM etl.ReconciliationResult "
        "WHERE AccountingPeriod = ? AND VarianceStatus = N'Variance';",
        result_type="ResultSetType_SingleRow",
        parameter_bindings=[("$Package::AccountingPeriod", 0, "NVARCHAR")],
        result_bindings=[("0", "User::OpenVarianceCount")],
    ))
    # Dynamic SQL, because the ledger list is data and the 2011 rewrite that was
    # going to remove this never happened.
    lock = pkg.add(ExecuteSql(
        "Lock Ledgers",
        CONN_DW,
        "DECLARE @sql nvarchar(max) = N'';\n"
        "DECLARE @Period nvarchar(7) = ?;\n"
        "DECLARE @Scope nvarchar(10) = ?;\n"
        "SELECT @sql = @sql + N'UPDATE etl.Configuration SET ConfigurationValue = N''Closed'' "
        "WHERE ConfigurationKey = N''Finance.PeriodStatus.' + LedgerCode + N''';' + CHAR(13)\n"
        "FROM   (SELECT DISTINCT LedgerCode FROM Fact.[GL Posting] WHERE [Accounting Period] = @Period) AS l\n"
        "WHERE  @Scope = N'ALL' OR l.LedgerCode = @Scope;\n"
        "EXEC sp_executesql @sql;",
        parameter_bindings=[
            ("$Package::AccountingPeriod", 0, "NVARCHAR"),
            ("$Package::LedgerScope", 1, "NVARCHAR"),
        ],
    ))
    apac = pkg.add(ExecuteSql(
        "Lock APAC 445 Period",
        CONN_DW,
        "UPDATE etl.Configuration "
        "SET    ConfigurationValue = N'Closed' "
        "WHERE  ConfigurationKey = N'Finance.PeriodStatus.APAC' "
        "AND    EXISTS (SELECT 1 FROM Dimension.Date "
        "               WHERE [Fiscal Period 445] = ? AND [Is Fiscal Period End] = 1 "
        "                 AND [Date] <= CAST(SYSDATETIME() AS date));",
        parameter_bindings=[("$Package::AccountingPeriod", 0, "NVARCHAR")],
    ))
    stamp = pkg.add(ExecuteSql(
        "Stamp Closing Batch",
        CONN_STAGING,
        "UPDATE etl.Batch SET Notes = CONCAT(ISNULL(Notes, N''), N' | period ', ?, N' locked') "
        "WHERE BatchId = ?;",
        parameter_bindings=[
            ("$Package::AccountingPeriod", 0, "NVARCHAR"),
            ("$Package::BatchId", 1, "LONG"),
        ],
    ))
    refuse = pkg.add(ExecuteSql(
        "Refuse Close",
        CONN_STAGING,
        "EXEC etl.usp_LogError @BatchId = ?, @ErrorSeverity = N'Error', @ErrorCode = 51001, "
        "@ErrorDescription = N'Period lock refused: unexplained subledger variances remain.', "
        "@SourceName = N'FIN_Close_PeriodLock';",
        parameter_bindings=[("$Package::BatchId", 0, "LONG")],
        is_stored_procedure=True,
    ))
    counts = pkg.add(log_row_count("etl.Batch"))
    done = pkg.add(log_package_success())

    pkg.link(start, guard)
    pkg.link(guard, lock, expression="@[User::OpenVarianceCount] == 0")
    pkg.link(guard, refuse, expression="@[User::OpenVarianceCount] > 0")
    pkg.link(lock, apac)
    pkg.link(apac, stamp)
    pkg.link(stamp, counts)
    pkg.link(refuse, counts, value="Completion")
    pkg.link(counts, done)
    return pkg


# ---------------------------------------------------------------------------
# FIN_Load_CostAllocation
# ---------------------------------------------------------------------------


def build_fin_load_costallocation():
    pkg = new_package(
        "FIN_Load_CostAllocation",
        "Applies the cost-centre allocation rules: shared-service costs are spread across receiving "
        "cost centres on the driver stored with the rule (headcount, floor area or revenue share), "
        "and the allocated result is folded into the finance close summary aggregate. Allocation "
        "runs in rule-sequence order because later rules allocate the output of earlier ones.",
        source_system="ORAERP",
        connections=(CONN_DW,),
        extra_variables=[("RuleCount", 0, "int"), ("UnallocatedAmount", 0, "decimal")],
    )
    pkg.add_parameter("AccountingPeriod", "1900-01", dtype="string", description="Period being allocated.")
    pkg.add_parameter("AllocationRuleSet", "STANDARD", dtype="string",
                      description="STANDARD or STATUTORY; the statutory set is used for EU entity reporting.")

    start = pkg.add(log_package_start(pkg))
    clear = pkg.add(truncate("work.CostAllocationResult"))
    rules = pkg.add(ExecuteSql(
        "Count Allocation Rules",
        CONN_STAGING,
        "SELECT COUNT(*) AS RuleCount FROM stg.CostCentre AS cc "
        "INNER JOIN stg.CostAllocationRule AS r ON r.SourceCostCentreCode = cc.CostCentreCode "
        "WHERE r.RuleSetCode = ? AND r.IsActive = 1;",
        result_type="ResultSetType_SingleRow",
        parameter_bindings=[("$Package::AllocationRuleSet", 0, "NVARCHAR")],
        result_bindings=[("0", "User::RuleCount")],
    ))
    # Cursor over the rule sequence: each pass allocates one rule and can pick up
    # amounts written by the previous pass, so the loop cannot be set-based.
    allocate = pkg.add(ExecuteSql(
        "Apply Allocation Rules",
        CONN_STAGING,
        "DECLARE @RuleId int, @Driver nvarchar(20), @Source nvarchar(10), @Basis nvarchar(20);\n"
        "DECLARE rule_cur CURSOR LOCAL FAST_FORWARD FOR\n"
        "    SELECT AllocationRuleId, DriverCode, SourceCostCentreCode, AllocationBasisCode\n"
        "    FROM   stg.CostAllocationRule\n"
        "    WHERE  RuleSetCode = ? AND IsActive = 1\n"
        "    ORDER BY RuleSequence;\n"
        "OPEN rule_cur;\n"
        "FETCH NEXT FROM rule_cur INTO @RuleId, @Driver, @Source, @Basis;\n"
        "WHILE @@FETCH_STATUS = 0\n"
        "BEGIN\n"
        "    INSERT INTO work.CostAllocationResult\n"
        "        (AllocationRuleId, SourceCostCentreCode, TargetCostCentreCode, DriverCode,\n"
        "         AllocatedAmount, AccountingPeriod)\n"
        "    SELECT  @RuleId, @Source, t.TargetCostCentreCode, @Driver,\n"
        "            src.PoolAmount * (t.DriverValue / NULLIF(SUM(t.DriverValue) OVER (), 0)),\n"
        "            ?\n"
        "    FROM    stg.CostAllocationTarget AS t\n"
        "    CROSS APPLY (SELECT SUM(Amount) AS PoolAmount\n"
        "                 FROM   stg.CostCentreBalance\n"
        "                 WHERE  CostCentreCode = @Source AND AccountingPeriod = ?) AS src\n"
        "    WHERE   t.AllocationRuleId = @RuleId;\n"
        "    FETCH NEXT FROM rule_cur INTO @RuleId, @Driver, @Source, @Basis;\n"
        "END\n"
        "CLOSE rule_cur;\n"
        "DEALLOCATE rule_cur;",
        parameter_bindings=[
            ("$Package::AllocationRuleSet", 0, "NVARCHAR"),
            ("$Package::AccountingPeriod", 1, "NVARCHAR"),
            ("$Package::AccountingPeriod", 2, "NVARCHAR"),
        ],
    ))
    residual = pkg.add(ExecuteSql(
        "Measure Unallocated Residual",
        CONN_STAGING,
        "SELECT ISNULL(SUM(b.Amount), 0) - ISNULL((SELECT SUM(AllocatedAmount) "
        "FROM work.CostAllocationResult WHERE AccountingPeriod = ?), 0) AS Residual "
        "FROM stg.CostCentreBalance AS b "
        "INNER JOIN stg.CostAllocationRule AS r ON r.SourceCostCentreCode = b.CostCentreCode "
        "WHERE b.AccountingPeriod = ? AND r.RuleSetCode = ? AND r.IsActive = 1;",
        result_type="ResultSetType_SingleRow",
        parameter_bindings=[
            ("$Package::AccountingPeriod", 0, "NVARCHAR"),
            ("$Package::AccountingPeriod", 1, "NVARCHAR"),
            ("$Package::AllocationRuleSet", 2, "NVARCHAR"),
        ],
        result_bindings=[("0", "User::UnallocatedAmount")],
    ))

    columns = [
        int_col("AllocationRuleId"), str_col("SourceCostCentreCode", 10),
        str_col("TargetCostCentreCode", 10), str_col("DriverCode", 20),
        money_col("AllocatedAmount"), str_col("AccountingPeriod", 7),
    ]
    flow = DataFlow("Publish Allocation Summary")
    flow.oledb_source(
        "work CostAllocationResult", CONN_STAGING,
        "SELECT AllocationRuleId, SourceCostCentreCode, TargetCostCentreCode, DriverCode, "
        "AllocatedAmount, AccountingPeriod FROM work.CostAllocationResult "
        "WHERE AccountingPeriod = ?;",
        columns, timeout=900)
    flow.aggregate("Summarise By Target", ["TargetCostCentreCode", "AccountingPeriod"],
                   [("AllocatedAmount", "AllocatedAmount", "SUM"),
                    ("AllocationRuleId", "RuleCount", "COUNTDISTINCT")])
    flow.row_count("Count Summary Rows", "User::RowsInserted")
    flow.oledb_destination("Aggregate Finance Close Summary", CONN_DW,
                           "[Aggregate].[Finance Close Summary]", batch_size=20000)
    publish = pkg.add(DataFlowTask(flow))

    counts = pkg.add(log_row_count("Aggregate.Finance Close Summary"))
    done = pkg.add(log_package_success())

    pkg.link(start, clear)
    pkg.link(clear, rules)
    pkg.link(rules, allocate, expression="@[User::RuleCount] > 0")
    pkg.link(rules, counts, expression="@[User::RuleCount] == 0")
    pkg.link(allocate, residual)
    pkg.link(residual, publish)
    pkg.link(publish, counts)
    pkg.link(counts, done)
    return pkg


# ---------------------------------------------------------------------------
# FIN_Currency_Revaluation
# ---------------------------------------------------------------------------

FX_SQL = """
SELECT  fx.CurrencyCode
,       fx.QuoteCurrencyCode
,       fx.RateDate
,       fx.RateTypeCode
,       fx.ConversionRate
,       fx.RateSourceCode
FROM    stg.FxRate AS fx
WHERE   fx.RateDate = (SELECT MAX(RateDate) FROM stg.FxRate WHERE RateDate <= ?)
AND     fx.RateTypeCode IN ('CLOSING', 'AVERAGE')
""".strip()


def build_fin_currency_revaluation():
    pkg = new_package(
        "FIN_Currency_Revaluation",
        "Month-end revaluation of open foreign-currency items. Balance-sheet items are revalued at "
        "the closing rate and P&L items at the period average, and the unrealised gain or loss is "
        "written back to the payment fact. EU entities revalue against EUR, APAC entities against "
        "the entity currency and NA against USD, which is why the rate lookup is done per ledger.",
        source_system="ORAERP",
        connections=(CONN_DW,),
        extra_variables=[("MissingRateCount", 0, "int"), ("RevaluedItemCount", 0, "int")],
    )
    pkg.add_parameter("RevaluationDate", "1900-01-01", dtype="string",
                      description="Period-end date the closing rate is taken from.")
    pkg.add_parameter("FailOnMissingRate", "True", dtype="bool",
                      description="A missing closing rate normally stops the close.")

    start = pkg.add(log_package_start(pkg))
    clear = pkg.add(truncate("work.FxRevaluationRate"))

    columns = [
        str_col("CurrencyCode", 3), str_col("QuoteCurrencyCode", 3), date_col("RateDate"),
        str_col("RateTypeCode", 10), rate_col("ConversionRate"), str_col("RateSourceCode", 10),
    ]
    flow = DataFlow("Load Closing Rates")
    flow.oledb_source("stg FxRate Closing", CONN_STAGING, FX_SQL, columns, timeout=600)
    flow.derived_column("Derive Inverse Rate", [
        ("InverseRate", "ConversionRate == 0 ? (DT_NUMERIC,18,8)0 : 1 / ConversionRate",
         rate_col("InverseRate")),
        ("IsTriangulated", 'QuoteCurrencyCode != "USD" ? (DT_BOOL)1 : (DT_BOOL)0',
         bool_col("IsTriangulated")),
    ])
    flow.row_count("Count Rates", "User::RowsRead")
    flow.oledb_destination("work FxRevaluationRate", CONN_STAGING, "[work].[FxRevaluationRate]",
                           batch_size=5000)
    rates = pkg.add(DataFlowTask(flow))

    missing = pkg.add(ExecuteSql(
        "Find Missing Rates",
        CONN_STAGING,
        "SELECT COUNT(*) AS MissingRates FROM ("
        "    SELECT DISTINCT c.CurrencyCode FROM stg.ApInvoice AS c "
        "    WHERE c.InvoiceAmount - c.PaidAmount <> 0"
        ") AS open_items "
        "WHERE NOT EXISTS (SELECT 1 FROM work.FxRevaluationRate AS r "
        "                  WHERE r.CurrencyCode = open_items.CurrencyCode "
        "                    AND r.RateTypeCode = N'CLOSING');",
        result_type="ResultSetType_SingleRow",
        result_bindings=[("0", "User::MissingRateCount")],
    ))
    revalue = pkg.add(ExecuteSql(
        "Revalue Open Items",
        CONN_DW,
        "UPDATE p\n"
        "SET    p.[Revalued Functional Amount] = p.[Transaction Amount] * r.ConversionRate\n"
        ",      p.[Unrealised Gain Loss Amount] =\n"
        "           (p.[Transaction Amount] * r.ConversionRate) - p.[Functional Amount]\n"
        ",      p.[Revaluation Rate Date] = r.RateDate\n"
        ",      p.[Revaluation Rate Type] = CASE WHEN p.[Account Class] = N'PL' THEN N'AVERAGE' ELSE N'CLOSING' END\n"
        "FROM   Fact.Payment AS p\n"
        "INNER JOIN work.FxRevaluationRate AS r\n"
        "        ON  r.CurrencyCode = p.[Transaction Currency Code]\n"
        "        AND r.RateTypeCode = CASE WHEN p.[Account Class] = N'PL' THEN N'AVERAGE' ELSE N'CLOSING' END\n"
        "        AND r.QuoteCurrencyCode = CASE\n"
        "                WHEN p.[Ledger Code] LIKE N'EU%'   THEN N'EUR'\n"
        "                WHEN p.[Ledger Code] LIKE N'APAC%' THEN p.[Entity Currency Code]\n"
        "                ELSE N'USD' END\n"
        "WHERE  p.[Open Amount] <> 0;",
    ))
    count_items = pkg.add(ExecuteSql(
        "Count Revalued Items",
        CONN_DW,
        "SELECT COUNT(*) AS RevaluedItems FROM Fact.Payment "
        "WHERE [Revaluation Rate Date] = CAST(? AS date);",
        result_type="ResultSetType_SingleRow",
        parameter_bindings=[("$Package::RevaluationDate", 0, "NVARCHAR")],
        result_bindings=[("0", "User::RevaluedItemCount")],
    ))
    halt = pkg.add(ExecuteSql(
        "Log Missing Rates",
        CONN_STAGING,
        "EXEC etl.usp_LogError @BatchId = ?, @ErrorSeverity = N'Error', @ErrorCode = 51010, "
        "@ErrorDescription = N'Closing FX rate missing for one or more open-item currencies.', "
        "@SourceName = N'FIN_Currency_Revaluation';",
        parameter_bindings=[("$Package::BatchId", 0, "LONG")],
        is_stored_procedure=True,
    ))
    counts = pkg.add(log_row_count("Fact.Payment"))
    done = pkg.add(log_package_success())

    pkg.link(start, clear)
    pkg.link(clear, rates)
    pkg.link(rates, missing)
    pkg.link(missing, revalue,
             expression="@[User::MissingRateCount] == 0 || !@[$Package::FailOnMissingRate]")
    pkg.link(missing, halt,
             expression="@[User::MissingRateCount] > 0 && @[$Package::FailOnMissingRate]")
    pkg.link(revalue, count_items)
    pkg.link(count_items, counts)
    pkg.link(halt, counts, value="Completion")
    pkg.link(counts, done)
    return pkg


# ---------------------------------------------------------------------------
# FIN_Load_WithholdingTax
# ---------------------------------------------------------------------------

WHT_SQL = """
SELECT  l.ApInvoiceLineId
,       l.ApInvoiceKey
,       l.SupplierId
,       l.SupplierTaxRegistrationNumber
,       l.JurisdictionCode
,       l.RegionCode
,       l.LineAmount
,       l.TaxCode
,       l.ServiceCategoryCode
,       ISNULL(t.WithholdingRatePercent, 0)     AS WithholdingRatePercent
,       ISNULL(t.WithholdingThresholdAmount, 0) AS WithholdingThresholdAmount
        /* Three jurisdictions, three completely different rules. NA withholds
           only for 1099-reportable service categories, EU applies the treaty
           rate when the supplier has a registration number, and APAC withholds
           on everything above the local threshold. */
,       CASE
            WHEN l.RegionCode = 'NA'
                 AND l.ServiceCategoryCode IN ('CONS', 'LEGL', 'MEDI', 'RENT')
                THEN l.LineAmount * ISNULL(t.WithholdingRatePercent, 0) / 100
            WHEN l.RegionCode = 'EU'
                 AND NULLIF(l.SupplierTaxRegistrationNumber, '') IS NOT NULL
                THEN l.LineAmount * ISNULL(t.TreatyRatePercent, t.WithholdingRatePercent) / 100
            WHEN l.RegionCode = 'EU'
                THEN l.LineAmount * ISNULL(t.WithholdingRatePercent, 0) / 100
            WHEN l.RegionCode = 'APAC'
                 AND l.LineAmount >= ISNULL(t.WithholdingThresholdAmount, 0)
                THEN l.LineAmount * ISNULL(t.WithholdingRatePercent, 0) / 100
            ELSE 0
        END                                     AS WithholdingAmount
FROM    stg.ApInvoiceLine AS l
LEFT OUTER JOIN stg.WithholdingTaxRate AS t
        ON  t.JurisdictionCode = l.JurisdictionCode
        AND t.ServiceCategoryCode = l.ServiceCategoryCode
        AND l.InvoiceDate BETWEEN t.EffectiveFrom AND ISNULL(t.EffectiveTo, '9999-12-31')
WHERE   l.LoadBatchId = ?
AND     l.LineTypeCode <> 'FREIGHT'
""".strip()


def build_fin_load_withholdingtax():
    pkg = new_package(
        "FIN_Load_WithholdingTax",
        "Splits AP invoice lines into net payable and withholding tax by jurisdiction and writes "
        "the withholding rows into the payment fact. The three regional regimes are genuinely "
        "different: NA 1099 service categories, EU treaty rates keyed on the supplier registration "
        "number, APAC threshold withholding.",
        source_system="ORAERP",
        connections=(CONN_DW,),
        extra_variables=[("UnmappedJurisdictionCount", 0, "int")],
    )
    pkg.add_parameter("JurisdictionScope", "ALL", dtype="string",
                      description="ALL, or a single jurisdiction code for a targeted rerun.")

    start = pkg.add(log_package_start(pkg))
    clear = pkg.add(truncate("work.WithholdingTaxLine"))

    columns = [
        int_col("ApInvoiceLineId"), int_col("ApInvoiceKey"), str_col("SupplierId", 20),
        str_col("SupplierTaxRegistrationNumber", 30), str_col("JurisdictionCode", 10),
        str_col("RegionCode", 4), money_col("LineAmount"), str_col("TaxCode", 10),
        str_col("ServiceCategoryCode", 6), money_col("WithholdingRatePercent"),
        money_col("WithholdingThresholdAmount"), money_col("WithholdingAmount"),
    ]
    flow = DataFlow("Split Withholding Tax")
    flow.oledb_source("stg ApInvoiceLine", CONN_STAGING, WHT_SQL, columns, timeout=1800)
    flow.derived_column("Derive Net Payable", [
        ("NetPayableAmount", "LineAmount - WithholdingAmount", money_col("NetPayableAmount")),
        ("IsWithheld", "WithholdingAmount > 0 ? (DT_BOOL)1 : (DT_BOOL)0", bool_col("IsWithheld")),
        ("WithholdingCertificateRequired",
         'RegionCode == "EU" && WithholdingAmount > 0 ? (DT_BOOL)1 : (DT_BOOL)0',
         bool_col("WithholdingCertificateRequired")),
    ])
    flow.conditional_split("Split Unmapped Jurisdictions", [
        ("Mapped", "WithholdingRatePercent > 0 || WithholdingAmount == 0"),
        ("Unmapped", "WithholdingRatePercent == 0 && WithholdingAmount > 0"),
    ])
    flow.row_count("Count Withholding Lines", "User::RowsRead")
    flow.oledb_destination("work WithholdingTaxLine", CONN_STAGING, "[work].[WithholdingTaxLine]",
                           batch_size=50000)
    flow.branch_destination("Reject Unmapped Jurisdiction", CONN_STAGING,
                            "[err].[WithholdingTaxReject]", "Split Unmapped Jurisdictions", "Unmapped")
    split = pkg.add(DataFlowTask(flow))

    post = pkg.add(exec_proc(
        "Post Withholding To Fact",
        "EXEC Integration.usp_PostWithholdingTax @BatchId = ?, @JurisdictionScope = ?, "
        "@RowsInserted = ? OUTPUT;",
        connection=CONN_DW,
        parameter_bindings=[
            ("$Package::BatchId", 0, "LONG"),
            ("$Package::JurisdictionScope", 1, "NVARCHAR"),
            ("User::RowsInserted", 2, "LONG", "Output"),
        ],
    ))
    certificates = pkg.add(ExecuteSql(
        "Queue EU Withholding Certificates",
        CONN_STAGING,
        "INSERT INTO work.WithholdingCertificateQueue "
        "    (SupplierId, JurisdictionCode, WithholdingAmount, QueuedAtUtc, BatchId) "
        "SELECT SupplierId, JurisdictionCode, SUM(WithholdingAmount), SYSUTCDATETIME(), ? "
        "FROM   work.WithholdingTaxLine "
        "WHERE  WithholdingCertificateRequired = 1 "
        "GROUP BY SupplierId, JurisdictionCode;",
        parameter_bindings=[("$Package::BatchId", 0, "LONG")],
    ))
    counts = pkg.add(log_row_count("Fact.Payment"))
    done = pkg.add(log_package_success())

    pkg.link(start, clear)
    pkg.link(clear, split)
    pkg.link(split, post)
    pkg.link(post, certificates)
    pkg.link(certificates, counts)
    pkg.link(counts, done)
    return pkg


BUILDERS = [
    build_fin_load_apaging,
    build_fin_load_glpostings,
    build_fin_reconcile_subledger_to_gl,
    build_fin_close_periodlock,
    build_fin_load_costallocation,
    build_fin_currency_revaluation,
    build_fin_load_withholdingtax,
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
