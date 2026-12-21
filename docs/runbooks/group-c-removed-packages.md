# Group C demo package removals

These packages failed on the integrated SQL Server + SSIS fixture on business
date 2016-05-31 (SSISDB status 4). The first actionable error is shown below.
They were removed from the package builders, projects, estate catalog and
orchestration plan rather than made to pass with stub logic.

| Package | Execution | First actionable error | Reason for removal |
| --- | ---: | --- | --- |
| `SLS_NA_Load_Commission` | 748 | Invalid object name 'stg.CommissionPlan'. | Gross commission, accelerators and house-account discounts need remapping from the deployed plan, accrual and invoice model. |
| `SLS_EU_Load_Commission` | 749 | Invalid object name 'stg.CommissionPlan'. | VAT, country caps, and cash-receipt timing need a separate regional mapping and fixtures. |
| `SLS_APAC_Load_Commission` | 750 | Invalid object name 'stg.CommissionPlan'. | The 4-4-5 calendar, currency and team-split logic need a separate regional mapping and fixtures. |
| `SLS_Export_PartnerFeed` | 753 | Invalid object name 'work.PartnerFeedRow'. | The export needs a working partner/account and EU consent mapping as well as the output share and feed layout. |
| `PRC_Load_ReceiptMatching` | 760 | Invalid object name 'stg.PurchaseOrderHeader'. | Receipt, purchase order and invoice keys and tolerance fields do not match the legacy three-way match; the scorecard still reads the existing receipt fact. |
| `PRC_Load_ContractCompliance` | 761 | Cannot find the object "ContractCompliance" because it does not exist or you do not have permissions. | The package needs a work table and a rewrite against the deployed order, contract-item pricing and preferred-supplier model. |
| `PRC_Export_SupplierStatement` | 763 | Invalid object name 'work.SupplierStatementLine'. | The export needs a compatible statement work schema, supplier balance and VAT mapping, and a file destination. |
| `FIN_Load_WithholdingTax` | 770 | Invalid object name 'stg.WithholdingTaxRate'. | Jurisdiction/rate data, work and reject mappings, and the posting routine need to be reconciled with the deployed finance model. |
| `FIN_Load_CostAllocation` | 771 | Invalid object name 'work.CostAllocationResult'. | The allocation work schema, driver rules and summary mapping require validation together. |
| `FIN_Currency_Revaluation` | 772 | Invalid column name 'QuoteCurrencyCode'. Invalid column name 'CurrencyCode'. | Correcting the rate-column names alone would not validate the open-item valuation and posting rules. |
| `FIN_Close_PeriodLock` | 775 | Invalid column name 'Accounting Period'. | The old query does not match the deployed ledger; safely locking periods requires validating the reconciliation gate and the ledger/calendar model. The reduced finance workflow does not lock any period. |
