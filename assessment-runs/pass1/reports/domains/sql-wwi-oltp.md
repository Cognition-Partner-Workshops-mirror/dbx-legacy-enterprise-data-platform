# Domain appendix: sql-wwi-oltp

Run e1-wwi-pass1 · legacy input 137c0c044ae9f19e3e29f16dabe02a7a863d2fce

Records: 417. Owner role: technical owner. Scope, runtime evidence and unresolved relationships vary by asset.

## Application.DetermineCustomerAccess

ID: sql-wwi-oltp:function:application.determinecustomeraccess. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_function.
Evidence: [sql-wwi-oltp-git.jsonl#L129](../../exports/discovery/sql-wwi-oltp-git.jsonl#L129), [sql-wwi-oltp-objects.jsonl#L18](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L18), [sql-wwi-oltp-objects.csv#L19](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L19).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-024. Questions: Q-005, Q-008.

## DataLoadSimulation.GetAreaCode

ID: sql-wwi-oltp:function:dataloadsimulation.getareacode. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L160](../../exports/discovery/sql-wwi-oltp-git.jsonl#L160).
Resolved: reads → sql-wwi-oltp:table:dataloadsimulation.areacode. Unresolved: 4 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.GetCityLocation

ID: sql-wwi-oltp:function:dataloadsimulation.getcitylocation. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L162](../../exports/discovery/sql-wwi-oltp-git.jsonl#L162).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.GetCustomerCount

ID: sql-wwi-oltp:function:dataloadsimulation.getcustomercount. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L163](../../exports/discovery/sql-wwi-oltp-git.jsonl#L163).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.GetDeliveryMethodID

ID: sql-wwi-oltp:function:dataloadsimulation.getdeliverymethodid. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L164](../../exports/discovery/sql-wwi-oltp-git.jsonl#L164).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.GetPaymentMethodID

ID: sql-wwi-oltp:function:dataloadsimulation.getpaymentmethodid. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L165](../../exports/discovery/sql-wwi-oltp-git.jsonl#L165).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.GetPersonID

ID: sql-wwi-oltp:function:dataloadsimulation.getpersonid. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L166](../../exports/discovery/sql-wwi-oltp-git.jsonl#L166).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.GetStateProvinceID

ID: sql-wwi-oltp:function:dataloadsimulation.getstateprovinceid. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L167](../../exports/discovery/sql-wwi-oltp-git.jsonl#L167).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.GetSupplierCategoryID

ID: sql-wwi-oltp:function:dataloadsimulation.getsuppliercategoryid. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L168](../../exports/discovery/sql-wwi-oltp-git.jsonl#L168).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.GetTransactionTypeID

ID: sql-wwi-oltp:function:dataloadsimulation.gettransactiontypeid. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L169](../../exports/discovery/sql-wwi-oltp-git.jsonl#L169).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Loyalty.ufn_PointsForAmount

ID: sql-wwi-oltp:function:loyalty.ufn_pointsforamount. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_function.
Evidence: [sql-wwi-oltp-git.jsonl#L79](../../exports/discovery/sql-wwi-oltp-git.jsonl#L79), [sql-wwi-oltp-objects.jsonl#L75](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L75), [sql-wwi-oltp-objects.csv#L76](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L76).
Resolved: reads → sql-wwi-oltp:table:loyalty.loyaltyprograms. Unresolved: 7 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-076. Questions: Q-005, Q-008.

## Returns.ufn_RestockingFee

ID: sql-wwi-oltp:function:returns.ufn_restockingfee. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_function.
Evidence: [sql-wwi-oltp-git.jsonl#L78](../../exports/discovery/sql-wwi-oltp-git.jsonl#L78), [sql-wwi-oltp-objects.jsonl#L93](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L93), [sql-wwi-oltp-objects.csv#L94](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L94).
Resolved: reads → sql-wwi-oltp:table:returns.returnreasons. Unresolved: 8 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-076. Questions: Q-005, Q-008.

## Sales.ufn_CommissionRate

ID: sql-wwi-oltp:function:sales.ufn_commissionrate. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_function.
Evidence: [sql-wwi-oltp-git.jsonl#L75](../../exports/discovery/sql-wwi-oltp-git.jsonl#L75), [sql-wwi-oltp-objects.jsonl#L141](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L141), [sql-wwi-oltp-objects.csv#L142](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L142).
Resolved: reads → sql-wwi-oltp:table:sales.commissionplans. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-076. Questions: Q-005, Q-008.

## Sales.ufn_DiscountPercentForCustomer

ID: sql-wwi-oltp:function:sales.ufn_discountpercentforcustomer. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_function.
Evidence: [sql-wwi-oltp-git.jsonl#L74](../../exports/discovery/sql-wwi-oltp-git.jsonl#L74), [sql-wwi-oltp-objects.jsonl#L142](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L142), [sql-wwi-oltp-objects.csv#L143](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L143).
Resolved: reads → sql-wwi-oltp:table:application.extensionattributedefinitions; reads → sql-wwi-oltp:table:application.extensionattributevalues; reads → sql-wwi-oltp:table:loyalty.loyaltymembers; reads → sql-wwi-oltp:table:loyalty.loyaltytiers; reads → sql-wwi-oltp:table:sales.customersegmentassignments; reads → sql-wwi-oltp:table:sales.customersegments. Unresolved: 4 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-128. Questions: Q-005, Q-008.

## Sales.ufn_LineNetAmount

ID: sql-wwi-oltp:function:sales.ufn_linenetamount. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_function.
Evidence: [sql-wwi-oltp-git.jsonl#L73](../../exports/discovery/sql-wwi-oltp-git.jsonl#L73), [sql-wwi-oltp-objects.jsonl#L143](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L143), [sql-wwi-oltp-objects.csv#L144](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L144).
Resolved: none. Unresolved: 7 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-024. Questions: Q-005, Q-008.

## Shipping.ufn_FreightCost

ID: sql-wwi-oltp:function:shipping.ufn_freightcost. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_function.
Evidence: [sql-wwi-oltp-git.jsonl#L77](../../exports/discovery/sql-wwi-oltp-git.jsonl#L77), [sql-wwi-oltp-objects.jsonl#L201](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L201), [sql-wwi-oltp-objects.csv#L204](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L204).
Resolved: reads → sql-wwi-oltp:table:shipping.freightrates. Unresolved: 7 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-091. Questions: Q-005, Q-008.

## Warehouse.ufn_AvailableToPromise

ID: sql-wwi-oltp:function:warehouse.ufn_availabletopromise. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_function.
Evidence: [sql-wwi-oltp-git.jsonl#L76](../../exports/discovery/sql-wwi-oltp-git.jsonl#L76), [sql-wwi-oltp-objects.jsonl#L232](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L232), [sql-wwi-oltp-objects.csv#L235](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L235).
Resolved: reads → sql-wwi-oltp:table:sales.orderallocations; reads → sql-wwi-oltp:table:warehouse.bincontents; reads → sql-wwi-oltp:table:warehouse.bins; reads → sql-wwi-oltp:table:warehouse.stocktransferlines; reads → sql-wwi-oltp:table:warehouse.stocktransfers. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-128. Questions: Q-005, Q-008.

## Website.CalculateCustomerPrice

ID: sql-wwi-oltp:function:website.calculatecustomerprice. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_function.
Evidence: [sql-wwi-oltp-git.jsonl#L384](../../exports/discovery/sql-wwi-oltp-git.jsonl#L384), [sql-wwi-oltp-objects.jsonl#L243](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L243), [sql-wwi-oltp-objects.csv#L246](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L246).
Resolved: reads → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:sales.specialdeals; reads → sql-wwi-oltp:table:warehouse.stockitems; reads → sql-wwi-oltp:table:warehouse.stockitemstockgroups. Unresolved: 11 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-119. Questions: Q-005, Q-008.

## Ecommerce.tr_CartLines_MaintainCartTotals

ID: sql-wwi-oltp:other:ecommerce.tr_cartlines_maintaincarttotals. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L126](../../exports/discovery/sql-wwi-oltp-git.jsonl#L126), [sql-wwi-oltp-objects.jsonl#L41](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L41), [sql-wwi-oltp-objects.csv#L42](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L42).
Resolved: reads → sql-wwi-oltp:table:ecommerce.cartheaders; reads → sql-wwi-oltp:table:ecommerce.cartlines. Unresolved: 6 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-134. Questions: Q-005, Q-008.

## Loyalty.tr_LoyaltyPointsLedger_MaintainBalance

ID: sql-wwi-oltp:other:loyalty.tr_loyaltypointsledger_maintainbalance. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L125](../../exports/discovery/sql-wwi-oltp-git.jsonl#L125), [sql-wwi-oltp-objects.jsonl#L74](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L74), [sql-wwi-oltp-objects.csv#L75](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L75).
Resolved: reads → sql-wwi-oltp:table:loyalty.loyaltymembers; reads → sql-wwi-oltp:table:loyalty.loyaltypointsledger. Unresolved: 6 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-127. Questions: Q-005, Q-008.

## PF_TransactionDate

ID: sql-wwi-oltp:other:pf_transactiondate. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L290](../../exports/discovery/sql-wwi-oltp-git.jsonl#L290).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## PF_TransactionDateTime

ID: sql-wwi-oltp:other:pf_transactiondatetime. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L291](../../exports/discovery/sql-wwi-oltp-git.jsonl#L291).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## PS_TransactionDate

ID: sql-wwi-oltp:other:ps_transactiondate. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L292](../../exports/discovery/sql-wwi-oltp-git.jsonl#L292).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## PS_TransactionDateTime

ID: sql-wwi-oltp:other:ps_transactiondatetime. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L293](../../exports/discovery/sql-wwi-oltp-git.jsonl#L293).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Sales.tr_CustomerPayments_MaintainCreditPosition

ID: sql-wwi-oltp:other:sales.tr_customerpayments_maintaincreditposition. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L122](../../exports/discovery/sql-wwi-oltp-git.jsonl#L122), [sql-wwi-oltp-objects.jsonl#L137](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L137), [sql-wwi-oltp-objects.csv#L138](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L138).
Resolved: reads → sql-wwi-oltp:table:sales.customercreditholds; reads → sql-wwi-oltp:table:sales.customerpayments; reads → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:sales.invoices; reads → sql-wwi-oltp:table:sales.paymentallocations; writes → sql-wwi-oltp:table:sales.customercreditholds. Unresolved: 7 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-136. Questions: Q-005, Q-008.

## Sales.tr_OrderLines_MaintainOrderTotals

ID: sql-wwi-oltp:other:sales.tr_orderlines_maintainordertotals. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L121](../../exports/discovery/sql-wwi-oltp-git.jsonl#L121), [sql-wwi-oltp-objects.jsonl#L138](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L138), [sql-wwi-oltp-objects.csv#L139](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L139).
Resolved: reads → sql-wwi-oltp:table:sales.orderlines; reads → sql-wwi-oltp:table:sales.orders. Unresolved: 5 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-127. Questions: Q-005, Q-008.

## Sales.tr_Orders_Amendment

ID: sql-wwi-oltp:other:sales.tr_orders_amendment. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L119](../../exports/discovery/sql-wwi-oltp-git.jsonl#L119), [sql-wwi-oltp-objects.jsonl#L139](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L139), [sql-wwi-oltp-objects.csv#L140](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L140).
Resolved: reads → sql-wwi-oltp:table:sales.orderamendments; reads → sql-wwi-oltp:table:sales.orders; writes → sql-wwi-oltp:table:sales.orderamendments. Unresolved: 9 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-129. Questions: Q-005, Q-008.

## Sales.tr_Orders_DeletionLog

ID: sql-wwi-oltp:other:sales.tr_orders_deletionlog. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L120](../../exports/discovery/sql-wwi-oltp-git.jsonl#L120), [sql-wwi-oltp-objects.jsonl#L140](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L140), [sql-wwi-oltp-objects.csv#L141](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L141).
Resolved: reads → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:sales.orderlines; writes → sql-wwi-oltp:table:integration.deletedrowlog; writes → sql-wwi-oltp:table:sales.orderdeletionlog. Unresolved: 4 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-127. Questions: Q-005, Q-008.

## Warehouse.tr_StockItems_DeletionLog

ID: sql-wwi-oltp:other:warehouse.tr_stockitems_deletionlog. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L124](../../exports/discovery/sql-wwi-oltp-git.jsonl#L124), [sql-wwi-oltp-objects.jsonl#L230](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L230), [sql-wwi-oltp-objects.csv#L233](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L233).
Resolved: reads → sql-wwi-oltp:table:warehouse.stockitemholdings; writes → sql-wwi-oltp:table:integration.deletedrowlog; writes → sql-wwi-oltp:table:warehouse.stockitemdeletionlog. Unresolved: 5 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-123. Questions: Q-005, Q-008.

## Warehouse.tr_StockMovementDetails_MaintainHoldings

ID: sql-wwi-oltp:other:warehouse.tr_stockmovementdetails_maintainholdings. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L123](../../exports/discovery/sql-wwi-oltp-git.jsonl#L123), [sql-wwi-oltp-objects.jsonl#L231](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L231), [sql-wwi-oltp-objects.csv#L234](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L234).
Resolved: reads → sql-wwi-oltp:table:warehouse.bincontents; reads → sql-wwi-oltp:table:warehouse.stockitemholdings. Unresolved: 7 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-127. Questions: Q-005, Q-008.

## Website.OrderIDList

ID: sql-wwi-oltp:other:website.orderidlist. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L396](../../exports/discovery/sql-wwi-oltp-git.jsonl#L396).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Website.OrderLineList

ID: sql-wwi-oltp:other:website.orderlinelist. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L397](../../exports/discovery/sql-wwi-oltp-git.jsonl#L397).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Website.OrderList

ID: sql-wwi-oltp:other:website.orderlist. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L398](../../exports/discovery/sql-wwi-oltp-git.jsonl#L398).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Website.SensorDataList

ID: sql-wwi-oltp:other:website.sensordatalist. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L399](../../exports/discovery/sql-wwi-oltp-git.jsonl#L399).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Application.FilterCustomersBySalesTerritoryRole

ID: sql-wwi-oltp:policy:application.filtercustomersbysalesterritoryrole. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L245](../../exports/discovery/sql-wwi-oltp-git.jsonl#L245).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Application.AddRoleMemberIfNonexistent

ID: sql-wwi-oltp:procedure:application.addrolememberifnonexistent. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L130](../../exports/discovery/sql-wwi-oltp-git.jsonl#L130), [sql-wwi-oltp-objects.jsonl#L1](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L1), [sql-wwi-oltp-objects.csv#L2](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L2).
Resolved: none. Unresolved: 10 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-023. Questions: Q-005, Q-008.

## Application.Configuration_ApplyAuditing

ID: sql-wwi-oltp:procedure:application.configuration_applyauditing. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L131](../../exports/discovery/sql-wwi-oltp-git.jsonl#L131), [sql-wwi-oltp-objects.jsonl#L4](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L4), [sql-wwi-oltp-objects.csv#L5](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L5).
Resolved: none. Unresolved: 20 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-023. Questions: Q-005, Q-008.

## Application.Configuration_ApplyColumnstoreIndexing

ID: sql-wwi-oltp:procedure:application.configuration_applycolumnstoreindexing. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L132](../../exports/discovery/sql-wwi-oltp-git.jsonl#L132), [sql-wwi-oltp-objects.jsonl#L5](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L5), [sql-wwi-oltp-objects.csv#L6](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L6).
Resolved: none. Unresolved: 27 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-023. Questions: Q-005, Q-008.

## Application.Configuration_ApplyFullTextIndexing

ID: sql-wwi-oltp:procedure:application.configuration_applyfulltextindexing. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L133](../../exports/discovery/sql-wwi-oltp-git.jsonl#L133), [sql-wwi-oltp-objects.jsonl#L6](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L6), [sql-wwi-oltp-objects.csv#L7](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L7).
Resolved: none. Unresolved: 31 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-023. Questions: Q-005, Q-008.

## Application.Configuration_ApplyPartitioning

ID: sql-wwi-oltp:procedure:application.configuration_applypartitioning. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L134](../../exports/discovery/sql-wwi-oltp-git.jsonl#L134), [sql-wwi-oltp-objects.jsonl#L7](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L7), [sql-wwi-oltp-objects.csv#L8](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L8).
Resolved: none. Unresolved: 41 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-023. Questions: Q-005, Q-008.

## Application.Configuration_ApplyRowLevelSecurity

ID: sql-wwi-oltp:procedure:application.configuration_applyrowlevelsecurity. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L135](../../exports/discovery/sql-wwi-oltp-git.jsonl#L135), [sql-wwi-oltp-objects.jsonl#L8](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L8), [sql-wwi-oltp-objects.csv#L9](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L9).
Resolved: none. Unresolved: 13 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-023. Questions: Q-005, Q-008.

## Application.Configuration_ConfigureForEnterpriseEdition

ID: sql-wwi-oltp:procedure:application.configuration_configureforenterpriseedition. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L136](../../exports/discovery/sql-wwi-oltp-git.jsonl#L136), [sql-wwi-oltp-objects.jsonl#L9](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L9), [sql-wwi-oltp-objects.csv#L10](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L10).
Resolved: none. Unresolved: 5 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-023. Questions: Q-005, Q-008.

## Application.Configuration_DisableInMemory

ID: sql-wwi-oltp:procedure:application.configuration_disableinmemory. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L137](../../exports/discovery/sql-wwi-oltp-git.jsonl#L137).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Application.Configuration_EnableInMemory

ID: sql-wwi-oltp:procedure:application.configuration_enableinmemory. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Refactor — High risk or temporal row-by-row procedure; set-oriented refactor for owner review. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L138](../../exports/discovery/sql-wwi-oltp-git.jsonl#L138), [sql-wwi-oltp-objects.jsonl#L10](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L10), [sql-wwi-oltp-objects.csv#L11](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L11).
Resolved: none. Unresolved: 44 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-023. Questions: Q-005, Q-008.

## Application.Configuration_PrepareForAzureStandard

ID: sql-wwi-oltp:procedure:application.configuration_prepareforazurestandard. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L139](../../exports/discovery/sql-wwi-oltp-git.jsonl#L139).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Application.Configuration_RemoveAuditing

ID: sql-wwi-oltp:procedure:application.configuration_removeauditing. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L140](../../exports/discovery/sql-wwi-oltp-git.jsonl#L140), [sql-wwi-oltp-objects.jsonl#L11](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L11), [sql-wwi-oltp-objects.csv#L12](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L12).
Resolved: none. Unresolved: 16 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-023. Questions: Q-005, Q-008.

## Application.Configuration_RemoveColumnstoreIndexing

ID: sql-wwi-oltp:procedure:application.configuration_removecolumnstoreindexing. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L141](../../exports/discovery/sql-wwi-oltp-git.jsonl#L141).
Resolved: none. Unresolved: 29 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Application.Configuration_RemoveRowLevelSecurity

ID: sql-wwi-oltp:procedure:application.configuration_removerowlevelsecurity. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L142](../../exports/discovery/sql-wwi-oltp-git.jsonl#L142), [sql-wwi-oltp-objects.jsonl#L12](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L12), [sql-wwi-oltp-objects.csv#L13](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L13).
Resolved: none. Unresolved: 10 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-023. Questions: Q-005, Q-008.

## Application.CreateRoleIfNonexistent

ID: sql-wwi-oltp:procedure:application.createroleifnonexistent. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L143](../../exports/discovery/sql-wwi-oltp-git.jsonl#L143), [sql-wwi-oltp-objects.jsonl#L15](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L15), [sql-wwi-oltp-objects.csv#L16](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L16).
Resolved: none. Unresolved: 10 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-023. Questions: Q-005, Q-008.

## DataLoadSimulation.AddSpecialDeals

ID: sql-wwi-oltp:procedure:dataloadsimulation.addspecialdeals. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L170](../../exports/discovery/sql-wwi-oltp-git.jsonl#L170).
Resolved: reads → sql-wwi-oltp:table:sales.buyinggroups; reads → sql-wwi-oltp:table:warehouse.stockgroups; writes → sql-wwi-oltp:table:sales.specialdeals. Unresolved: 4 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.Configuration_ApplyDataLoadSimulationProcedures

ID: sql-wwi-oltp:procedure:dataloadsimulation.configuration_applydataloadsimulationprocedures. Depth: inventory. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-objects.jsonl#L33](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L33), [sql-wwi-oltp-objects.csv#L34](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L34).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-023. Questions: Q-005, Q-008.

## DataLoadSimulation.Configuration_RemoveDataLoadSimulationProcedures

ID: sql-wwi-oltp:procedure:dataloadsimulation.configuration_removedataloadsimulationprocedures. Depth: inventory. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-objects.jsonl#L34](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L34), [sql-wwi-oltp-objects.csv#L35](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L35).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-023. Questions: Q-005, Q-008.

## DataLoadSimulation.CreateCustomerOrders

ID: sql-wwi-oltp:procedure:dataloadsimulation.createcustomerorders. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L171](../../exports/discovery/sql-wwi-oltp-git.jsonl#L171).
Resolved: reads → sql-wwi-oltp:table:sales.orderlines; reads → sql-wwi-oltp:table:warehouse.stockitems; writes → sql-wwi-oltp:table:sales.orderlines; writes → sql-wwi-oltp:table:sales.orders. Unresolved: 13 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.DailyProcessToCreateHistory

ID: sql-wwi-oltp:procedure:dataloadsimulation.dailyprocesstocreatehistory. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L172](../../exports/discovery/sql-wwi-oltp-git.jsonl#L172).
Resolved: none. Unresolved: 86 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.DeactivateTemporalTablesBeforeDataLoad

ID: sql-wwi-oltp:procedure:dataloadsimulation.deactivatetemporaltablesbeforedataload. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Refactor — High risk or temporal row-by-row procedure; set-oriented refactor for owner review. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L173](../../exports/discovery/sql-wwi-oltp-git.jsonl#L173), [sql-wwi-oltp-objects.jsonl#L35](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L35), [sql-wwi-oltp-objects.csv#L36](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L36).
Resolved: reads → sql-wwi-oltp:table:application.cities; reads → sql-wwi-oltp:table:application.countries; reads → sql-wwi-oltp:table:application.deliverymethods; reads → sql-wwi-oltp:table:application.paymentmethods; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:application.stateprovinces; reads → sql-wwi-oltp:table:application.transactiontypes; reads → sql-wwi-oltp:table:purchasing.suppliercategories; reads → sql-wwi-oltp:table:purchasing.suppliers; reads → sql-wwi-oltp:table:sales.buyinggroups; reads → sql-wwi-oltp:table:sales.customercategories; reads → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:warehouse.coldroomtemperatures; reads → sql-wwi-oltp:table:warehouse.colors; reads → sql-wwi-oltp:table:warehouse.packagetypes; reads → sql-wwi-oltp:table:warehouse.stockgroups; reads → sql-wwi-oltp:table:warehouse.stockitems. Unresolved: 89 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-110. Questions: Q-005, Q-008.

## DataLoadSimulation.GetBogativePhoneNumber

ID: sql-wwi-oltp:procedure:dataloadsimulation.getbogativephonenumber. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L161](../../exports/discovery/sql-wwi-oltp-git.jsonl#L161).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.GetBogativePostalCode

ID: sql-wwi-oltp:procedure:dataloadsimulation.getbogativepostalcode. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L174](../../exports/discovery/sql-wwi-oltp-git.jsonl#L174).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.GetBuyingGroupDomain

ID: sql-wwi-oltp:procedure:dataloadsimulation.getbuyinggroupdomain. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L175](../../exports/discovery/sql-wwi-oltp-git.jsonl#L175).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.GetFicticiousName

ID: sql-wwi-oltp:procedure:dataloadsimulation.getficticiousname. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L176](../../exports/discovery/sql-wwi-oltp-git.jsonl#L176).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.GetRandomBuyingGroup

ID: sql-wwi-oltp:procedure:dataloadsimulation.getrandombuyinggroup. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L177](../../exports/discovery/sql-wwi-oltp-git.jsonl#L177).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.GetRandomBuyingGroupNotInUse

ID: sql-wwi-oltp:procedure:dataloadsimulation.getrandombuyinggroupnotinuse. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L178](../../exports/discovery/sql-wwi-oltp-git.jsonl#L178).
Resolved: none. Unresolved: 4 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.GetRandomCity

ID: sql-wwi-oltp:procedure:dataloadsimulation.getrandomcity. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L179](../../exports/discovery/sql-wwi-oltp-git.jsonl#L179).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.GetRandomCustomer

ID: sql-wwi-oltp:procedure:dataloadsimulation.getrandomcustomer. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L180](../../exports/discovery/sql-wwi-oltp-git.jsonl#L180).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.GetRandomCustomerCategory

ID: sql-wwi-oltp:procedure:dataloadsimulation.getrandomcustomercategory. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L181](../../exports/discovery/sql-wwi-oltp-git.jsonl#L181).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.GetRandomDeliveryMethod

ID: sql-wwi-oltp:procedure:dataloadsimulation.getrandomdeliverymethod. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L182](../../exports/discovery/sql-wwi-oltp-git.jsonl#L182).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.GetRandomEmployeePerson

ID: sql-wwi-oltp:procedure:dataloadsimulation.getrandomemployeeperson. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L183](../../exports/discovery/sql-wwi-oltp-git.jsonl#L183).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.GetRandomPaymentDays

ID: sql-wwi-oltp:procedure:dataloadsimulation.getrandompaymentdays. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L184](../../exports/discovery/sql-wwi-oltp-git.jsonl#L184).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.GetRandomSalesPersonID

ID: sql-wwi-oltp:procedure:dataloadsimulation.getrandomsalespersonid. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L185](../../exports/discovery/sql-wwi-oltp-git.jsonl#L185).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.GetRandomSecondaryAddress

ID: sql-wwi-oltp:procedure:dataloadsimulation.getrandomsecondaryaddress. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L186](../../exports/discovery/sql-wwi-oltp-git.jsonl#L186).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.GetRandomStockItemToAdjust

ID: sql-wwi-oltp:procedure:dataloadsimulation.getrandomstockitemtoadjust. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L187](../../exports/discovery/sql-wwi-oltp-git.jsonl#L187).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.GetRandomStreet

ID: sql-wwi-oltp:procedure:dataloadsimulation.getrandomstreet. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L188](../../exports/discovery/sql-wwi-oltp-git.jsonl#L188).
Resolved: none. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.GetRandomStreetName

ID: sql-wwi-oltp:procedure:dataloadsimulation.getrandomstreetname. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L189](../../exports/discovery/sql-wwi-oltp-git.jsonl#L189).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.GetRandomStreetSuffix

ID: sql-wwi-oltp:procedure:dataloadsimulation.getrandomstreetsuffix. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L190](../../exports/discovery/sql-wwi-oltp-git.jsonl#L190).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.InvoicePickedOrders

ID: sql-wwi-oltp:procedure:dataloadsimulation.invoicepickedorders. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L191](../../exports/discovery/sql-wwi-oltp-git.jsonl#L191).
Resolved: reads → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:sales.invoicelines; reads → sql-wwi-oltp:table:sales.invoices; reads → sql-wwi-oltp:table:sales.orderlines; reads → sql-wwi-oltp:table:sales.orders; reads → sql-wwi-oltp:table:warehouse.stockitemholdings; reads → sql-wwi-oltp:table:warehouse.stockitems; writes → sql-wwi-oltp:table:sales.customertransactions; writes → sql-wwi-oltp:table:sales.invoicelines; writes → sql-wwi-oltp:table:sales.invoices; writes → sql-wwi-oltp:table:sales.orderlines; writes → sql-wwi-oltp:table:sales.orders; writes → sql-wwi-oltp:table:warehouse.stockitemtransactions. Unresolved: 15 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.PaySuppliers

ID: sql-wwi-oltp:procedure:dataloadsimulation.paysuppliers. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L192](../../exports/discovery/sql-wwi-oltp-git.jsonl#L192).
Resolved: reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:purchasing.suppliertransactions; writes → sql-wwi-oltp:table:purchasing.suppliertransactions. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.PerformStocktake

ID: sql-wwi-oltp:procedure:dataloadsimulation.performstocktake. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L193](../../exports/discovery/sql-wwi-oltp-git.jsonl#L193).
Resolved: writes → sql-wwi-oltp:table:warehouse.stockitemholdings; writes → sql-wwi-oltp:table:warehouse.stockitemtransactions. Unresolved: 9 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.PickStockForCustomerOrders

ID: sql-wwi-oltp:procedure:dataloadsimulation.pickstockforcustomerorders. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L194](../../exports/discovery/sql-wwi-oltp-git.jsonl#L194).
Resolved: reads → sql-wwi-oltp:table:sales.invoices; reads → sql-wwi-oltp:table:sales.orderlines; reads → sql-wwi-oltp:table:sales.orders; writes → sql-wwi-oltp:table:sales.orderlines; writes → sql-wwi-oltp:table:sales.orders. Unresolved: 21 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.PlaceSupplierOrders

ID: sql-wwi-oltp:procedure:dataloadsimulation.placesupplierorders. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L195](../../exports/discovery/sql-wwi-oltp-git.jsonl#L195).
Resolved: reads → sql-wwi-oltp:table:purchasing.suppliers; writes → sql-wwi-oltp:table:purchasing.purchaseorderlines; writes → sql-wwi-oltp:table:purchasing.purchaseorders. Unresolved: 7 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.PopulateColdRoomTemperatures_temp

ID: sql-wwi-oltp:procedure:dataloadsimulation.populatecoldroomtemperatures_temp. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L196](../../exports/discovery/sql-wwi-oltp-git.jsonl#L196).
Resolved: writes → sql-wwi-oltp:table:dataloadsimulation.coldroomtemperatures_temp. Unresolved: 8 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.PopulateDataTo180DaysAgo

ID: sql-wwi-oltp:procedure:dataloadsimulation.populatedatato180daysago. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L197](../../exports/discovery/sql-wwi-oltp-git.jsonl#L197).
Resolved: reads → sql-wwi-oltp:table:sales.orders. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.PopulateDataToCurrentDate

ID: sql-wwi-oltp:procedure:dataloadsimulation.populatedatatocurrentdate. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L198](../../exports/discovery/sql-wwi-oltp-git.jsonl#L198), [sql-wwi-oltp-objects.jsonl#L36](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L36), [sql-wwi-oltp-objects.csv#L37](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L37).
Resolved: reads → sql-wwi-oltp:table:sales.orders. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-127. Questions: Q-005, Q-008.

## DataLoadSimulation.PopulateOneDayOfHistory

ID: sql-wwi-oltp:procedure:dataloadsimulation.populateonedayofhistory. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L199](../../exports/discovery/sql-wwi-oltp-git.jsonl#L199).
Resolved: reads → sql-wwi-oltp:table:sales.orders. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.ProcessCustomerPayments

ID: sql-wwi-oltp:procedure:dataloadsimulation.processcustomerpayments. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L200](../../exports/discovery/sql-wwi-oltp-git.jsonl#L200).
Resolved: reads → sql-wwi-oltp:table:sales.customertransactions; writes → sql-wwi-oltp:table:sales.customertransactions. Unresolved: 4 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.ReactivateTemporalTablesAfterDataLoad

ID: sql-wwi-oltp:procedure:dataloadsimulation.reactivatetemporaltablesafterdataload. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L201](../../exports/discovery/sql-wwi-oltp-git.jsonl#L201), [sql-wwi-oltp-objects.jsonl#L37](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L37), [sql-wwi-oltp-objects.csv#L38](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L38).
Resolved: reads → sql-wwi-oltp:table:application.cities; reads → sql-wwi-oltp:table:application.cities_archive; reads → sql-wwi-oltp:table:application.countries; reads → sql-wwi-oltp:table:application.countries_archive; reads → sql-wwi-oltp:table:application.deliverymethods; reads → sql-wwi-oltp:table:application.deliverymethods_archive; reads → sql-wwi-oltp:table:application.paymentmethods; reads → sql-wwi-oltp:table:application.paymentmethods_archive; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:application.people_archive; reads → sql-wwi-oltp:table:application.stateprovinces; reads → sql-wwi-oltp:table:application.stateprovinces_archive; reads → sql-wwi-oltp:table:application.transactiontypes; reads → sql-wwi-oltp:table:application.transactiontypes_archive; reads → sql-wwi-oltp:table:purchasing.suppliercategories; reads → sql-wwi-oltp:table:purchasing.suppliercategories_archive; reads → sql-wwi-oltp:table:purchasing.suppliers; reads → sql-wwi-oltp:table:purchasing.suppliers_archive; reads → sql-wwi-oltp:table:sales.buyinggroups; reads → sql-wwi-oltp:table:sales.buyinggroups_archive; reads → sql-wwi-oltp:table:sales.customercategories; reads → sql-wwi-oltp:table:sales.customercategories_archive; reads → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:sales.customers_archive; reads → sql-wwi-oltp:table:warehouse.coldroomtemperatures; reads → sql-wwi-oltp:table:warehouse.coldroomtemperatures_archive; reads → sql-wwi-oltp:table:warehouse.colors; reads → sql-wwi-oltp:table:warehouse.colors_archive; reads → sql-wwi-oltp:table:warehouse.packagetypes; reads → sql-wwi-oltp:table:warehouse.packagetypes_archive; reads → sql-wwi-oltp:table:warehouse.stockgroups; reads → sql-wwi-oltp:table:warehouse.stockgroups_archive; reads → sql-wwi-oltp:table:warehouse.stockitems; reads → sql-wwi-oltp:table:warehouse.stockitems_archive. Unresolved: 38 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-110. Questions: Q-005, Q-008.

## DataLoadSimulation.ReceivePurchaseOrders

ID: sql-wwi-oltp:procedure:dataloadsimulation.receivepurchaseorders. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L202](../../exports/discovery/sql-wwi-oltp-git.jsonl#L202).
Resolved: reads → sql-wwi-oltp:table:application.paymentmethods; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:application.transactiontypes; reads → sql-wwi-oltp:table:purchasing.purchaseorderlines; reads → sql-wwi-oltp:table:purchasing.purchaseorders; reads → sql-wwi-oltp:table:warehouse.stockitems; writes → sql-wwi-oltp:table:purchasing.purchaseorderlines; writes → sql-wwi-oltp:table:purchasing.purchaseorders; writes → sql-wwi-oltp:table:purchasing.suppliertransactions; writes → sql-wwi-oltp:table:warehouse.stockitemtransactions. Unresolved: 11 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.RecordDeliveryVanTemperatures

ID: sql-wwi-oltp:procedure:dataloadsimulation.recorddeliveryvantemperatures. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L203](../../exports/discovery/sql-wwi-oltp-git.jsonl#L203).
Resolved: writes → sql-wwi-oltp:table:warehouse.vehicletemperatures. Unresolved: 8 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.RecordInvoiceDeliveries

ID: sql-wwi-oltp:procedure:dataloadsimulation.recordinvoicedeliveries. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L204](../../exports/discovery/sql-wwi-oltp-git.jsonl#L204).
Resolved: reads → sql-wwi-oltp:table:application.cities; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:sales.invoices; writes → sql-wwi-oltp:table:sales.invoices. Unresolved: 15 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Integration.GetCityUpdates

ID: sql-wwi-oltp:procedure:integration.getcityupdates. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L209](../../exports/discovery/sql-wwi-oltp-git.jsonl#L209), [sql-wwi-oltp-objects.jsonl#L48](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L48), [sql-wwi-oltp-objects.csv#L49](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L49).
Resolved: reads → sql-wwi-oltp:table:application.cities; reads → sql-wwi-oltp:table:application.cities_archive; reads → sql-wwi-oltp:table:application.countries; reads → sql-wwi-oltp:table:application.countries_archive; reads → sql-wwi-oltp:table:application.stateprovinces; reads → sql-wwi-oltp:table:application.stateprovinces_archive. Unresolved: 36 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-098. Questions: Q-005, Q-008.

## Integration.GetCustomerUpdates

ID: sql-wwi-oltp:procedure:integration.getcustomerupdates. Depth: deep. Fixture presence: True; drift: none.
Disposition: Refactor — High risk or temporal row-by-row procedure; set-oriented refactor for owner review. Target: devin_dev.e1_wwi_pass1_s03.customer_updates.
Evidence: [sql-wwi-oltp-git.jsonl#L210](../../exports/discovery/sql-wwi-oltp-git.jsonl#L210), [sql-wwi-oltp-objects.jsonl#L49](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L49), [sql-wwi-oltp-objects.csv#L50](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L50), [depth.md#L3](../../evidence/discovery/depth.md#L3).
Resolved: reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:sales.buyinggroups; reads → sql-wwi-oltp:table:sales.buyinggroups_archive; reads → sql-wwi-oltp:table:sales.customercategories; reads → sql-wwi-oltp:table:sales.customercategories_archive; reads → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:sales.customers_archive. Unresolved: 36 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-003, WP-103. Questions: Q-002, Q-004, Q-005, Q-008. [Verification](../../evidence/samples/results.md#wp-003): not_run.

## Integration.GetEmployeeUpdates

ID: sql-wwi-oltp:procedure:integration.getemployeeupdates. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L211](../../exports/discovery/sql-wwi-oltp-git.jsonl#L211), [sql-wwi-oltp-objects.jsonl#L50](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L50), [sql-wwi-oltp-objects.csv#L51](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L51).
Resolved: reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:application.people_archive. Unresolved: 18 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-056. Questions: Q-005, Q-008.

## Integration.GetMovementUpdates

ID: sql-wwi-oltp:procedure:integration.getmovementupdates. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L212](../../exports/discovery/sql-wwi-oltp-git.jsonl#L212), [sql-wwi-oltp-objects.jsonl#L51](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L51), [sql-wwi-oltp-objects.csv#L52](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L52).
Resolved: reads → sql-wwi-oltp:table:warehouse.stockitemtransactions. Unresolved: 4 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-131. Questions: Q-005, Q-008.

## Integration.GetOrderUpdates

ID: sql-wwi-oltp:procedure:integration.getorderupdates. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L213](../../exports/discovery/sql-wwi-oltp-git.jsonl#L213), [sql-wwi-oltp-objects.jsonl#L52](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L52), [sql-wwi-oltp-objects.csv#L53](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L53).
Resolved: reads → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:sales.orderlines; reads → sql-wwi-oltp:table:sales.orders; reads → sql-wwi-oltp:table:warehouse.packagetypes. Unresolved: 4 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-127. Questions: Q-005, Q-008.

## Integration.GetPaymentMethodUpdates

ID: sql-wwi-oltp:procedure:integration.getpaymentmethodupdates. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L214](../../exports/discovery/sql-wwi-oltp-git.jsonl#L214), [sql-wwi-oltp-objects.jsonl#L53](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L53), [sql-wwi-oltp-objects.csv#L54](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L54).
Resolved: reads → sql-wwi-oltp:table:application.paymentmethods; reads → sql-wwi-oltp:table:application.paymentmethods_archive. Unresolved: 18 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-076. Questions: Q-005, Q-008.

## Integration.GetPurchaseUpdates

ID: sql-wwi-oltp:procedure:integration.getpurchaseupdates. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L215](../../exports/discovery/sql-wwi-oltp-git.jsonl#L215), [sql-wwi-oltp-objects.jsonl#L54](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L54), [sql-wwi-oltp-objects.csv#L55](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L55).
Resolved: reads → sql-wwi-oltp:table:purchasing.purchaseorderlines; reads → sql-wwi-oltp:table:purchasing.purchaseorders; reads → sql-wwi-oltp:table:warehouse.packagetypes; reads → sql-wwi-oltp:table:warehouse.stockitems. Unresolved: 4 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-119. Questions: Q-005, Q-008.

## Integration.GetSaleUpdates

ID: sql-wwi-oltp:procedure:integration.getsaleupdates. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L216](../../exports/discovery/sql-wwi-oltp-git.jsonl#L216), [sql-wwi-oltp-objects.jsonl#L55](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L55), [sql-wwi-oltp-objects.csv#L56](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L56).
Resolved: reads → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:sales.invoicelines; reads → sql-wwi-oltp:table:sales.invoices; reads → sql-wwi-oltp:table:warehouse.packagetypes; reads → sql-wwi-oltp:table:warehouse.stockitems. Unresolved: 4 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-127. Questions: Q-005, Q-008.

## Integration.GetStockHoldingUpdates

ID: sql-wwi-oltp:procedure:integration.getstockholdingupdates. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L217](../../exports/discovery/sql-wwi-oltp-git.jsonl#L217), [sql-wwi-oltp-objects.jsonl#L56](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L56), [sql-wwi-oltp-objects.csv#L57](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L57).
Resolved: reads → sql-wwi-oltp:table:warehouse.stockitemholdings. Unresolved: 4 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-123. Questions: Q-005, Q-008.

## Integration.GetStockItemUpdates

ID: sql-wwi-oltp:procedure:integration.getstockitemupdates. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L218](../../exports/discovery/sql-wwi-oltp-git.jsonl#L218), [sql-wwi-oltp-objects.jsonl#L57](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L57), [sql-wwi-oltp-objects.csv#L58](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L58).
Resolved: reads → sql-wwi-oltp:table:warehouse.colors; reads → sql-wwi-oltp:table:warehouse.packagetypes; reads → sql-wwi-oltp:table:warehouse.stockitems; reads → sql-wwi-oltp:table:warehouse.stockitems_archive. Unresolved: 18 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-110. Questions: Q-005, Q-008.

## Integration.GetSupplierUpdates

ID: sql-wwi-oltp:procedure:integration.getsupplierupdates. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L219](../../exports/discovery/sql-wwi-oltp-git.jsonl#L219), [sql-wwi-oltp-objects.jsonl#L58](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L58), [sql-wwi-oltp-objects.csv#L59](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L59).
Resolved: reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:purchasing.suppliercategories; reads → sql-wwi-oltp:table:purchasing.suppliercategories_archive; reads → sql-wwi-oltp:table:purchasing.suppliers; reads → sql-wwi-oltp:table:purchasing.suppliers_archive. Unresolved: 27 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-103. Questions: Q-005, Q-008.

## Integration.GetTransactionTypeUpdates

ID: sql-wwi-oltp:procedure:integration.gettransactiontypeupdates. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L220](../../exports/discovery/sql-wwi-oltp-git.jsonl#L220), [sql-wwi-oltp-objects.jsonl#L59](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L59), [sql-wwi-oltp-objects.csv#L60](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L60).
Resolved: reads → sql-wwi-oltp:table:application.transactiontypes; reads → sql-wwi-oltp:table:application.transactiontypes_archive. Unresolved: 18 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-076. Questions: Q-005, Q-008.

## Integration.GetTransactionUpdates

ID: sql-wwi-oltp:procedure:integration.gettransactionupdates. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L221](../../exports/discovery/sql-wwi-oltp-git.jsonl#L221), [sql-wwi-oltp-objects.jsonl#L60](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L60), [sql-wwi-oltp-objects.csv#L61](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L61).
Resolved: reads → sql-wwi-oltp:table:purchasing.suppliertransactions; reads → sql-wwi-oltp:table:sales.customertransactions; reads → sql-wwi-oltp:table:sales.invoices. Unresolved: 4 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-131. Questions: Q-005, Q-008.

## Integration.usp_EnqueueOutboundChanges

ID: sql-wwi-oltp:procedure:integration.usp_enqueueoutboundchanges. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L115](../../exports/discovery/sql-wwi-oltp-git.jsonl#L115), [sql-wwi-oltp-objects.jsonl#L63](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L63), [sql-wwi-oltp-objects.csv#L64](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L64).
Resolved: reads → sql-wwi-oltp:table:integration.changetrackingwatermark; reads → sql-wwi-oltp:table:integration.deletedrowlog; writes → sql-wwi-oltp:table:integration.outboundinterfacequeue. Unresolved: 6 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-134. Questions: Q-005, Q-008.

## Integration.usp_GetChangeWatermark

ID: sql-wwi-oltp:procedure:integration.usp_getchangewatermark. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L117](../../exports/discovery/sql-wwi-oltp-git.jsonl#L117), [sql-wwi-oltp-objects.jsonl#L64](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L64), [sql-wwi-oltp-objects.csv#L65](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L65).
Resolved: reads → sql-wwi-oltp:table:integration.changetrackingwatermark; writes → sql-wwi-oltp:table:integration.changetrackingwatermark. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-038. Questions: Q-005, Q-008.

## Integration.usp_RegisterInboundFile

ID: sql-wwi-oltp:procedure:integration.usp_registerinboundfile. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L116](../../exports/discovery/sql-wwi-oltp-git.jsonl#L116), [sql-wwi-oltp-objects.jsonl#L65](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L65), [sql-wwi-oltp-objects.csv#L66](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L66).
Resolved: reads → sql-wwi-oltp:table:integration.inboundfileregister; writes → sql-wwi-oltp:table:integration.inboundfileregister. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-025. Questions: Q-005, Q-008.

## Integration.usp_SetChangeWatermark

ID: sql-wwi-oltp:procedure:integration.usp_setchangewatermark. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L118](../../exports/discovery/sql-wwi-oltp-git.jsonl#L118), [sql-wwi-oltp-objects.jsonl#L66](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L66), [sql-wwi-oltp-objects.csv#L67](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L67).
Resolved: writes → sql-wwi-oltp:table:integration.changetrackingwatermark. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-023. Questions: Q-005, Q-008.

## Loyalty.usp_AccruePointsForInvoice

ID: sql-wwi-oltp:procedure:loyalty.usp_accruepointsforinvoice. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L112](../../exports/discovery/sql-wwi-oltp-git.jsonl#L112), [sql-wwi-oltp-objects.jsonl#L76](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L76), [sql-wwi-oltp-objects.csv#L77](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L77).
Resolved: reads → sql-wwi-oltp:table:loyalty.loyaltymembers; reads → sql-wwi-oltp:table:loyalty.loyaltypointsledger; reads → sql-wwi-oltp:table:loyalty.loyaltyprograms; reads → sql-wwi-oltp:table:loyalty.loyaltytiers; reads → sql-wwi-oltp:table:sales.invoices; writes → sql-wwi-oltp:table:loyalty.loyaltymembers; writes → sql-wwi-oltp:table:loyalty.loyaltypointsledger; writes → sql-wwi-oltp:table:sales.invoices. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-124. Questions: Q-005, Q-008.

## Loyalty.usp_RecalculateMemberTier

ID: sql-wwi-oltp:procedure:loyalty.usp_recalculatemembertier. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L114](../../exports/discovery/sql-wwi-oltp-git.jsonl#L114), [sql-wwi-oltp-objects.jsonl#L77](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L77), [sql-wwi-oltp-objects.csv#L78](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L78).
Resolved: reads → sql-wwi-oltp:table:loyalty.loyaltymembers; reads → sql-wwi-oltp:table:loyalty.loyaltypointsledger; reads → sql-wwi-oltp:table:loyalty.loyaltytiers. Unresolved: 12 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-127. Questions: Q-005, Q-008.

## Loyalty.usp_RedeemLoyaltyPoints

ID: sql-wwi-oltp:procedure:loyalty.usp_redeemloyaltypoints. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L113](../../exports/discovery/sql-wwi-oltp-git.jsonl#L113), [sql-wwi-oltp-objects.jsonl#L78](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L78), [sql-wwi-oltp-objects.csv#L79](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L79).
Resolved: reads → sql-wwi-oltp:table:loyalty.loyaltymembers; reads → sql-wwi-oltp:table:loyalty.loyaltypointsledger; reads → sql-wwi-oltp:table:loyalty.loyaltyprograms; writes → sql-wwi-oltp:table:loyalty.loyaltymembers; writes → sql-wwi-oltp:table:loyalty.loyaltypointsledger; writes → sql-wwi-oltp:table:loyalty.loyaltyredemptions. Unresolved: 15 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-124. Questions: Q-005, Q-008.

## Returns.usp_AuthorizeReturn

ID: sql-wwi-oltp:procedure:returns.usp_authorizereturn. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L109](../../exports/discovery/sql-wwi-oltp-git.jsonl#L109), [sql-wwi-oltp-objects.jsonl#L94](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L94), [sql-wwi-oltp-objects.csv#L95](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L95).
Resolved: depends_on → sql-wwi-oltp:function:returns.ufn_restockingfee; depends_on → sql-wwi-oltp:table:returns.returnauthorizations; depends_on → sql-wwi-oltp:table:returns.returnlines; depends_on → sql-wwi-oltp:table:returns.returnreasons; depends_on → sql-wwi-oltp:table:sales.invoices; reads → sql-wwi-oltp:table:returns.returnauthorizations; reads → sql-wwi-oltp:table:returns.returnlines; reads → sql-wwi-oltp:table:returns.returnreasons; reads → sql-wwi-oltp:table:sales.invoices; writes → sql-wwi-oltp:table:returns.returnauthorizations; writes → sql-wwi-oltp:table:returns.returnlines. Unresolved: 12 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-130. Questions: Q-005, Q-008.

## Returns.usp_IssueCreditNote

ID: sql-wwi-oltp:procedure:returns.usp_issuecreditnote. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L111](../../exports/discovery/sql-wwi-oltp-git.jsonl#L111), [sql-wwi-oltp-objects.jsonl#L95](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L95), [sql-wwi-oltp-objects.csv#L96](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L96).
Resolved: reads → sql-wwi-oltp:table:returns.creditnotelines; reads → sql-wwi-oltp:table:returns.creditnotes; reads → sql-wwi-oltp:table:returns.returnauthorizations; reads → sql-wwi-oltp:table:returns.returnlines; reads → sql-wwi-oltp:table:sales.invoices; writes → sql-wwi-oltp:table:returns.creditnotelines; writes → sql-wwi-oltp:table:returns.creditnotes; writes → sql-wwi-oltp:table:returns.returnauthorizations; writes → sql-wwi-oltp:table:returns.returnlines. Unresolved: 7 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-130. Questions: Q-005, Q-008.

## Returns.usp_PostReturnInspection

ID: sql-wwi-oltp:procedure:returns.usp_postreturninspection. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L110](../../exports/discovery/sql-wwi-oltp-git.jsonl#L110), [sql-wwi-oltp-objects.jsonl#L96](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L96), [sql-wwi-oltp-objects.csv#L97](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L97).
Resolved: reads → sql-wwi-oltp:table:returns.returninspections; reads → sql-wwi-oltp:table:returns.returnlines; reads → sql-wwi-oltp:table:returns.returnreasons; writes → sql-wwi-oltp:table:returns.returninspections; writes → sql-wwi-oltp:table:returns.returnlines. Unresolved: 11 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-130. Questions: Q-005, Q-008.

## Sales.usp_ApplyPromotionToOrder

ID: sql-wwi-oltp:procedure:sales.usp_applypromotiontoorder. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L96](../../exports/discovery/sql-wwi-oltp-git.jsonl#L96), [sql-wwi-oltp-objects.jsonl#L144](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L144), [sql-wwi-oltp-objects.csv#L145](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L145).
Resolved: reads → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:sales.orderdiscounts; reads → sql-wwi-oltp:table:sales.orderlines; reads → sql-wwi-oltp:table:sales.orders; reads → sql-wwi-oltp:table:sales.promotionlines; reads → sql-wwi-oltp:table:sales.promotionredemptions; reads → sql-wwi-oltp:table:sales.promotions; writes → sql-wwi-oltp:table:sales.orderdiscounts; writes → sql-wwi-oltp:table:sales.orders; writes → sql-wwi-oltp:table:sales.promotionredemptions. Unresolved: 26 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-124. Questions: Q-005, Q-008.

## Sales.usp_AssignCustomerSegments

ID: sql-wwi-oltp:procedure:sales.usp_assigncustomersegments. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Refactor — High risk or temporal row-by-row procedure; set-oriented refactor for owner review. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L99](../../exports/discovery/sql-wwi-oltp-git.jsonl#L99), [sql-wwi-oltp-objects.jsonl#L145](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L145), [sql-wwi-oltp-objects.csv#L146](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L146).
Resolved: reads → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:sales.customersegmentassignments; reads → sql-wwi-oltp:table:sales.customersegments; writes → sql-wwi-oltp:table:sales.customersegmentassignments. Unresolved: 17 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-104. Questions: Q-005, Q-008.

## Sales.usp_CalculateOrderDiscounts

ID: sql-wwi-oltp:procedure:sales.usp_calculateorderdiscounts. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L97](../../exports/discovery/sql-wwi-oltp-git.jsonl#L97), [sql-wwi-oltp-objects.jsonl#L146](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L146), [sql-wwi-oltp-objects.csv#L147](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L147).
Resolved: reads → sql-wwi-oltp:table:sales.orderdiscounts; reads → sql-wwi-oltp:table:sales.orderlines; reads → sql-wwi-oltp:table:sales.orders; writes → sql-wwi-oltp:table:sales.orderdiscounts. Unresolved: 8 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-124. Questions: Q-005, Q-008.

## Sales.usp_ConvertQuoteToOrder

ID: sql-wwi-oltp:procedure:sales.usp_convertquotetoorder. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L100](../../exports/discovery/sql-wwi-oltp-git.jsonl#L100), [sql-wwi-oltp-objects.jsonl#L147](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L147), [sql-wwi-oltp-objects.csv#L148](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L148).
Resolved: reads → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:sales.orderlines; reads → sql-wwi-oltp:table:sales.orders; reads → sql-wwi-oltp:table:sales.quoteheaders; reads → sql-wwi-oltp:table:sales.quotelines; reads → sql-wwi-oltp:table:sales.salesterritories; writes → sql-wwi-oltp:table:sales.orderlines; writes → sql-wwi-oltp:table:sales.orders; writes → sql-wwi-oltp:table:sales.quoteheaders. Unresolved: 10 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-124. Questions: Q-005, Q-008.

## Sales.usp_GetOrderActivityCount

ID: sql-wwi-oltp:procedure:sales.usp_getorderactivitycount. Depth: inventory. Fixture presence: True; drift: prod_only.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-objects.csv#L149](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L149).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-006, Q-008.

## Sales.usp_RecalculateCommissionAccruals

ID: sql-wwi-oltp:procedure:sales.usp_recalculatecommissionaccruals. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L98](../../exports/discovery/sql-wwi-oltp-git.jsonl#L98), [sql-wwi-oltp-objects.jsonl#L148](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L148), [sql-wwi-oltp-objects.csv#L150](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L150).
Resolved: reads → sql-wwi-oltp:table:application.salesteammembers; reads → sql-wwi-oltp:table:sales.commissionaccruals; reads → sql-wwi-oltp:table:sales.commissionplans; reads → sql-wwi-oltp:table:sales.invoices; reads → sql-wwi-oltp:table:sales.salesquotas; writes → sql-wwi-oltp:table:sales.commissionaccruals. Unresolved: 6 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-135. Questions: Q-005, Q-008.

## Sales.usp_RefreshSalesQuotaAttainment

ID: sql-wwi-oltp:procedure:sales.usp_refreshsalesquotaattainment. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L101](../../exports/discovery/sql-wwi-oltp-git.jsonl#L101), [sql-wwi-oltp-objects.jsonl#L149](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L149), [sql-wwi-oltp-objects.csv#L151](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L151).
Resolved: reads → sql-wwi-oltp:table:returns.creditnotes; reads → sql-wwi-oltp:table:sales.invoices; reads → sql-wwi-oltp:table:sales.salesquotas; reads → sql-wwi-oltp:table:sales.salesterritories; writes → sql-wwi-oltp:table:sales.salesquotas. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-133. Questions: Q-005, Q-008.

## Sequences.ReseedAllSequences

ID: sql-wwi-oltp:procedure:sequences.reseedallsequences. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L288](../../exports/discovery/sql-wwi-oltp-git.jsonl#L288), [sql-wwi-oltp-objects.jsonl#L176](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L176), [sql-wwi-oltp-objects.csv#L179](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L179).
Resolved: none. Unresolved: 29 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-023. Questions: Q-005, Q-008.

## Sequences.ReseedSequenceBeyondTableValues

ID: sql-wwi-oltp:procedure:sequences.reseedsequencebeyondtablevalues. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L289](../../exports/discovery/sql-wwi-oltp-git.jsonl#L289), [sql-wwi-oltp-objects.jsonl#L177](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L177), [sql-wwi-oltp-objects.csv#L180](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L180).
Resolved: none. Unresolved: 9 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-023. Questions: Q-005, Q-008.

## Shipping.usp_CreateShipmentFromOrder

ID: sql-wwi-oltp:procedure:shipping.usp_createshipmentfromorder. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L106](../../exports/discovery/sql-wwi-oltp-git.jsonl#L106), [sql-wwi-oltp-objects.jsonl#L202](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L202), [sql-wwi-oltp-objects.csv#L205](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L205).
Resolved: reads → sql-wwi-oltp:table:sales.orderallocations; reads → sql-wwi-oltp:table:sales.orderholds; reads → sql-wwi-oltp:table:sales.orderlines; reads → sql-wwi-oltp:table:sales.orders; reads → sql-wwi-oltp:table:shipping.carriers; reads → sql-wwi-oltp:table:shipping.shipmentheaders; writes → sql-wwi-oltp:table:sales.orders; writes → sql-wwi-oltp:table:shipping.shipmentheaders; writes → sql-wwi-oltp:table:shipping.shipmentlines. Unresolved: 10 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-124. Questions: Q-005, Q-008.

## Shipping.usp_RateShipment

ID: sql-wwi-oltp:procedure:shipping.usp_rateshipment. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L108](../../exports/discovery/sql-wwi-oltp-git.jsonl#L108), [sql-wwi-oltp-objects.jsonl#L203](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L203), [sql-wwi-oltp-objects.csv#L206](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L206).
Resolved: reads → sql-wwi-oltp:table:shipping.carriers; reads → sql-wwi-oltp:table:shipping.freightrates; reads → sql-wwi-oltp:table:shipping.packagingtypes; reads → sql-wwi-oltp:table:shipping.shipmentheaders; reads → sql-wwi-oltp:table:shipping.shipmentlines; writes → sql-wwi-oltp:table:shipping.shipmentheaders. Unresolved: 5 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-124. Questions: Q-005, Q-008.

## Shipping.usp_RecordShipmentEvent

ID: sql-wwi-oltp:procedure:shipping.usp_recordshipmentevent. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L107](../../exports/discovery/sql-wwi-oltp-git.jsonl#L107), [sql-wwi-oltp-objects.jsonl#L204](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L204), [sql-wwi-oltp-objects.csv#L207](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L207).
Resolved: reads → sql-wwi-oltp:table:shipping.shipmentevents; writes → sql-wwi-oltp:table:shipping.deliverystops; writes → sql-wwi-oltp:table:shipping.shipmentevents; writes → sql-wwi-oltp:table:shipping.shipmentheaders. Unresolved: 9 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-124. Questions: Q-005, Q-008.

## Warehouse.usp_GenerateReplenishmentOrders

ID: sql-wwi-oltp:procedure:warehouse.usp_generatereplenishmentorders. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L104](../../exports/discovery/sql-wwi-oltp-git.jsonl#L104), [sql-wwi-oltp-objects.jsonl#L233](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L233), [sql-wwi-oltp-objects.csv#L236](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L236).
Resolved: reads → sql-wwi-oltp:table:warehouse.replenishmentorders; reads → sql-wwi-oltp:table:warehouse.replenishmentrules; reads → sql-wwi-oltp:table:warehouse.warehousesites; reads → sql-wwi-oltp:view:warehouse.vw_stockonhandbysite; writes → sql-wwi-oltp:table:warehouse.replenishmentorders; writes → sql-wwi-oltp:table:warehouse.replenishmentrules. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-132. Questions: Q-005, Q-008.

## Warehouse.usp_PostStockMovement

ID: sql-wwi-oltp:procedure:warehouse.usp_poststockmovement. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L102](../../exports/discovery/sql-wwi-oltp-git.jsonl#L102), [sql-wwi-oltp-objects.jsonl#L234](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L234), [sql-wwi-oltp-objects.csv#L237](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L237).
Resolved: writes → sql-wwi-oltp:table:warehouse.bincontents; writes → sql-wwi-oltp:table:warehouse.stockitemholdings; writes → sql-wwi-oltp:table:warehouse.stockmovementdetails. Unresolved: 11 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-024. Questions: Q-005, Q-008.

## Warehouse.usp_ReconcileCycleCount

ID: sql-wwi-oltp:procedure:warehouse.usp_reconcilecyclecount. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L103](../../exports/discovery/sql-wwi-oltp-git.jsonl#L103), [sql-wwi-oltp-objects.jsonl#L235](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L235), [sql-wwi-oltp-objects.csv#L238](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L238).
Resolved: reads → sql-wwi-oltp:table:warehouse.cyclecountlines; reads → sql-wwi-oltp:table:warehouse.cyclecounts; writes → sql-wwi-oltp:table:warehouse.bincontents; writes → sql-wwi-oltp:table:warehouse.cyclecountlines; writes → sql-wwi-oltp:table:warehouse.cyclecounts. Unresolved: 19 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-120. Questions: Q-005, Q-008.

## Warehouse.usp_TransferStockBetweenSites

ID: sql-wwi-oltp:procedure:warehouse.usp_transferstockbetweensites. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L105](../../exports/discovery/sql-wwi-oltp-git.jsonl#L105), [sql-wwi-oltp-objects.jsonl#L236](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L236), [sql-wwi-oltp-objects.csv#L239](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L239).
Resolved: reads → sql-wwi-oltp:table:warehouse.stocktransferlines; reads → sql-wwi-oltp:table:warehouse.stocktransfers; reads → sql-wwi-oltp:table:warehouse.warehousesites; writes → sql-wwi-oltp:table:warehouse.stockitemholdings; writes → sql-wwi-oltp:table:warehouse.stocktransferlines; writes → sql-wwi-oltp:table:warehouse.stocktransfers. Unresolved: 31 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-111. Questions: Q-005, Q-008.

## WebApi.DeleteBuyingGroup

ID: sql-wwi-oltp:procedure:webapi.deletebuyinggroup. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L308](../../exports/discovery/sql-wwi-oltp-git.jsonl#L308).
Resolved: none. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.DeleteCity

ID: sql-wwi-oltp:procedure:webapi.deletecity. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L309](../../exports/discovery/sql-wwi-oltp-git.jsonl#L309).
Resolved: none. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.DeleteColor

ID: sql-wwi-oltp:procedure:webapi.deletecolor. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L310](../../exports/discovery/sql-wwi-oltp-git.jsonl#L310).
Resolved: none. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.DeleteCountry

ID: sql-wwi-oltp:procedure:webapi.deletecountry. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L311](../../exports/discovery/sql-wwi-oltp-git.jsonl#L311).
Resolved: reads → sql-wwi-oltp:table:application.countries. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.DeleteCustomer

ID: sql-wwi-oltp:procedure:webapi.deletecustomer. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L312](../../exports/discovery/sql-wwi-oltp-git.jsonl#L312).
Resolved: reads → sql-wwi-oltp:table:sales.customers. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.DeleteCustomerCategory

ID: sql-wwi-oltp:procedure:webapi.deletecustomercategory. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L313](../../exports/discovery/sql-wwi-oltp-git.jsonl#L313).
Resolved: none. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.DeleteDeliveryMethod

ID: sql-wwi-oltp:procedure:webapi.deletedeliverymethod. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L314](../../exports/discovery/sql-wwi-oltp-git.jsonl#L314).
Resolved: none. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.DeletePackageType

ID: sql-wwi-oltp:procedure:webapi.deletepackagetype. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L315](../../exports/discovery/sql-wwi-oltp-git.jsonl#L315).
Resolved: none. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.DeletePaymentMethod

ID: sql-wwi-oltp:procedure:webapi.deletepaymentmethod. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L316](../../exports/discovery/sql-wwi-oltp-git.jsonl#L316).
Resolved: none. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.DeleteStateProvince

ID: sql-wwi-oltp:procedure:webapi.deletestateprovince. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L317](../../exports/discovery/sql-wwi-oltp-git.jsonl#L317).
Resolved: reads → sql-wwi-oltp:table:application.stateprovinces. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.DeleteStockGroup

ID: sql-wwi-oltp:procedure:webapi.deletestockgroup. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L318](../../exports/discovery/sql-wwi-oltp-git.jsonl#L318).
Resolved: none. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.DeleteStockItem

ID: sql-wwi-oltp:procedure:webapi.deletestockitem. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L319](../../exports/discovery/sql-wwi-oltp-git.jsonl#L319).
Resolved: reads → sql-wwi-oltp:table:warehouse.stockitems. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.DeleteSupplier

ID: sql-wwi-oltp:procedure:webapi.deletesupplier. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L320](../../exports/discovery/sql-wwi-oltp-git.jsonl#L320).
Resolved: reads → sql-wwi-oltp:table:purchasing.suppliers. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.DeleteSupplierCategory

ID: sql-wwi-oltp:procedure:webapi.deletesuppliercategory. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L321](../../exports/discovery/sql-wwi-oltp-git.jsonl#L321).
Resolved: none. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.DeleteTransactionType

ID: sql-wwi-oltp:procedure:webapi.deletetransactiontype. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L322](../../exports/discovery/sql-wwi-oltp-git.jsonl#L322).
Resolved: none. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.InsertBuyingGroupsFromJson

ID: sql-wwi-oltp:procedure:webapi.insertbuyinggroupsfromjson. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L323](../../exports/discovery/sql-wwi-oltp-git.jsonl#L323).
Resolved: writes → sql-wwi-oltp:table:sales.buyinggroups. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.InsertCitiesFromJson

ID: sql-wwi-oltp:procedure:webapi.insertcitiesfromjson. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L324](../../exports/discovery/sql-wwi-oltp-git.jsonl#L324).
Resolved: writes → sql-wwi-oltp:table:application.cities. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.InsertColorsFromJson

ID: sql-wwi-oltp:procedure:webapi.insertcolorsfromjson. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L325](../../exports/discovery/sql-wwi-oltp-git.jsonl#L325).
Resolved: writes → sql-wwi-oltp:table:warehouse.colors. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.InsertCountriesFromJson

ID: sql-wwi-oltp:procedure:webapi.insertcountriesfromjson. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L326](../../exports/discovery/sql-wwi-oltp-git.jsonl#L326).
Resolved: writes → sql-wwi-oltp:table:application.countries. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.InsertCustomerCategoriesFromJson

ID: sql-wwi-oltp:procedure:webapi.insertcustomercategoriesfromjson. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L327](../../exports/discovery/sql-wwi-oltp-git.jsonl#L327).
Resolved: writes → sql-wwi-oltp:table:sales.customercategories. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.InsertCustomersFromJson

ID: sql-wwi-oltp:procedure:webapi.insertcustomersfromjson. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L328](../../exports/discovery/sql-wwi-oltp-git.jsonl#L328).
Resolved: writes → sql-wwi-oltp:table:sales.customers. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.InsertDeliveryMethodsFromJson

ID: sql-wwi-oltp:procedure:webapi.insertdeliverymethodsfromjson. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L329](../../exports/discovery/sql-wwi-oltp-git.jsonl#L329).
Resolved: writes → sql-wwi-oltp:table:application.deliverymethods. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.InsertPackageTypesFromJson

ID: sql-wwi-oltp:procedure:webapi.insertpackagetypesfromjson. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L330](../../exports/discovery/sql-wwi-oltp-git.jsonl#L330).
Resolved: writes → sql-wwi-oltp:table:warehouse.packagetypes. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.InsertPaymentMethodsFromJson

ID: sql-wwi-oltp:procedure:webapi.insertpaymentmethodsfromjson. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L331](../../exports/discovery/sql-wwi-oltp-git.jsonl#L331).
Resolved: writes → sql-wwi-oltp:table:application.paymentmethods. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.InsertStateProvincesFromJson

ID: sql-wwi-oltp:procedure:webapi.insertstateprovincesfromjson. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L332](../../exports/discovery/sql-wwi-oltp-git.jsonl#L332).
Resolved: writes → sql-wwi-oltp:table:application.stateprovinces. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.InsertStockGroupsFromJson

ID: sql-wwi-oltp:procedure:webapi.insertstockgroupsfromjson. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L333](../../exports/discovery/sql-wwi-oltp-git.jsonl#L333).
Resolved: writes → sql-wwi-oltp:table:warehouse.stockgroups. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.InsertStockItemsFromJson

ID: sql-wwi-oltp:procedure:webapi.insertstockitemsfromjson. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L334](../../exports/discovery/sql-wwi-oltp-git.jsonl#L334).
Resolved: writes → sql-wwi-oltp:table:warehouse.stockitems. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.InsertSupplierCategoriesFromJson

ID: sql-wwi-oltp:procedure:webapi.insertsuppliercategoriesfromjson. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L335](../../exports/discovery/sql-wwi-oltp-git.jsonl#L335).
Resolved: writes → sql-wwi-oltp:table:purchasing.suppliercategories. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.InsertSuppliersFromJson

ID: sql-wwi-oltp:procedure:webapi.insertsuppliersfromjson. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L336](../../exports/discovery/sql-wwi-oltp-git.jsonl#L336).
Resolved: writes → sql-wwi-oltp:table:purchasing.suppliers. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.InsertTransactionTypesFromJson

ID: sql-wwi-oltp:procedure:webapi.inserttransactiontypesfromjson. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L337](../../exports/discovery/sql-wwi-oltp-git.jsonl#L337).
Resolved: writes → sql-wwi-oltp:table:application.transactiontypes. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.Login

ID: sql-wwi-oltp:procedure:webapi.login. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L338](../../exports/discovery/sql-wwi-oltp-git.jsonl#L338).
Resolved: none. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.SearchForStockItems

ID: sql-wwi-oltp:procedure:webapi.searchforstockitems. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L339](../../exports/discovery/sql-wwi-oltp-git.jsonl#L339).
Resolved: none. Unresolved: 4 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.UpdateBuyingGroupFromJson

ID: sql-wwi-oltp:procedure:webapi.updatebuyinggroupfromjson. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L340](../../exports/discovery/sql-wwi-oltp-git.jsonl#L340).
Resolved: writes → sql-wwi-oltp:table:sales.buyinggroups. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.UpdateCityFromJson

ID: sql-wwi-oltp:procedure:webapi.updatecityfromjson. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L341](../../exports/discovery/sql-wwi-oltp-git.jsonl#L341).
Resolved: writes → sql-wwi-oltp:table:application.cities. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.UpdateColorFromJson

ID: sql-wwi-oltp:procedure:webapi.updatecolorfromjson. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L342](../../exports/discovery/sql-wwi-oltp-git.jsonl#L342).
Resolved: writes → sql-wwi-oltp:table:warehouse.colors. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.UpdateCountryFromJson

ID: sql-wwi-oltp:procedure:webapi.updatecountryfromjson. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L343](../../exports/discovery/sql-wwi-oltp-git.jsonl#L343).
Resolved: none. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.UpdateCustomerCategoryFromJson

ID: sql-wwi-oltp:procedure:webapi.updatecustomercategoryfromjson. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L344](../../exports/discovery/sql-wwi-oltp-git.jsonl#L344).
Resolved: writes → sql-wwi-oltp:table:sales.customercategories. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.UpdateCustomerFromJson

ID: sql-wwi-oltp:procedure:webapi.updatecustomerfromjson. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L345](../../exports/discovery/sql-wwi-oltp-git.jsonl#L345).
Resolved: writes → sql-wwi-oltp:table:sales.customers. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.UpdateCustomerTransactionFromJson

ID: sql-wwi-oltp:procedure:webapi.updatecustomertransactionfromjson. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L346](../../exports/discovery/sql-wwi-oltp-git.jsonl#L346).
Resolved: writes → sql-wwi-oltp:table:sales.customertransactions. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.UpdateDeliveryMethodFromJson

ID: sql-wwi-oltp:procedure:webapi.updatedeliverymethodfromjson. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L347](../../exports/discovery/sql-wwi-oltp-git.jsonl#L347).
Resolved: writes → sql-wwi-oltp:table:application.deliverymethods. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.UpdateInvoiceFromJson

ID: sql-wwi-oltp:procedure:webapi.updateinvoicefromjson. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L348](../../exports/discovery/sql-wwi-oltp-git.jsonl#L348).
Resolved: none. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.UpdatePackageTypeFromJson

ID: sql-wwi-oltp:procedure:webapi.updatepackagetypefromjson. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L349](../../exports/discovery/sql-wwi-oltp-git.jsonl#L349).
Resolved: writes → sql-wwi-oltp:table:warehouse.packagetypes. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.UpdatePaymentMethodFromJson

ID: sql-wwi-oltp:procedure:webapi.updatepaymentmethodfromjson. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L350](../../exports/discovery/sql-wwi-oltp-git.jsonl#L350).
Resolved: writes → sql-wwi-oltp:table:application.paymentmethods. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.UpdatePurchaseOrderFromJson

ID: sql-wwi-oltp:procedure:webapi.updatepurchaseorderfromjson. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L351](../../exports/discovery/sql-wwi-oltp-git.jsonl#L351).
Resolved: none. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.UpdateSalesOrderFromJson

ID: sql-wwi-oltp:procedure:webapi.updatesalesorderfromjson. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L352](../../exports/discovery/sql-wwi-oltp-git.jsonl#L352).
Resolved: none. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.UpdateSpecialDealFromJson

ID: sql-wwi-oltp:procedure:webapi.updatespecialdealfromjson. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L353](../../exports/discovery/sql-wwi-oltp-git.jsonl#L353).
Resolved: none. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.UpdateStateProvinceFromJson

ID: sql-wwi-oltp:procedure:webapi.updatestateprovincefromjson. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L354](../../exports/discovery/sql-wwi-oltp-git.jsonl#L354).
Resolved: writes → sql-wwi-oltp:table:application.stateprovinces. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.UpdateStockGroupFromJson

ID: sql-wwi-oltp:procedure:webapi.updatestockgroupfromjson. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L355](../../exports/discovery/sql-wwi-oltp-git.jsonl#L355).
Resolved: writes → sql-wwi-oltp:table:warehouse.stockgroups. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.UpdateStockItemFromJson

ID: sql-wwi-oltp:procedure:webapi.updatestockitemfromjson. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L356](../../exports/discovery/sql-wwi-oltp-git.jsonl#L356).
Resolved: writes → sql-wwi-oltp:table:warehouse.stockitems. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.UpdateSupplierCategoryFromJson

ID: sql-wwi-oltp:procedure:webapi.updatesuppliercategoryfromjson. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L357](../../exports/discovery/sql-wwi-oltp-git.jsonl#L357).
Resolved: writes → sql-wwi-oltp:table:purchasing.suppliercategories. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.UpdateSupplierFromJson

ID: sql-wwi-oltp:procedure:webapi.updatesupplierfromjson. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L358](../../exports/discovery/sql-wwi-oltp-git.jsonl#L358).
Resolved: writes → sql-wwi-oltp:table:purchasing.suppliers. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.UpdateSupplierTransactionFromJson

ID: sql-wwi-oltp:procedure:webapi.updatesuppliertransactionfromjson. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L359](../../exports/discovery/sql-wwi-oltp-git.jsonl#L359).
Resolved: writes → sql-wwi-oltp:table:purchasing.suppliertransactions. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.UpdateTransactionTypeFromJson

ID: sql-wwi-oltp:procedure:webapi.updatetransactiontypefromjson. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L360](../../exports/discovery/sql-wwi-oltp-git.jsonl#L360).
Resolved: writes → sql-wwi-oltp:table:application.transactiontypes. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Website.ActivateWebsiteLogon

ID: sql-wwi-oltp:procedure:website.activatewebsitelogon. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L385](../../exports/discovery/sql-wwi-oltp-git.jsonl#L385), [sql-wwi-oltp-objects.jsonl#L242](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L242), [sql-wwi-oltp-objects.csv#L245](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L245).
Resolved: reads → sql-wwi-oltp:table:application.people; writes → sql-wwi-oltp:table:application.people. Unresolved: 6 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-039. Questions: Q-005, Q-008.

## Website.ChangePassword

ID: sql-wwi-oltp:procedure:website.changepassword. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L386](../../exports/discovery/sql-wwi-oltp-git.jsonl#L386), [sql-wwi-oltp-objects.jsonl#L244](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L244), [sql-wwi-oltp-objects.csv#L247](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L247).
Resolved: writes → sql-wwi-oltp:table:application.people. Unresolved: 7 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-024. Questions: Q-005, Q-008.

## Website.InsertCustomerOrders

ID: sql-wwi-oltp:procedure:website.insertcustomerorders. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L387](../../exports/discovery/sql-wwi-oltp-git.jsonl#L387), [sql-wwi-oltp-objects.jsonl#L246](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L246), [sql-wwi-oltp-objects.csv#L249](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L249).
Resolved: reads → sql-wwi-oltp:table:warehouse.stockitems; writes → sql-wwi-oltp:table:sales.orderlines; writes → sql-wwi-oltp:table:sales.orders. Unresolved: 9 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-110. Questions: Q-005, Q-008.

## Website.InvoiceCustomerOrders

ID: sql-wwi-oltp:procedure:website.invoicecustomerorders. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L388](../../exports/discovery/sql-wwi-oltp-git.jsonl#L388), [sql-wwi-oltp-objects.jsonl#L247](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L247), [sql-wwi-oltp-objects.csv#L250](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L250).
Resolved: reads → sql-wwi-oltp:table:application.transactiontypes; reads → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:sales.invoicelines; reads → sql-wwi-oltp:table:sales.invoices; reads → sql-wwi-oltp:table:sales.orderlines; reads → sql-wwi-oltp:table:sales.orders; reads → sql-wwi-oltp:table:warehouse.stockitemholdings; reads → sql-wwi-oltp:table:warehouse.stockitems; writes → sql-wwi-oltp:table:sales.customertransactions; writes → sql-wwi-oltp:table:sales.invoicelines; writes → sql-wwi-oltp:table:sales.invoices; writes → sql-wwi-oltp:table:warehouse.stockitemtransactions. Unresolved: 14 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-124. Questions: Q-005, Q-008.

## Website.RecordColdRoomTemperatures

ID: sql-wwi-oltp:procedure:website.recordcoldroomtemperatures. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L389](../../exports/discovery/sql-wwi-oltp-git.jsonl#L389), [sql-wwi-oltp-objects.jsonl#L248](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L248), [sql-wwi-oltp-objects.csv#L251](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L251).
Resolved: writes → sql-wwi-oltp:table:warehouse.coldroomtemperatures. Unresolved: 11 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-023. Questions: Q-005, Q-008.

## Website.RecordVehicleTemperature

ID: sql-wwi-oltp:procedure:website.recordvehicletemperature. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L390](../../exports/discovery/sql-wwi-oltp-git.jsonl#L390), [sql-wwi-oltp-objects.jsonl#L249](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L249), [sql-wwi-oltp-objects.csv#L252](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L252).
Resolved: writes → sql-wwi-oltp:table:warehouse.vehicletemperatures. Unresolved: 17 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-022. Questions: Q-005, Q-008.

## Website.SearchForCustomers

ID: sql-wwi-oltp:procedure:website.searchforcustomers. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L391](../../exports/discovery/sql-wwi-oltp-git.jsonl#L391), [sql-wwi-oltp-objects.jsonl#L250](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L250), [sql-wwi-oltp-objects.csv#L253](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L253).
Resolved: none. Unresolved: 4 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-022. Questions: Q-005, Q-008.

## Website.SearchForPeople

ID: sql-wwi-oltp:procedure:website.searchforpeople. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L392](../../exports/discovery/sql-wwi-oltp-git.jsonl#L392), [sql-wwi-oltp-objects.jsonl#L251](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L251), [sql-wwi-oltp-objects.csv#L254](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L254).
Resolved: none. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-022. Questions: Q-005, Q-008.

## Website.SearchForStockItems

ID: sql-wwi-oltp:procedure:website.searchforstockitems. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L393](../../exports/discovery/sql-wwi-oltp-git.jsonl#L393), [sql-wwi-oltp-objects.jsonl#L252](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L252), [sql-wwi-oltp-objects.csv#L255](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L255).
Resolved: none. Unresolved: 4 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-022. Questions: Q-005, Q-008.

## Website.SearchForStockItemsByTags

ID: sql-wwi-oltp:procedure:website.searchforstockitemsbytags. Depth: parsed. Fixture presence: False; drift: nonprod_only.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L394](../../exports/discovery/sql-wwi-oltp-git.jsonl#L394), [sql-wwi-oltp-objects.jsonl#L253](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L253).
Resolved: none. Unresolved: 4 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Website.SearchForSuppliers

ID: sql-wwi-oltp:procedure:website.searchforsuppliers. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: declarative_pipeline.
Evidence: [sql-wwi-oltp-git.jsonl#L395](../../exports/discovery/sql-wwi-oltp-git.jsonl#L395), [sql-wwi-oltp-objects.jsonl#L254](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L254), [sql-wwi-oltp-objects.csv#L256](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L256).
Resolved: none. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-022. Questions: Q-005, Q-008.

## External Sales

ID: sql-wwi-oltp:role:external%20sales. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L243](../../exports/discovery/sql-wwi-oltp-git.jsonl#L243).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Far West Sales

ID: sql-wwi-oltp:role:far%20west%20sales. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L244](../../exports/discovery/sql-wwi-oltp-git.jsonl#L244).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Great Lakes Sales

ID: sql-wwi-oltp:role:great%20lakes%20sales. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L246](../../exports/discovery/sql-wwi-oltp-git.jsonl#L246).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Mideast Sales

ID: sql-wwi-oltp:role:mideast%20sales. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L248](../../exports/discovery/sql-wwi-oltp-git.jsonl#L248).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## New England Sales

ID: sql-wwi-oltp:role:new%20england%20sales. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L249](../../exports/discovery/sql-wwi-oltp-git.jsonl#L249).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Plains Sales

ID: sql-wwi-oltp:role:plains%20sales. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L250](../../exports/discovery/sql-wwi-oltp-git.jsonl#L250).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## public

ID: sql-wwi-oltp:role:public. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-role_grants.jsonl#L1](../../exports/discovery/sql-wwi-oltp-role_grants.jsonl#L1).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Rocky Mountain Sales

ID: sql-wwi-oltp:role:rocky%20mountain%20sales. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L254](../../exports/discovery/sql-wwi-oltp-git.jsonl#L254).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Southeast Sales

ID: sql-wwi-oltp:role:southeast%20sales. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L257](../../exports/discovery/sql-wwi-oltp-git.jsonl#L257).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Southwest Sales

ID: sql-wwi-oltp:role:southwest%20sales. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L258](../../exports/discovery/sql-wwi-oltp-git.jsonl#L258).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_ChangeTrackingReader

ID: sql-wwi-oltp:role:wwi_changetrackingreader. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L128](../../exports/discovery/sql-wwi-oltp-git.jsonl#L128).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI_ExtractReader

ID: sql-wwi-oltp:role:wwi_extractreader. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L127](../../exports/discovery/sql-wwi-oltp-git.jsonl#L127).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Application

ID: sql-wwi-oltp:schema:application. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L241](../../exports/discovery/sql-wwi-oltp-git.jsonl#L241).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation

ID: sql-wwi-oltp:schema:dataloadsimulation. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L242](../../exports/discovery/sql-wwi-oltp-git.jsonl#L242).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Integration

ID: sql-wwi-oltp:schema:integration. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L247](../../exports/discovery/sql-wwi-oltp-git.jsonl#L247).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## PowerBI

ID: sql-wwi-oltp:schema:powerbi. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L251](../../exports/discovery/sql-wwi-oltp-git.jsonl#L251).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Purchasing

ID: sql-wwi-oltp:schema:purchasing. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L252](../../exports/discovery/sql-wwi-oltp-git.jsonl#L252).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Reports

ID: sql-wwi-oltp:schema:reports. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L253](../../exports/discovery/sql-wwi-oltp-git.jsonl#L253).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Sales

ID: sql-wwi-oltp:schema:sales. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L255](../../exports/discovery/sql-wwi-oltp-git.jsonl#L255).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Sequences

ID: sql-wwi-oltp:schema:sequences. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L256](../../exports/discovery/sql-wwi-oltp-git.jsonl#L256).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Warehouse

ID: sql-wwi-oltp:schema:warehouse. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L259](../../exports/discovery/sql-wwi-oltp-git.jsonl#L259).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi

ID: sql-wwi-oltp:schema:webapi. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L260](../../exports/discovery/sql-wwi-oltp-git.jsonl#L260).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Website

ID: sql-wwi-oltp:schema:website. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L261](../../exports/discovery/sql-wwi-oltp-git.jsonl#L261).
Resolved: none. Unresolved: 2 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Sequences.BuyingGroupID

ID: sql-wwi-oltp:sequence:sequences.buyinggroupid. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L262](../../exports/discovery/sql-wwi-oltp-git.jsonl#L262), [sql-wwi-oltp-objects.jsonl#L155](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L155), [sql-wwi-oltp-objects.csv#L158](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L158).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-022. Questions: Q-005, Q-008.

## Sequences.CityID

ID: sql-wwi-oltp:sequence:sequences.cityid. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L263](../../exports/discovery/sql-wwi-oltp-git.jsonl#L263), [sql-wwi-oltp-objects.jsonl#L156](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L156), [sql-wwi-oltp-objects.csv#L159](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L159).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-022. Questions: Q-005, Q-008.

## Sequences.ColorID

ID: sql-wwi-oltp:sequence:sequences.colorid. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L264](../../exports/discovery/sql-wwi-oltp-git.jsonl#L264), [sql-wwi-oltp-objects.jsonl#L157](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L157), [sql-wwi-oltp-objects.csv#L160](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L160).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-022. Questions: Q-005, Q-008.

## Sequences.CountryID

ID: sql-wwi-oltp:sequence:sequences.countryid. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L265](../../exports/discovery/sql-wwi-oltp-git.jsonl#L265), [sql-wwi-oltp-objects.jsonl#L158](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L158), [sql-wwi-oltp-objects.csv#L161](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L161).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-022. Questions: Q-005, Q-008.

## Sequences.CreditNoteID

ID: sql-wwi-oltp:sequence:sequences.creditnoteid. Depth: inventory. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-objects.jsonl#L159](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L159), [sql-wwi-oltp-objects.csv#L162](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L162).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-022. Questions: Q-005, Q-008.

## Sequences.CustomerCategoryID

ID: sql-wwi-oltp:sequence:sequences.customercategoryid. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L266](../../exports/discovery/sql-wwi-oltp-git.jsonl#L266), [sql-wwi-oltp-objects.jsonl#L160](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L160), [sql-wwi-oltp-objects.csv#L163](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L163).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-022. Questions: Q-005, Q-008.

## Sequences.CustomerID

ID: sql-wwi-oltp:sequence:sequences.customerid. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L267](../../exports/discovery/sql-wwi-oltp-git.jsonl#L267), [sql-wwi-oltp-objects.jsonl#L161](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L161), [sql-wwi-oltp-objects.csv#L164](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L164).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-022. Questions: Q-005, Q-008.

## Sequences.DeliveryMethodID

ID: sql-wwi-oltp:sequence:sequences.deliverymethodid. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L268](../../exports/discovery/sql-wwi-oltp-git.jsonl#L268), [sql-wwi-oltp-objects.jsonl#L162](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L162), [sql-wwi-oltp-objects.csv#L165](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L165).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-022. Questions: Q-005, Q-008.

## Sequences.InvoiceID

ID: sql-wwi-oltp:sequence:sequences.invoiceid. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L269](../../exports/discovery/sql-wwi-oltp-git.jsonl#L269), [sql-wwi-oltp-objects.jsonl#L163](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L163), [sql-wwi-oltp-objects.csv#L166](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L166).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-022. Questions: Q-005, Q-008.

## Sequences.InvoiceLineID

ID: sql-wwi-oltp:sequence:sequences.invoicelineid. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L270](../../exports/discovery/sql-wwi-oltp-git.jsonl#L270), [sql-wwi-oltp-objects.jsonl#L164](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L164), [sql-wwi-oltp-objects.csv#L167](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L167).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-022. Questions: Q-005, Q-008.

## Sequences.LoyaltyMemberNumber

ID: sql-wwi-oltp:sequence:sequences.loyaltymembernumber. Depth: inventory. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-objects.jsonl#L165](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L165), [sql-wwi-oltp-objects.csv#L168](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L168).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-022. Questions: Q-005, Q-008.

## Sequences.OrderID

ID: sql-wwi-oltp:sequence:sequences.orderid. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L271](../../exports/discovery/sql-wwi-oltp-git.jsonl#L271), [sql-wwi-oltp-objects.jsonl#L166](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L166), [sql-wwi-oltp-objects.csv#L169](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L169).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-022. Questions: Q-005, Q-008.

## Sequences.OrderLineID

ID: sql-wwi-oltp:sequence:sequences.orderlineid. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L272](../../exports/discovery/sql-wwi-oltp-git.jsonl#L272), [sql-wwi-oltp-objects.jsonl#L167](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L167), [sql-wwi-oltp-objects.csv#L170](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L170).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-022. Questions: Q-005, Q-008.

## Sequences.OutboundMessageID

ID: sql-wwi-oltp:sequence:sequences.outboundmessageid. Depth: inventory. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-objects.jsonl#L168](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L168), [sql-wwi-oltp-objects.csv#L171](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L171).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-022. Questions: Q-005, Q-008.

## Sequences.PackageTypeID

ID: sql-wwi-oltp:sequence:sequences.packagetypeid. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L273](../../exports/discovery/sql-wwi-oltp-git.jsonl#L273), [sql-wwi-oltp-objects.jsonl#L169](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L169), [sql-wwi-oltp-objects.csv#L172](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L172).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-022. Questions: Q-005, Q-008.

## Sequences.PaymentMethodID

ID: sql-wwi-oltp:sequence:sequences.paymentmethodid. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L274](../../exports/discovery/sql-wwi-oltp-git.jsonl#L274), [sql-wwi-oltp-objects.jsonl#L170](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L170), [sql-wwi-oltp-objects.csv#L173](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L173).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-021. Questions: Q-005, Q-008.

## Sequences.PersonID

ID: sql-wwi-oltp:sequence:sequences.personid. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L275](../../exports/discovery/sql-wwi-oltp-git.jsonl#L275), [sql-wwi-oltp-objects.jsonl#L171](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L171), [sql-wwi-oltp-objects.csv#L174](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L174).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-021. Questions: Q-005, Q-008.

## Sequences.PromotionID

ID: sql-wwi-oltp:sequence:sequences.promotionid. Depth: inventory. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-objects.jsonl#L172](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L172), [sql-wwi-oltp-objects.csv#L175](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L175).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-021. Questions: Q-005, Q-008.

## Sequences.PurchaseOrderID

ID: sql-wwi-oltp:sequence:sequences.purchaseorderid. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L276](../../exports/discovery/sql-wwi-oltp-git.jsonl#L276), [sql-wwi-oltp-objects.jsonl#L173](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L173), [sql-wwi-oltp-objects.csv#L176](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L176).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-021. Questions: Q-005, Q-008.

## Sequences.PurchaseOrderLineID

ID: sql-wwi-oltp:sequence:sequences.purchaseorderlineid. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L277](../../exports/discovery/sql-wwi-oltp-git.jsonl#L277), [sql-wwi-oltp-objects.jsonl#L174](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L174), [sql-wwi-oltp-objects.csv#L177](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L177).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-021. Questions: Q-005, Q-008.

## Sequences.QuoteID

ID: sql-wwi-oltp:sequence:sequences.quoteid. Depth: inventory. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-objects.jsonl#L175](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L175), [sql-wwi-oltp-objects.csv#L178](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L178).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-021. Questions: Q-005, Q-008.

## Sequences.ReturnAuthorizationID

ID: sql-wwi-oltp:sequence:sequences.returnauthorizationid. Depth: inventory. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-objects.jsonl#L178](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L178), [sql-wwi-oltp-objects.csv#L181](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L181).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-021. Questions: Q-005, Q-008.

## Sequences.ShipmentID

ID: sql-wwi-oltp:sequence:sequences.shipmentid. Depth: inventory. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-objects.jsonl#L179](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L179), [sql-wwi-oltp-objects.csv#L182](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L182).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-021. Questions: Q-005, Q-008.

## Sequences.ShipmentLineID

ID: sql-wwi-oltp:sequence:sequences.shipmentlineid. Depth: inventory. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-objects.jsonl#L180](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L180), [sql-wwi-oltp-objects.csv#L183](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L183).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-021. Questions: Q-005, Q-008.

## Sequences.SpecialDealID

ID: sql-wwi-oltp:sequence:sequences.specialdealid. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L278](../../exports/discovery/sql-wwi-oltp-git.jsonl#L278), [sql-wwi-oltp-objects.jsonl#L181](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L181), [sql-wwi-oltp-objects.csv#L184](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L184).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-021. Questions: Q-005, Q-008.

## Sequences.StateProvinceID

ID: sql-wwi-oltp:sequence:sequences.stateprovinceid. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L279](../../exports/discovery/sql-wwi-oltp-git.jsonl#L279), [sql-wwi-oltp-objects.jsonl#L182](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L182), [sql-wwi-oltp-objects.csv#L185](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L185).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-021. Questions: Q-005, Q-008.

## Sequences.StockGroupID

ID: sql-wwi-oltp:sequence:sequences.stockgroupid. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L280](../../exports/discovery/sql-wwi-oltp-git.jsonl#L280), [sql-wwi-oltp-objects.jsonl#L183](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L183), [sql-wwi-oltp-objects.csv#L186](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L186).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-021. Questions: Q-005, Q-008.

## Sequences.StockItemID

ID: sql-wwi-oltp:sequence:sequences.stockitemid. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L281](../../exports/discovery/sql-wwi-oltp-git.jsonl#L281), [sql-wwi-oltp-objects.jsonl#L184](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L184), [sql-wwi-oltp-objects.csv#L187](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L187).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-021. Questions: Q-005, Q-008.

## Sequences.StockItemStockGroupID

ID: sql-wwi-oltp:sequence:sequences.stockitemstockgroupid. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L282](../../exports/discovery/sql-wwi-oltp-git.jsonl#L282), [sql-wwi-oltp-objects.jsonl#L185](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L185), [sql-wwi-oltp-objects.csv#L188](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L188).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-021. Questions: Q-005, Q-008.

## Sequences.StockMovementID

ID: sql-wwi-oltp:sequence:sequences.stockmovementid. Depth: inventory. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-objects.jsonl#L186](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L186), [sql-wwi-oltp-objects.csv#L189](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L189).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-021. Questions: Q-005, Q-008.

## Sequences.SupplierCategoryID

ID: sql-wwi-oltp:sequence:sequences.suppliercategoryid. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L283](../../exports/discovery/sql-wwi-oltp-git.jsonl#L283), [sql-wwi-oltp-objects.jsonl#L187](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L187), [sql-wwi-oltp-objects.csv#L190](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L190).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-021. Questions: Q-005, Q-008.

## Sequences.SupplierID

ID: sql-wwi-oltp:sequence:sequences.supplierid. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L284](../../exports/discovery/sql-wwi-oltp-git.jsonl#L284), [sql-wwi-oltp-objects.jsonl#L188](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L188), [sql-wwi-oltp-objects.csv#L191](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L191).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-021. Questions: Q-005, Q-008.

## Sequences.SystemParameterID

ID: sql-wwi-oltp:sequence:sequences.systemparameterid. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L285](../../exports/discovery/sql-wwi-oltp-git.jsonl#L285), [sql-wwi-oltp-objects.jsonl#L189](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L189), [sql-wwi-oltp-objects.csv#L192](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L192).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-021. Questions: Q-005, Q-008.

## Sequences.TransactionID

ID: sql-wwi-oltp:sequence:sequences.transactionid. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L286](../../exports/discovery/sql-wwi-oltp-git.jsonl#L286), [sql-wwi-oltp-objects.jsonl#L190](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L190), [sql-wwi-oltp-objects.csv#L193](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L193).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-021. Questions: Q-005, Q-008.

## Sequences.TransactionTypeID

ID: sql-wwi-oltp:sequence:sequences.transactiontypeid. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L287](../../exports/discovery/sql-wwi-oltp-git.jsonl#L287), [sql-wwi-oltp-objects.jsonl#L191](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L191), [sql-wwi-oltp-objects.csv#L194](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L194).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-021. Questions: Q-005, Q-008.

## Application.Cities

ID: sql-wwi-oltp:table:application.cities. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L144](../../exports/discovery/sql-wwi-oltp-git.jsonl#L144), [sql-wwi-oltp-objects.jsonl#L2](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L2), [sql-wwi-oltp-row_estimates.jsonl#L1](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L1), [sql-wwi-oltp-objects.csv#L3](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L3).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:application.stateprovinces; reads → sql-wwi-oltp:table:application.cities_archive; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:application.stateprovinces. Unresolved: 7 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-091. Questions: Q-005, Q-008.

## Application.Cities_Archive

ID: sql-wwi-oltp:table:application.cities_archive. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L145](../../exports/discovery/sql-wwi-oltp-git.jsonl#L145), [sql-wwi-oltp-objects.jsonl#L3](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L3), [sql-wwi-oltp-row_estimates.jsonl#L2](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L2), [sql-wwi-oltp-objects.csv#L4](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L4).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-024. Questions: Q-005, Q-008.

## Application.Countries

ID: sql-wwi-oltp:table:application.countries. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L146](../../exports/discovery/sql-wwi-oltp-git.jsonl#L146), [sql-wwi-oltp-objects.jsonl#L13](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L13), [sql-wwi-oltp-row_estimates.jsonl#L3](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L3), [sql-wwi-oltp-objects.csv#L14](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L14).
Resolved: depends_on → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:application.countries_archive; reads → sql-wwi-oltp:table:application.people. Unresolved: 12 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-056. Questions: Q-005, Q-008.

## Application.Countries_Archive

ID: sql-wwi-oltp:table:application.countries_archive. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L147](../../exports/discovery/sql-wwi-oltp-git.jsonl#L147), [sql-wwi-oltp-objects.jsonl#L14](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L14), [sql-wwi-oltp-row_estimates.jsonl#L4](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L4), [sql-wwi-oltp-objects.csv#L15](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L15).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-024. Questions: Q-005, Q-008.

## Application.DeliveryMethods

ID: sql-wwi-oltp:table:application.deliverymethods. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L148](../../exports/discovery/sql-wwi-oltp-git.jsonl#L148), [sql-wwi-oltp-objects.jsonl#L16](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L16), [sql-wwi-oltp-row_estimates.jsonl#L5](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L5), [sql-wwi-oltp-objects.csv#L17](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L17).
Resolved: depends_on → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:application.deliverymethods_archive; reads → sql-wwi-oltp:table:application.people. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-056. Questions: Q-005, Q-008.

## Application.DeliveryMethods_Archive

ID: sql-wwi-oltp:table:application.deliverymethods_archive. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L149](../../exports/discovery/sql-wwi-oltp-git.jsonl#L149), [sql-wwi-oltp-objects.jsonl#L17](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L17), [sql-wwi-oltp-row_estimates.jsonl#L6](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L6), [sql-wwi-oltp-objects.csv#L18](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L18).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-024. Questions: Q-005, Q-008.

## Application.EmployeeShifts

ID: sql-wwi-oltp:table:application.employeeshifts. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L67](../../exports/discovery/sql-wwi-oltp-git.jsonl#L67), [sql-wwi-oltp-objects.jsonl#L19](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L19), [sql-wwi-oltp-row_estimates.jsonl#L7](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L7), [sql-wwi-oltp-objects.csv#L20](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L20).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:warehouse.warehousesites; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:warehouse.warehousesites. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-103. Questions: Q-005, Q-008.

## Application.ExtensionAttributeDefinitions

ID: sql-wwi-oltp:table:application.extensionattributedefinitions. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L68](../../exports/discovery/sql-wwi-oltp-git.jsonl#L68), [sql-wwi-oltp-objects.jsonl#L20](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L20), [sql-wwi-oltp-row_estimates.jsonl#L8](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L8), [sql-wwi-oltp-objects.csv#L21](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L21).
Resolved: depends_on → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:application.people. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-056. Questions: Q-005, Q-008.

## Application.ExtensionAttributeValues

ID: sql-wwi-oltp:table:application.extensionattributevalues. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L69](../../exports/discovery/sql-wwi-oltp-git.jsonl#L69), [sql-wwi-oltp-objects.jsonl#L21](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L21), [sql-wwi-oltp-row_estimates.jsonl#L9](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L9), [sql-wwi-oltp-objects.csv#L22](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L22).
Resolved: depends_on → sql-wwi-oltp:table:application.extensionattributedefinitions; depends_on → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:application.extensionattributedefinitions; reads → sql-wwi-oltp:table:application.people. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-076. Questions: Q-005, Q-008.

## Application.Logs

ID: sql-wwi-oltp:table:application.logs. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L150](../../exports/discovery/sql-wwi-oltp-git.jsonl#L150).
Resolved: none. Unresolved: 7 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Application.PaymentMethods

ID: sql-wwi-oltp:table:application.paymentmethods. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L151](../../exports/discovery/sql-wwi-oltp-git.jsonl#L151), [sql-wwi-oltp-objects.jsonl#L22](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L22), [sql-wwi-oltp-row_estimates.jsonl#L10](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L10), [sql-wwi-oltp-objects.csv#L23](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L23).
Resolved: depends_on → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:application.paymentmethods_archive; reads → sql-wwi-oltp:table:application.people. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-056. Questions: Q-005, Q-008.

## Application.PaymentMethods_Archive

ID: sql-wwi-oltp:table:application.paymentmethods_archive. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L152](../../exports/discovery/sql-wwi-oltp-git.jsonl#L152), [sql-wwi-oltp-objects.jsonl#L23](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L23), [sql-wwi-oltp-row_estimates.jsonl#L11](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L11), [sql-wwi-oltp-objects.csv#L24](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L24).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-023. Questions: Q-005, Q-008.

## Application.People

ID: sql-wwi-oltp:table:application.people. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L153](../../exports/discovery/sql-wwi-oltp-git.jsonl#L153), [sql-wwi-oltp-objects.jsonl#L24](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L24), [sql-wwi-oltp-row_estimates.jsonl#L12](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L12), [sql-wwi-oltp-objects.csv#L25](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L25).
Resolved: depends_on → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:application.people_archive. Unresolved: 23 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-039. Questions: Q-005, Q-008.

## Application.People_Archive

ID: sql-wwi-oltp:table:application.people_archive. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L154](../../exports/discovery/sql-wwi-oltp-git.jsonl#L154), [sql-wwi-oltp-objects.jsonl#L25](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L25), [sql-wwi-oltp-row_estimates.jsonl#L13](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L13), [sql-wwi-oltp-objects.csv#L26](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L26).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-024. Questions: Q-005, Q-008.

## Application.SalesTeamMembers

ID: sql-wwi-oltp:table:application.salesteammembers. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L66](../../exports/discovery/sql-wwi-oltp-git.jsonl#L66), [sql-wwi-oltp-objects.jsonl#L26](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L26), [sql-wwi-oltp-row_estimates.jsonl#L14](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L14), [sql-wwi-oltp-objects.csv#L27](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L27).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:application.salesteammembers; depends_on → sql-wwi-oltp:table:application.salesteams; depends_on → sql-wwi-oltp:table:sales.commissionplans; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:application.salesteams; reads → sql-wwi-oltp:table:sales.commissionplans. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-091. Questions: Q-005, Q-008.

## Application.SalesTeams

ID: sql-wwi-oltp:table:application.salesteams. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L65](../../exports/discovery/sql-wwi-oltp-git.jsonl#L65), [sql-wwi-oltp-objects.jsonl#L27](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L27), [sql-wwi-oltp-row_estimates.jsonl#L15](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L15), [sql-wwi-oltp-objects.csv#L28](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L28).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:application.salesteams; depends_on → sql-wwi-oltp:table:sales.salesterritories; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:sales.salesterritories. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-076. Questions: Q-005, Q-008.

## Application.StateProvinces

ID: sql-wwi-oltp:table:application.stateprovinces. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L155](../../exports/discovery/sql-wwi-oltp-git.jsonl#L155), [sql-wwi-oltp-objects.jsonl#L28](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L28), [sql-wwi-oltp-row_estimates.jsonl#L16](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L16), [sql-wwi-oltp-objects.csv#L29](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L29).
Resolved: depends_on → sql-wwi-oltp:table:application.countries; depends_on → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:application.countries; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:application.stateprovinces_archive. Unresolved: 10 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-076. Questions: Q-005, Q-008.

## Application.StateProvinces_Archive

ID: sql-wwi-oltp:table:application.stateprovinces_archive. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L156](../../exports/discovery/sql-wwi-oltp-git.jsonl#L156), [sql-wwi-oltp-objects.jsonl#L29](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L29), [sql-wwi-oltp-row_estimates.jsonl#L17](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L17), [sql-wwi-oltp-objects.csv#L30](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L30).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-024. Questions: Q-005, Q-008.

## Application.SystemParameters

ID: sql-wwi-oltp:table:application.systemparameters. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L157](../../exports/discovery/sql-wwi-oltp-git.jsonl#L157), [sql-wwi-oltp-objects.jsonl#L30](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L30), [sql-wwi-oltp-row_estimates.jsonl#L18](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L18), [sql-wwi-oltp-objects.csv#L31](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L31).
Resolved: depends_on → sql-wwi-oltp:table:application.cities; depends_on → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:application.cities; reads → sql-wwi-oltp:table:application.people. Unresolved: 14 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-098. Questions: Q-005, Q-008.

## Application.TransactionTypes

ID: sql-wwi-oltp:table:application.transactiontypes. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L158](../../exports/discovery/sql-wwi-oltp-git.jsonl#L158), [sql-wwi-oltp-objects.jsonl#L31](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L31), [sql-wwi-oltp-row_estimates.jsonl#L19](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L19), [sql-wwi-oltp-objects.csv#L32](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L32).
Resolved: depends_on → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:application.transactiontypes_archive. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-056. Questions: Q-005, Q-008.

## Application.TransactionTypes_Archive

ID: sql-wwi-oltp:table:application.transactiontypes_archive. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L159](../../exports/discovery/sql-wwi-oltp-git.jsonl#L159), [sql-wwi-oltp-objects.jsonl#L32](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L32), [sql-wwi-oltp-row_estimates.jsonl#L20](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L20), [sql-wwi-oltp-objects.csv#L33](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L33).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-024. Questions: Q-005, Q-008.

## DataLoadSimulation.AreaCode

ID: sql-wwi-oltp:table:dataloadsimulation.areacode. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L205](../../exports/discovery/sql-wwi-oltp-git.jsonl#L205).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.ColdRoomTemperatures_temp

ID: sql-wwi-oltp:table:dataloadsimulation.coldroomtemperatures_temp. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L206](../../exports/discovery/sql-wwi-oltp-git.jsonl#L206).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.FicticiousNamePool

ID: sql-wwi-oltp:table:dataloadsimulation.ficticiousnamepool. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L207](../../exports/discovery/sql-wwi-oltp-git.jsonl#L207).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## DataLoadSimulation.SeasonVariation

ID: sql-wwi-oltp:table:dataloadsimulation.seasonvariation. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L208](../../exports/discovery/sql-wwi-oltp-git.jsonl#L208).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## dbo.SampleVersion

ID: sql-wwi-oltp:table:dbo.sampleversion. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L403](../../exports/discovery/sql-wwi-oltp-git.jsonl#L403).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Ecommerce.CartHeaders

ID: sql-wwi-oltp:table:ecommerce.cartheaders. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L47](../../exports/discovery/sql-wwi-oltp-git.jsonl#L47), [sql-wwi-oltp-objects.jsonl#L38](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L38), [sql-wwi-oltp-row_estimates.jsonl#L21](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L21), [sql-wwi-oltp-objects.csv#L39](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L39).
Resolved: depends_on → sql-wwi-oltp:table:ecommerce.websessions; depends_on → sql-wwi-oltp:table:sales.customers; depends_on → sql-wwi-oltp:table:sales.orders; depends_on → sql-wwi-oltp:table:sales.promotions; reads → sql-wwi-oltp:table:ecommerce.websessions; reads → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:sales.orders; reads → sql-wwi-oltp:table:sales.promotions. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-127. Questions: Q-005, Q-008.

## Ecommerce.CartLines

ID: sql-wwi-oltp:table:ecommerce.cartlines. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L48](../../exports/discovery/sql-wwi-oltp-git.jsonl#L48), [sql-wwi-oltp-objects.jsonl#L39](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L39), [sql-wwi-oltp-row_estimates.jsonl#L22](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L22), [sql-wwi-oltp-objects.csv#L40](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L40).
Resolved: depends_on → sql-wwi-oltp:table:ecommerce.cartheaders; depends_on → sql-wwi-oltp:table:warehouse.stockitems; reads → sql-wwi-oltp:table:ecommerce.cartheaders; reads → sql-wwi-oltp:table:warehouse.stockitems. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-131. Questions: Q-005, Q-008.

## Ecommerce.ProductReviews

ID: sql-wwi-oltp:table:ecommerce.productreviews. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L49](../../exports/discovery/sql-wwi-oltp-git.jsonl#L49), [sql-wwi-oltp-objects.jsonl#L40](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L40), [sql-wwi-oltp-row_estimates.jsonl#L23](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L23), [sql-wwi-oltp-objects.csv#L41](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L41).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:ecommerce.websessions; depends_on → sql-wwi-oltp:table:sales.customers; depends_on → sql-wwi-oltp:table:warehouse.stockitems; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:ecommerce.websessions; reads → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:warehouse.stockitems. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-110. Questions: Q-005, Q-008.

## Ecommerce.WebSessions

ID: sql-wwi-oltp:table:ecommerce.websessions. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L46](../../exports/discovery/sql-wwi-oltp-git.jsonl#L46), [sql-wwi-oltp-objects.jsonl#L43](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L43), [sql-wwi-oltp-row_estimates.jsonl#L24](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L24), [sql-wwi-oltp-objects.csv#L44](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L44).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:sales.customers. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-103. Questions: Q-005, Q-008.

## Ecommerce.WishListLines

ID: sql-wwi-oltp:table:ecommerce.wishlistlines. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L51](../../exports/discovery/sql-wwi-oltp-git.jsonl#L51), [sql-wwi-oltp-objects.jsonl#L44](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L44), [sql-wwi-oltp-row_estimates.jsonl#L25](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L25), [sql-wwi-oltp-objects.csv#L45](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L45).
Resolved: depends_on → sql-wwi-oltp:table:ecommerce.wishlists; depends_on → sql-wwi-oltp:table:warehouse.stockitems; reads → sql-wwi-oltp:table:ecommerce.wishlists; reads → sql-wwi-oltp:table:warehouse.stockitems. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-110. Questions: Q-005, Q-008.

## Ecommerce.WishLists

ID: sql-wwi-oltp:table:ecommerce.wishlists. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L50](../../exports/discovery/sql-wwi-oltp-git.jsonl#L50), [sql-wwi-oltp-objects.jsonl#L45](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L45), [sql-wwi-oltp-row_estimates.jsonl#L26](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L26), [sql-wwi-oltp-objects.csv#L46](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L46).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:sales.customers. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-103. Questions: Q-005, Q-008.

## Integration.ChangeTrackingWatermark

ID: sql-wwi-oltp:table:integration.changetrackingwatermark. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L54](../../exports/discovery/sql-wwi-oltp-git.jsonl#L54), [sql-wwi-oltp-objects.jsonl#L46](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L46), [sql-wwi-oltp-row_estimates.jsonl#L27](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L27), [sql-wwi-oltp-objects.csv#L47](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L47).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-038. Questions: Q-005, Q-008.

## Integration.DeletedRowLog

ID: sql-wwi-oltp:table:integration.deletedrowlog. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L70](../../exports/discovery/sql-wwi-oltp-git.jsonl#L70), [sql-wwi-oltp-objects.jsonl#L47](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L47), [sql-wwi-oltp-row_estimates.jsonl#L28](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L28), [sql-wwi-oltp-objects.csv#L48](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L48).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-131. Questions: Q-005, Q-008.

## Integration.InboundFileRegister

ID: sql-wwi-oltp:table:integration.inboundfileregister. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L53](../../exports/discovery/sql-wwi-oltp-git.jsonl#L53), [sql-wwi-oltp-objects.jsonl#L61](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L61), [sql-wwi-oltp-row_estimates.jsonl#L29](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L29), [sql-wwi-oltp-objects.csv#L62](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L62).
Resolved: depends_on → sql-wwi-oltp:table:integration.inboundfileregister. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-025. Questions: Q-005, Q-008.

## Integration.OutboundInterfaceQueue

ID: sql-wwi-oltp:table:integration.outboundinterfacequeue. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L52](../../exports/discovery/sql-wwi-oltp-git.jsonl#L52), [sql-wwi-oltp-objects.jsonl#L62](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L62), [sql-wwi-oltp-row_estimates.jsonl#L30](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L30), [sql-wwi-oltp-objects.csv#L63](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L63).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-137. Questions: Q-005, Q-008.

## Loyalty.LoyaltyMembers

ID: sql-wwi-oltp:table:loyalty.loyaltymembers. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L43](../../exports/discovery/sql-wwi-oltp-git.jsonl#L43), [sql-wwi-oltp-objects.jsonl#L69](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L69), [sql-wwi-oltp-row_estimates.jsonl#L31](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L31), [sql-wwi-oltp-objects.csv#L70](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L70).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:loyalty.loyaltyprograms; depends_on → sql-wwi-oltp:table:loyalty.loyaltytiers; depends_on → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:loyalty.loyaltyprograms; reads → sql-wwi-oltp:table:loyalty.loyaltytiers; reads → sql-wwi-oltp:table:sales.customers. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-124. Questions: Q-005, Q-008.

## Loyalty.LoyaltyPointsLedger

ID: sql-wwi-oltp:table:loyalty.loyaltypointsledger. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L44](../../exports/discovery/sql-wwi-oltp-git.jsonl#L44), [sql-wwi-oltp-objects.jsonl#L70](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L70), [sql-wwi-oltp-row_estimates.jsonl#L32](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L32), [sql-wwi-oltp-objects.csv#L71](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L71).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:loyalty.loyaltymembers; depends_on → sql-wwi-oltp:table:loyalty.loyaltypointsledger; depends_on → sql-wwi-oltp:table:sales.invoices; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:loyalty.loyaltymembers; reads → sql-wwi-oltp:table:sales.invoices. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-124. Questions: Q-005, Q-008.

## Loyalty.LoyaltyPrograms

ID: sql-wwi-oltp:table:loyalty.loyaltyprograms. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L41](../../exports/discovery/sql-wwi-oltp-git.jsonl#L41), [sql-wwi-oltp-objects.jsonl#L71](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L71), [sql-wwi-oltp-row_estimates.jsonl#L33](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L33), [sql-wwi-oltp-objects.csv#L72](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L72).
Resolved: depends_on → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:application.people. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-057. Questions: Q-005, Q-008.

## Loyalty.LoyaltyRedemptions

ID: sql-wwi-oltp:table:loyalty.loyaltyredemptions. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L45](../../exports/discovery/sql-wwi-oltp-git.jsonl#L45), [sql-wwi-oltp-objects.jsonl#L72](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L72), [sql-wwi-oltp-row_estimates.jsonl#L34](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L34), [sql-wwi-oltp-objects.csv#L73](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L73).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:loyalty.loyaltymembers; depends_on → sql-wwi-oltp:table:loyalty.loyaltypointsledger; depends_on → sql-wwi-oltp:table:sales.orders; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:loyalty.loyaltymembers; reads → sql-wwi-oltp:table:loyalty.loyaltypointsledger; reads → sql-wwi-oltp:table:sales.orders. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-127. Questions: Q-005, Q-008.

## Loyalty.LoyaltyTiers

ID: sql-wwi-oltp:table:loyalty.loyaltytiers. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L42](../../exports/discovery/sql-wwi-oltp-git.jsonl#L42), [sql-wwi-oltp-objects.jsonl#L73](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L73), [sql-wwi-oltp-row_estimates.jsonl#L35](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L35), [sql-wwi-oltp-objects.csv#L74](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L74).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:loyalty.loyaltyprograms; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:loyalty.loyaltyprograms. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-076. Questions: Q-005, Q-008.

## Purchasing.PurchaseOrderLines

ID: sql-wwi-oltp:table:purchasing.purchaseorderlines. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L222](../../exports/discovery/sql-wwi-oltp-git.jsonl#L222), [sql-wwi-oltp-objects.jsonl#L80](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L80), [sql-wwi-oltp-row_estimates.jsonl#L36](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L36), [sql-wwi-oltp-objects.csv#L81](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L81).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:purchasing.purchaseorders; depends_on → sql-wwi-oltp:table:warehouse.packagetypes; depends_on → sql-wwi-oltp:table:warehouse.stockitems; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:purchasing.purchaseorders; reads → sql-wwi-oltp:table:warehouse.packagetypes; reads → sql-wwi-oltp:table:warehouse.stockitems. Unresolved: 15 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-110. Questions: Q-005, Q-008.

## Purchasing.PurchaseOrders

ID: sql-wwi-oltp:table:purchasing.purchaseorders. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L223](../../exports/discovery/sql-wwi-oltp-git.jsonl#L223), [sql-wwi-oltp-objects.jsonl#L81](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L81), [sql-wwi-oltp-row_estimates.jsonl#L37](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L37), [sql-wwi-oltp-objects.csv#L82](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L82).
Resolved: depends_on → sql-wwi-oltp:table:application.deliverymethods; depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:purchasing.suppliers; reads → sql-wwi-oltp:table:application.deliverymethods; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:purchasing.suppliers. Unresolved: 14 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-103. Questions: Q-005, Q-008.

## Purchasing.SupplierCategories

ID: sql-wwi-oltp:table:purchasing.suppliercategories. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L224](../../exports/discovery/sql-wwi-oltp-git.jsonl#L224), [sql-wwi-oltp-objects.jsonl#L82](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L82), [sql-wwi-oltp-row_estimates.jsonl#L38](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L38), [sql-wwi-oltp-objects.csv#L83](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L83).
Resolved: depends_on → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:purchasing.suppliercategories_archive. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-056. Questions: Q-005, Q-008.

## Purchasing.SupplierCategories_Archive

ID: sql-wwi-oltp:table:purchasing.suppliercategories_archive. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L225](../../exports/discovery/sql-wwi-oltp-git.jsonl#L225), [sql-wwi-oltp-objects.jsonl#L83](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L83), [sql-wwi-oltp-row_estimates.jsonl#L39](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L39), [sql-wwi-oltp-objects.csv#L84](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L84).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-024. Questions: Q-005, Q-008.

## Purchasing.Suppliers

ID: sql-wwi-oltp:table:purchasing.suppliers. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L227](../../exports/discovery/sql-wwi-oltp-git.jsonl#L227), [sql-wwi-oltp-objects.jsonl#L84](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L84), [sql-wwi-oltp-row_estimates.jsonl#L40](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L40), [sql-wwi-oltp-objects.csv#L85](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L85).
Resolved: depends_on → sql-wwi-oltp:table:application.cities; depends_on → sql-wwi-oltp:table:application.deliverymethods; depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:purchasing.suppliercategories. Unresolved: 34 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-098. Questions: Q-005, Q-008.

## Purchasing.Suppliers_Archive

ID: sql-wwi-oltp:table:purchasing.suppliers_archive. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L228](../../exports/discovery/sql-wwi-oltp-git.jsonl#L228), [sql-wwi-oltp-objects.jsonl#L85](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L85), [sql-wwi-oltp-row_estimates.jsonl#L41](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L41), [sql-wwi-oltp-objects.csv#L86](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L86).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-023. Questions: Q-005, Q-008.

## Purchasing.SupplierTransactions

ID: sql-wwi-oltp:table:purchasing.suppliertransactions. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L226](../../exports/discovery/sql-wwi-oltp-git.jsonl#L226), [sql-wwi-oltp-objects.jsonl#L86](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L86), [sql-wwi-oltp-row_estimates.jsonl#L42](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L42), [sql-wwi-oltp-objects.csv#L87](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L87).
Resolved: depends_on → sql-wwi-oltp:table:application.paymentmethods; depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:application.transactiontypes; depends_on → sql-wwi-oltp:table:purchasing.purchaseorders; depends_on → sql-wwi-oltp:table:purchasing.suppliers; reads → sql-wwi-oltp:table:application.paymentmethods; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:application.transactiontypes; reads → sql-wwi-oltp:table:purchasing.purchaseorders; reads → sql-wwi-oltp:table:purchasing.suppliers. Unresolved: 19 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-110. Questions: Q-005, Q-008.

## Returns.CreditNoteLines

ID: sql-wwi-oltp:table:returns.creditnotelines. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L40](../../exports/discovery/sql-wwi-oltp-git.jsonl#L40), [sql-wwi-oltp-objects.jsonl#L87](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L87), [sql-wwi-oltp-row_estimates.jsonl#L43](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L43), [sql-wwi-oltp-objects.csv#L88](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L88).
Resolved: depends_on → sql-wwi-oltp:table:returns.creditnotes; depends_on → sql-wwi-oltp:table:returns.returnlines; depends_on → sql-wwi-oltp:table:warehouse.stockitems; reads → sql-wwi-oltp:table:returns.creditnotes; reads → sql-wwi-oltp:table:returns.returnlines; reads → sql-wwi-oltp:table:warehouse.stockitems. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-130. Questions: Q-005, Q-008.

## Returns.CreditNotes

ID: sql-wwi-oltp:table:returns.creditnotes. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L39](../../exports/discovery/sql-wwi-oltp-git.jsonl#L39), [sql-wwi-oltp-objects.jsonl#L88](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L88), [sql-wwi-oltp-row_estimates.jsonl#L44](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L44), [sql-wwi-oltp-objects.csv#L89](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L89).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:returns.returnauthorizations; depends_on → sql-wwi-oltp:table:sales.customers; depends_on → sql-wwi-oltp:table:sales.invoices; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:returns.returnauthorizations; reads → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:sales.invoices. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-130. Questions: Q-005, Q-008.

## Returns.ReturnAuthorizations

ID: sql-wwi-oltp:table:returns.returnauthorizations. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L36](../../exports/discovery/sql-wwi-oltp-git.jsonl#L36), [sql-wwi-oltp-objects.jsonl#L89](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L89), [sql-wwi-oltp-row_estimates.jsonl#L45](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L45), [sql-wwi-oltp-objects.csv#L90](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L90).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:sales.customers; depends_on → sql-wwi-oltp:table:sales.invoices; depends_on → sql-wwi-oltp:table:shipping.carriers; depends_on → sql-wwi-oltp:table:warehouse.warehousesites; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:sales.invoices; reads → sql-wwi-oltp:table:shipping.carriers; reads → sql-wwi-oltp:table:warehouse.warehousesites. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-130. Questions: Q-005, Q-008.

## Returns.ReturnInspections

ID: sql-wwi-oltp:table:returns.returninspections. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L38](../../exports/discovery/sql-wwi-oltp-git.jsonl#L38), [sql-wwi-oltp-objects.jsonl#L90](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L90), [sql-wwi-oltp-row_estimates.jsonl#L46](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L46), [sql-wwi-oltp-objects.csv#L91](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L91).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:returns.returnlines; depends_on → sql-wwi-oltp:table:warehouse.warehousesites; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:returns.returnlines; reads → sql-wwi-oltp:table:warehouse.warehousesites. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-130. Questions: Q-005, Q-008.

## Returns.ReturnLines

ID: sql-wwi-oltp:table:returns.returnlines. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L37](../../exports/discovery/sql-wwi-oltp-git.jsonl#L37), [sql-wwi-oltp-objects.jsonl#L91](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L91), [sql-wwi-oltp-row_estimates.jsonl#L47](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L47), [sql-wwi-oltp-objects.csv#L92](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L92).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:returns.returnauthorizations; depends_on → sql-wwi-oltp:table:returns.returnreasons; depends_on → sql-wwi-oltp:table:sales.invoicelines; depends_on → sql-wwi-oltp:table:warehouse.stockitems; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:returns.returnauthorizations; reads → sql-wwi-oltp:table:returns.returnreasons; reads → sql-wwi-oltp:table:sales.invoicelines; reads → sql-wwi-oltp:table:warehouse.stockitems. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-130. Questions: Q-005, Q-008.

## Returns.ReturnReasons

ID: sql-wwi-oltp:table:returns.returnreasons. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L35](../../exports/discovery/sql-wwi-oltp-git.jsonl#L35), [sql-wwi-oltp-objects.jsonl#L92](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L92), [sql-wwi-oltp-row_estimates.jsonl#L48](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L48), [sql-wwi-oltp-objects.csv#L93](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L93).
Resolved: depends_on → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:application.people. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-057. Questions: Q-005, Q-008.

## Sales.Backorders

ID: sql-wwi-oltp:table:sales.backorders. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L58](../../exports/discovery/sql-wwi-oltp-git.jsonl#L58), [sql-wwi-oltp-objects.jsonl#L99](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L99), [sql-wwi-oltp-row_estimates.jsonl#L49](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L49), [sql-wwi-oltp-objects.csv#L100](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L100).
Resolved: depends_on → sql-wwi-oltp:table:purchasing.purchaseorderlines; depends_on → sql-wwi-oltp:table:sales.orderlines; depends_on → sql-wwi-oltp:table:sales.orders; depends_on → sql-wwi-oltp:table:warehouse.stockitems; reads → sql-wwi-oltp:table:purchasing.purchaseorderlines; reads → sql-wwi-oltp:table:sales.orderlines; reads → sql-wwi-oltp:table:sales.orders; reads → sql-wwi-oltp:table:warehouse.stockitems. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-127. Questions: Q-005, Q-008.

## Sales.BuyingGroups

ID: sql-wwi-oltp:table:sales.buyinggroups. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L229](../../exports/discovery/sql-wwi-oltp-git.jsonl#L229), [sql-wwi-oltp-objects.jsonl#L100](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L100), [sql-wwi-oltp-row_estimates.jsonl#L50](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L50), [sql-wwi-oltp-objects.csv#L101](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L101).
Resolved: depends_on → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:sales.buyinggroups_archive. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-056. Questions: Q-005, Q-008.

## Sales.BuyingGroups_Archive

ID: sql-wwi-oltp:table:sales.buyinggroups_archive. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L230](../../exports/discovery/sql-wwi-oltp-git.jsonl#L230), [sql-wwi-oltp-objects.jsonl#L101](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L101), [sql-wwi-oltp-row_estimates.jsonl#L51](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L51), [sql-wwi-oltp-objects.csv#L102](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L102).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-024. Questions: Q-005, Q-008.

## Sales.CommissionAccruals

ID: sql-wwi-oltp:table:sales.commissionaccruals. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L11](../../exports/discovery/sql-wwi-oltp-git.jsonl#L11), [sql-wwi-oltp-objects.jsonl#L102](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L102), [sql-wwi-oltp-row_estimates.jsonl#L52](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L52), [sql-wwi-oltp-objects.csv#L103](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L103).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:sales.commissionaccruals; depends_on → sql-wwi-oltp:table:sales.commissionplans; depends_on → sql-wwi-oltp:table:sales.invoicelines; depends_on → sql-wwi-oltp:table:sales.invoices; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:sales.commissionplans; reads → sql-wwi-oltp:table:sales.invoicelines; reads → sql-wwi-oltp:table:sales.invoices. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-135. Questions: Q-005, Q-008.

## Sales.CommissionPlans

ID: sql-wwi-oltp:table:sales.commissionplans. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L10](../../exports/discovery/sql-wwi-oltp-git.jsonl#L10), [sql-wwi-oltp-objects.jsonl#L103](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L103), [sql-wwi-oltp-row_estimates.jsonl#L53](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L53), [sql-wwi-oltp-objects.csv#L104](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L104).
Resolved: depends_on → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:application.people. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-056. Questions: Q-005, Q-008.

## Sales.CustomerCategories

ID: sql-wwi-oltp:table:sales.customercategories. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L231](../../exports/discovery/sql-wwi-oltp-git.jsonl#L231), [sql-wwi-oltp-objects.jsonl#L104](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L104), [sql-wwi-oltp-row_estimates.jsonl#L54](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L54), [sql-wwi-oltp-objects.csv#L105](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L105).
Resolved: depends_on → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:sales.customercategories_archive. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-056. Questions: Q-005, Q-008.

## Sales.CustomerCategories_Archive

ID: sql-wwi-oltp:table:sales.customercategories_archive. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L232](../../exports/discovery/sql-wwi-oltp-git.jsonl#L232), [sql-wwi-oltp-objects.jsonl#L105](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L105), [sql-wwi-oltp-row_estimates.jsonl#L55](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L55), [sql-wwi-oltp-objects.csv#L106](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L106).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-024. Questions: Q-005, Q-008.

## Sales.CustomerCreditHolds

ID: sql-wwi-oltp:table:sales.customercreditholds. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L64](../../exports/discovery/sql-wwi-oltp-git.jsonl#L64), [sql-wwi-oltp-objects.jsonl#L106](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L106), [sql-wwi-oltp-row_estimates.jsonl#L56](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L56), [sql-wwi-oltp-objects.csv#L107](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L107).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:sales.customers. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-136. Questions: Q-005, Q-008.

## Sales.CustomerDisputes

ID: sql-wwi-oltp:table:sales.customerdisputes. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L62](../../exports/discovery/sql-wwi-oltp-git.jsonl#L62), [sql-wwi-oltp-objects.jsonl#L107](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L107), [sql-wwi-oltp-row_estimates.jsonl#L57](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L57), [sql-wwi-oltp-objects.csv#L108](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L108).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:returns.creditnotes; depends_on → sql-wwi-oltp:table:sales.customers; depends_on → sql-wwi-oltp:table:sales.invoices; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:returns.creditnotes; reads → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:sales.invoices. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-131. Questions: Q-005, Q-008.

## Sales.CustomerPayments

ID: sql-wwi-oltp:table:sales.customerpayments. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L59](../../exports/discovery/sql-wwi-oltp-git.jsonl#L59), [sql-wwi-oltp-objects.jsonl#L108](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L108), [sql-wwi-oltp-row_estimates.jsonl#L58](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L58), [sql-wwi-oltp-objects.csv#L109](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L109).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:sales.customers. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-103. Questions: Q-005, Q-008.

## Sales.Customers

ID: sql-wwi-oltp:table:sales.customers. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L234](../../exports/discovery/sql-wwi-oltp-git.jsonl#L234), [sql-wwi-oltp-objects.jsonl#L109](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L109), [sql-wwi-oltp-row_estimates.jsonl#L59](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L59), [sql-wwi-oltp-objects.csv#L110](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L110).
Resolved: depends_on → sql-wwi-oltp:table:application.cities; depends_on → sql-wwi-oltp:table:application.deliverymethods; depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:sales.buyinggroups; depends_on → sql-wwi-oltp:table:sales.customercategories; depends_on → sql-wwi-oltp:table:sales.customers; depends_on → sql-wwi-oltp:table:sales.pricelists; depends_on → sql-wwi-oltp:table:sales.salesterritories; reads → sql-wwi-oltp:table:application.cities; reads → sql-wwi-oltp:table:application.deliverymethods; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:sales.buyinggroups; reads → sql-wwi-oltp:table:sales.customercategories; reads → sql-wwi-oltp:table:sales.customers_archive. Unresolved: 37 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-098. Questions: Q-005, Q-008.

## Sales.Customers_Archive

ID: sql-wwi-oltp:table:sales.customers_archive. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L235](../../exports/discovery/sql-wwi-oltp-git.jsonl#L235), [sql-wwi-oltp-objects.jsonl#L110](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L110), [sql-wwi-oltp-row_estimates.jsonl#L60](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L60), [sql-wwi-oltp-objects.csv#L111](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L111).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-024. Questions: Q-005, Q-008.

## Sales.CustomerSegmentAssignments

ID: sql-wwi-oltp:table:sales.customersegmentassignments. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L13](../../exports/discovery/sql-wwi-oltp-git.jsonl#L13), [sql-wwi-oltp-objects.jsonl#L111](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L111), [sql-wwi-oltp-row_estimates.jsonl#L61](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L61), [sql-wwi-oltp-objects.csv#L112](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L112).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:sales.customers; depends_on → sql-wwi-oltp:table:sales.customersegments; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:sales.customersegments. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-104. Questions: Q-005, Q-008.

## Sales.CustomerSegments

ID: sql-wwi-oltp:table:sales.customersegments. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L12](../../exports/discovery/sql-wwi-oltp-git.jsonl#L12), [sql-wwi-oltp-objects.jsonl#L112](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L112), [sql-wwi-oltp-row_estimates.jsonl#L62](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L62), [sql-wwi-oltp-objects.csv#L113](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L113).
Resolved: depends_on → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:application.people. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-056. Questions: Q-005, Q-008.

## Sales.CustomerStatements

ID: sql-wwi-oltp:table:sales.customerstatements. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L61](../../exports/discovery/sql-wwi-oltp-git.jsonl#L61), [sql-wwi-oltp-objects.jsonl#L113](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L113), [sql-wwi-oltp-row_estimates.jsonl#L63](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L63), [sql-wwi-oltp-objects.csv#L114](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L114).
Resolved: depends_on → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:sales.customers. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-103. Questions: Q-005, Q-008.

## Sales.CustomerTransactions

ID: sql-wwi-oltp:table:sales.customertransactions. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L233](../../exports/discovery/sql-wwi-oltp-git.jsonl#L233), [sql-wwi-oltp-objects.jsonl#L114](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L114), [sql-wwi-oltp-row_estimates.jsonl#L64](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L64), [sql-wwi-oltp-objects.csv#L115](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L115).
Resolved: depends_on → sql-wwi-oltp:table:application.paymentmethods; depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:application.transactiontypes; depends_on → sql-wwi-oltp:table:sales.customers; depends_on → sql-wwi-oltp:table:sales.invoices; reads → sql-wwi-oltp:table:application.paymentmethods; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:application.transactiontypes; reads → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:sales.invoices. Unresolved: 18 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-127. Questions: Q-005, Q-008.

## Sales.CustomerWriteOffs

ID: sql-wwi-oltp:table:sales.customerwriteoffs. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L63](../../exports/discovery/sql-wwi-oltp-git.jsonl#L63), [sql-wwi-oltp-objects.jsonl#L115](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L115), [sql-wwi-oltp-row_estimates.jsonl#L65](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L65), [sql-wwi-oltp-objects.csv#L116](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L116).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:sales.customerdisputes; depends_on → sql-wwi-oltp:table:sales.customers; depends_on → sql-wwi-oltp:table:sales.invoices; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:sales.customerdisputes; reads → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:sales.invoices. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-134. Questions: Q-005, Q-008.

## Sales.InvoiceLines

ID: sql-wwi-oltp:table:sales.invoicelines. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L236](../../exports/discovery/sql-wwi-oltp-git.jsonl#L236), [sql-wwi-oltp-objects.jsonl#L116](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L116), [sql-wwi-oltp-row_estimates.jsonl#L66](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L66), [sql-wwi-oltp-objects.csv#L117](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L117).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:sales.invoices; depends_on → sql-wwi-oltp:table:warehouse.packagetypes; depends_on → sql-wwi-oltp:table:warehouse.stockitems; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:sales.invoices; reads → sql-wwi-oltp:table:warehouse.packagetypes; reads → sql-wwi-oltp:table:warehouse.stockitems. Unresolved: 15 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-124. Questions: Q-005, Q-008.

## Sales.Invoices

ID: sql-wwi-oltp:table:sales.invoices. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L237](../../exports/discovery/sql-wwi-oltp-git.jsonl#L237), [sql-wwi-oltp-objects.jsonl#L117](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L117), [sql-wwi-oltp-row_estimates.jsonl#L67](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L67), [sql-wwi-oltp-objects.csv#L118](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L118).
Resolved: depends_on → sql-wwi-oltp:table:application.deliverymethods; depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:loyalty.loyaltymembers; depends_on → sql-wwi-oltp:table:sales.customers; depends_on → sql-wwi-oltp:table:sales.orders; depends_on → sql-wwi-oltp:table:sales.salesterritories; reads → sql-wwi-oltp:table:application.deliverymethods; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:sales.orders. Unresolved: 34 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-124. Questions: Q-005, Q-008.

## Sales.OrderAllocations

ID: sql-wwi-oltp:table:sales.orderallocations. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L57](../../exports/discovery/sql-wwi-oltp-git.jsonl#L57), [sql-wwi-oltp-objects.jsonl#L118](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L118), [sql-wwi-oltp-row_estimates.jsonl#L68](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L68), [sql-wwi-oltp-objects.csv#L119](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L119).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:sales.orderlines; depends_on → sql-wwi-oltp:table:warehouse.bins; depends_on → sql-wwi-oltp:table:warehouse.stockitems; depends_on → sql-wwi-oltp:table:warehouse.warehousesites; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:sales.orderlines; reads → sql-wwi-oltp:table:warehouse.bins; reads → sql-wwi-oltp:table:warehouse.stockitems; reads → sql-wwi-oltp:table:warehouse.warehousesites. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-124. Questions: Q-005, Q-008.

## Sales.OrderAmendments

ID: sql-wwi-oltp:table:sales.orderamendments. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L56](../../exports/discovery/sql-wwi-oltp-git.jsonl#L56), [sql-wwi-oltp-objects.jsonl#L119](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L119), [sql-wwi-oltp-row_estimates.jsonl#L69](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L69), [sql-wwi-oltp-objects.csv#L120](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L120).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:sales.orders; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:sales.orders. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-129. Questions: Q-005, Q-008.

## Sales.OrderDeletionLog

ID: sql-wwi-oltp:table:sales.orderdeletionlog. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L71](../../exports/discovery/sql-wwi-oltp-git.jsonl#L71), [sql-wwi-oltp-objects.jsonl#L120](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L120), [sql-wwi-oltp-row_estimates.jsonl#L70](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L70), [sql-wwi-oltp-objects.csv#L121](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L121).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-131. Questions: Q-005, Q-008.

## Sales.OrderDiscounts

ID: sql-wwi-oltp:table:sales.orderdiscounts. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L8](../../exports/discovery/sql-wwi-oltp-git.jsonl#L8), [sql-wwi-oltp-objects.jsonl#L121](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L121), [sql-wwi-oltp-row_estimates.jsonl#L71](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L71), [sql-wwi-oltp-objects.csv#L122](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L122).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:sales.orderlines; depends_on → sql-wwi-oltp:table:sales.orders; depends_on → sql-wwi-oltp:table:sales.pricelists; depends_on → sql-wwi-oltp:table:sales.promotions; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:sales.orderlines; reads → sql-wwi-oltp:table:sales.orders; reads → sql-wwi-oltp:table:sales.pricelists; reads → sql-wwi-oltp:table:sales.promotions. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-124. Questions: Q-005, Q-008.

## Sales.OrderHolds

ID: sql-wwi-oltp:table:sales.orderholds. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L55](../../exports/discovery/sql-wwi-oltp-git.jsonl#L55), [sql-wwi-oltp-objects.jsonl#L122](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L122), [sql-wwi-oltp-row_estimates.jsonl#L72](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L72), [sql-wwi-oltp-objects.csv#L123](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L123).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:sales.orders; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:sales.orders. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-124. Questions: Q-005, Q-008.

## Sales.OrderLines

ID: sql-wwi-oltp:table:sales.orderlines. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L238](../../exports/discovery/sql-wwi-oltp-git.jsonl#L238), [sql-wwi-oltp-objects.jsonl#L123](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L123), [sql-wwi-oltp-row_estimates.jsonl#L73](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L73), [sql-wwi-oltp-objects.csv#L124](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L124).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:sales.orders; depends_on → sql-wwi-oltp:table:sales.pricelistlines; depends_on → sql-wwi-oltp:table:sales.promotions; depends_on → sql-wwi-oltp:table:warehouse.packagetypes; depends_on → sql-wwi-oltp:table:warehouse.stockitems; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:sales.orders; reads → sql-wwi-oltp:table:warehouse.packagetypes; reads → sql-wwi-oltp:table:warehouse.stockitems. Unresolved: 16 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-124. Questions: Q-005, Q-008.

## Sales.Orders

ID: sql-wwi-oltp:table:sales.orders. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: devin_dev.e1_wwi_pass1_s01.orders.
Evidence: [sql-wwi-oltp-git.jsonl#L239](../../exports/discovery/sql-wwi-oltp-git.jsonl#L239), [sql-wwi-oltp-objects.jsonl#L124](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L124), [sql-wwi-oltp-row_estimates.jsonl#L74](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L74), [sql-wwi-oltp-objects.csv#L125](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L125).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:sales.customers; depends_on → sql-wwi-oltp:table:sales.orders; depends_on → sql-wwi-oltp:table:sales.pricelists; depends_on → sql-wwi-oltp:table:sales.quoteheaders; depends_on → sql-wwi-oltp:table:sales.saleschannels; depends_on → sql-wwi-oltp:table:sales.salesterritories; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:sales.customers. Unresolved: 19 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-001, WP-124. Questions: Q-002, Q-004, Q-005, Q-008. [Verification](../../evidence/samples/results.md#wp-001): not_run.

## Sales.PaymentAllocations

ID: sql-wwi-oltp:table:sales.paymentallocations. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L60](../../exports/discovery/sql-wwi-oltp-git.jsonl#L60), [sql-wwi-oltp-objects.jsonl#L125](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L125), [sql-wwi-oltp-row_estimates.jsonl#L75](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L75), [sql-wwi-oltp-objects.csv#L126](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L126).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:returns.creditnotes; depends_on → sql-wwi-oltp:table:sales.customerpayments; depends_on → sql-wwi-oltp:table:sales.invoices; depends_on → sql-wwi-oltp:table:sales.paymentallocations; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:returns.creditnotes; reads → sql-wwi-oltp:table:sales.customerpayments; reads → sql-wwi-oltp:table:sales.invoices. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-131. Questions: Q-005, Q-008.

## Sales.PriceListLines

ID: sql-wwi-oltp:table:sales.pricelistlines. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L4](../../exports/discovery/sql-wwi-oltp-git.jsonl#L4), [sql-wwi-oltp-objects.jsonl#L126](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L126), [sql-wwi-oltp-row_estimates.jsonl#L76](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L76), [sql-wwi-oltp-objects.csv#L127](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L127).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:sales.pricelists; depends_on → sql-wwi-oltp:table:warehouse.stockitems; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:sales.pricelists; reads → sql-wwi-oltp:table:warehouse.stockitems. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-110. Questions: Q-005, Q-008.

## Sales.PriceLists

ID: sql-wwi-oltp:table:sales.pricelists. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L3](../../exports/discovery/sql-wwi-oltp-git.jsonl#L3), [sql-wwi-oltp-objects.jsonl#L127](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L127), [sql-wwi-oltp-row_estimates.jsonl#L77](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L77), [sql-wwi-oltp-objects.csv#L128](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L128).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:sales.buyinggroups; depends_on → sql-wwi-oltp:table:sales.customercategories; depends_on → sql-wwi-oltp:table:sales.pricelists; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:sales.buyinggroups; reads → sql-wwi-oltp:table:sales.customercategories. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-076. Questions: Q-005, Q-008.

## Sales.PromotionLines

ID: sql-wwi-oltp:table:sales.promotionlines. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L6](../../exports/discovery/sql-wwi-oltp-git.jsonl#L6), [sql-wwi-oltp-objects.jsonl#L128](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L128), [sql-wwi-oltp-row_estimates.jsonl#L78](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L78), [sql-wwi-oltp-objects.csv#L129](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L129).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:sales.promotions; depends_on → sql-wwi-oltp:table:warehouse.stockgroups; depends_on → sql-wwi-oltp:table:warehouse.stockitems; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:sales.promotions; reads → sql-wwi-oltp:table:warehouse.stockgroups; reads → sql-wwi-oltp:table:warehouse.stockitems. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-110. Questions: Q-005, Q-008.

## Sales.PromotionRedemptions

ID: sql-wwi-oltp:table:sales.promotionredemptions. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L7](../../exports/discovery/sql-wwi-oltp-git.jsonl#L7), [sql-wwi-oltp-objects.jsonl#L129](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L129), [sql-wwi-oltp-row_estimates.jsonl#L79](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L79), [sql-wwi-oltp-objects.csv#L130](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L130).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:sales.customers; depends_on → sql-wwi-oltp:table:sales.orders; depends_on → sql-wwi-oltp:table:sales.promotions; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:sales.orders; reads → sql-wwi-oltp:table:sales.promotions. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-124. Questions: Q-005, Q-008.

## Sales.Promotions

ID: sql-wwi-oltp:table:sales.promotions. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L5](../../exports/discovery/sql-wwi-oltp-git.jsonl#L5), [sql-wwi-oltp-objects.jsonl#L130](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L130), [sql-wwi-oltp-row_estimates.jsonl#L80](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L80), [sql-wwi-oltp-objects.csv#L131](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L131).
Resolved: depends_on → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:application.people. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-056. Questions: Q-005, Q-008.

## Sales.QuoteHeaders

ID: sql-wwi-oltp:table:sales.quoteheaders. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L14](../../exports/discovery/sql-wwi-oltp-git.jsonl#L14), [sql-wwi-oltp-objects.jsonl#L131](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L131), [sql-wwi-oltp-row_estimates.jsonl#L81](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L81), [sql-wwi-oltp-objects.csv#L132](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L132).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:sales.customers; depends_on → sql-wwi-oltp:table:sales.orders; depends_on → sql-wwi-oltp:table:sales.pricelists; depends_on → sql-wwi-oltp:table:sales.quoteheaders; depends_on → sql-wwi-oltp:table:sales.saleschannels; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:sales.orders; reads → sql-wwi-oltp:table:sales.pricelists; reads → sql-wwi-oltp:table:sales.saleschannels. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-124. Questions: Q-005, Q-008.

## Sales.QuoteLines

ID: sql-wwi-oltp:table:sales.quotelines. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L15](../../exports/discovery/sql-wwi-oltp-git.jsonl#L15), [sql-wwi-oltp-objects.jsonl#L132](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L132), [sql-wwi-oltp-row_estimates.jsonl#L82](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L82), [sql-wwi-oltp-objects.csv#L133](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L133).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:sales.quoteheaders; depends_on → sql-wwi-oltp:table:warehouse.stockitems; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:sales.quoteheaders; reads → sql-wwi-oltp:table:warehouse.stockitems. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-125. Questions: Q-005, Q-008.

## Sales.SalesChannels

ID: sql-wwi-oltp:table:sales.saleschannels. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L1](../../exports/discovery/sql-wwi-oltp-git.jsonl#L1), [sql-wwi-oltp-objects.jsonl#L133](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L133), [sql-wwi-oltp-row_estimates.jsonl#L83](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L83), [sql-wwi-oltp-objects.csv#L134](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L134).
Resolved: depends_on → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:application.people. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-056. Questions: Q-005, Q-008.

## Sales.SalesQuotas

ID: sql-wwi-oltp:table:sales.salesquotas. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L9](../../exports/discovery/sql-wwi-oltp-git.jsonl#L9), [sql-wwi-oltp-objects.jsonl#L134](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L134), [sql-wwi-oltp-row_estimates.jsonl#L84](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L84), [sql-wwi-oltp-objects.csv#L135](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L135).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:sales.salesterritories; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:sales.salesterritories. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-133. Questions: Q-005, Q-008.

## Sales.SalesTerritories

ID: sql-wwi-oltp:table:sales.salesterritories. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L2](../../exports/discovery/sql-wwi-oltp-git.jsonl#L2), [sql-wwi-oltp-objects.jsonl#L135](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L135), [sql-wwi-oltp-row_estimates.jsonl#L85](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L85), [sql-wwi-oltp-objects.csv#L136](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L136).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:sales.salesterritories; reads → sql-wwi-oltp:table:application.people. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-056. Questions: Q-005, Q-008.

## Sales.SpecialDeals

ID: sql-wwi-oltp:table:sales.specialdeals. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L240](../../exports/discovery/sql-wwi-oltp-git.jsonl#L240), [sql-wwi-oltp-objects.jsonl#L136](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L136), [sql-wwi-oltp-row_estimates.jsonl#L86](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L86), [sql-wwi-oltp-objects.csv#L137](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L137).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:sales.buyinggroups; depends_on → sql-wwi-oltp:table:sales.customercategories; depends_on → sql-wwi-oltp:table:sales.customers; depends_on → sql-wwi-oltp:table:warehouse.stockgroups; depends_on → sql-wwi-oltp:table:warehouse.stockitems; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:sales.buyinggroups; reads → sql-wwi-oltp:table:sales.customercategories; reads → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:warehouse.stockgroups; reads → sql-wwi-oltp:table:warehouse.stockitems. Unresolved: 20 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-110. Questions: Q-005, Q-008.

## Shipping.Carriers

ID: sql-wwi-oltp:table:shipping.carriers. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L26](../../exports/discovery/sql-wwi-oltp-git.jsonl#L26), [sql-wwi-oltp-objects.jsonl#L192](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L192), [sql-wwi-oltp-row_estimates.jsonl#L87](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L87), [sql-wwi-oltp-objects.csv#L195](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L195).
Resolved: depends_on → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:application.people. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-056. Questions: Q-005, Q-008.

## Shipping.CustomsDeclarations

ID: sql-wwi-oltp:table:shipping.customsdeclarations. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L34](../../exports/discovery/sql-wwi-oltp-git.jsonl#L34), [sql-wwi-oltp-objects.jsonl#L193](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L193), [sql-wwi-oltp-row_estimates.jsonl#L88](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L88), [sql-wwi-oltp-objects.csv#L196](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L196).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:shipping.shipmentheaders; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:shipping.shipmentheaders. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-127. Questions: Q-005, Q-008.

## Shipping.DeliveryRoutes

ID: sql-wwi-oltp:table:shipping.deliveryroutes. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L29](../../exports/discovery/sql-wwi-oltp-git.jsonl#L29), [sql-wwi-oltp-objects.jsonl#L194](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L194), [sql-wwi-oltp-row_estimates.jsonl#L89](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L89), [sql-wwi-oltp-objects.csv#L197](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L197).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:shipping.carriers; depends_on → sql-wwi-oltp:table:warehouse.warehousesites; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:shipping.carriers; reads → sql-wwi-oltp:table:warehouse.warehousesites. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-103. Questions: Q-005, Q-008.

## Shipping.DeliveryStops

ID: sql-wwi-oltp:table:shipping.deliverystops. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L33](../../exports/discovery/sql-wwi-oltp-git.jsonl#L33), [sql-wwi-oltp-objects.jsonl#L195](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L195), [sql-wwi-oltp-row_estimates.jsonl#L90](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L90), [sql-wwi-oltp-objects.csv#L198](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L198).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:sales.customers; depends_on → sql-wwi-oltp:table:shipping.deliveryroutes; depends_on → sql-wwi-oltp:table:shipping.shipmentheaders; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:shipping.deliveryroutes; reads → sql-wwi-oltp:table:shipping.shipmentheaders. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-127. Questions: Q-005, Q-008.

## Shipping.FreightRates

ID: sql-wwi-oltp:table:shipping.freightrates. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L28](../../exports/discovery/sql-wwi-oltp-git.jsonl#L28), [sql-wwi-oltp-objects.jsonl#L196](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L196), [sql-wwi-oltp-row_estimates.jsonl#L91](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L91), [sql-wwi-oltp-objects.csv#L199](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L199).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:shipping.carriers; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:shipping.carriers. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-076. Questions: Q-005, Q-008.

## Shipping.PackagingTypes

ID: sql-wwi-oltp:table:shipping.packagingtypes. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L27](../../exports/discovery/sql-wwi-oltp-git.jsonl#L27), [sql-wwi-oltp-objects.jsonl#L197](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L197), [sql-wwi-oltp-row_estimates.jsonl#L92](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L92), [sql-wwi-oltp-objects.csv#L200](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L200).
Resolved: depends_on → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:application.people. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-056. Questions: Q-005, Q-008.

## Shipping.ShipmentEvents

ID: sql-wwi-oltp:table:shipping.shipmentevents. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L32](../../exports/discovery/sql-wwi-oltp-git.jsonl#L32), [sql-wwi-oltp-objects.jsonl#L198](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L198), [sql-wwi-oltp-row_estimates.jsonl#L93](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L93), [sql-wwi-oltp-objects.csv#L201](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L201).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:shipping.shipmentheaders; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:shipping.shipmentheaders. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-125. Questions: Q-005, Q-008.

## Shipping.ShipmentHeaders

ID: sql-wwi-oltp:table:shipping.shipmentheaders. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L30](../../exports/discovery/sql-wwi-oltp-git.jsonl#L30), [sql-wwi-oltp-objects.jsonl#L199](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L199), [sql-wwi-oltp-row_estimates.jsonl#L94](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L94), [sql-wwi-oltp-objects.csv#L202](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L202).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:sales.customers; depends_on → sql-wwi-oltp:table:sales.invoices; depends_on → sql-wwi-oltp:table:sales.orders; depends_on → sql-wwi-oltp:table:shipping.carriers; depends_on → sql-wwi-oltp:table:shipping.deliveryroutes; depends_on → sql-wwi-oltp:table:warehouse.warehousesites; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:sales.invoices; reads → sql-wwi-oltp:table:sales.orders; reads → sql-wwi-oltp:table:shipping.carriers; reads → sql-wwi-oltp:table:shipping.deliveryroutes; reads → sql-wwi-oltp:table:warehouse.warehousesites. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-125. Questions: Q-005, Q-008.

## Shipping.ShipmentLines

ID: sql-wwi-oltp:table:shipping.shipmentlines. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L31](../../exports/discovery/sql-wwi-oltp-git.jsonl#L31), [sql-wwi-oltp-objects.jsonl#L200](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L200), [sql-wwi-oltp-row_estimates.jsonl#L95](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L95), [sql-wwi-oltp-objects.csv#L203](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L203).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:sales.orderlines; depends_on → sql-wwi-oltp:table:shipping.packagingtypes; depends_on → sql-wwi-oltp:table:shipping.shipmentheaders; depends_on → sql-wwi-oltp:table:warehouse.bins; depends_on → sql-wwi-oltp:table:warehouse.stockitems; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:sales.orderlines; reads → sql-wwi-oltp:table:shipping.packagingtypes; reads → sql-wwi-oltp:table:shipping.shipmentheaders; reads → sql-wwi-oltp:table:warehouse.bins; reads → sql-wwi-oltp:table:warehouse.stockitems. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-125. Questions: Q-005, Q-008.

## Warehouse.BinContents

ID: sql-wwi-oltp:table:warehouse.bincontents. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L18](../../exports/discovery/sql-wwi-oltp-git.jsonl#L18), [sql-wwi-oltp-objects.jsonl#L207](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L207), [sql-wwi-oltp-row_estimates.jsonl#L96](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L96), [sql-wwi-oltp-objects.csv#L210](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L210).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:warehouse.bins; depends_on → sql-wwi-oltp:table:warehouse.stockitems; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:warehouse.bins; reads → sql-wwi-oltp:table:warehouse.stockitems. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-123. Questions: Q-005, Q-008.

## Warehouse.Bins

ID: sql-wwi-oltp:table:warehouse.bins. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L17](../../exports/discovery/sql-wwi-oltp-git.jsonl#L17), [sql-wwi-oltp-objects.jsonl#L208](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L208), [sql-wwi-oltp-row_estimates.jsonl#L97](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L97), [sql-wwi-oltp-objects.csv#L211](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L211).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:warehouse.warehousesites; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:warehouse.warehousesites. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-103. Questions: Q-005, Q-008.

## Warehouse.ColdRoomTemperatures

ID: sql-wwi-oltp:table:warehouse.coldroomtemperatures. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L294](../../exports/discovery/sql-wwi-oltp-git.jsonl#L294), [sql-wwi-oltp-objects.jsonl#L209](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L209), [sql-wwi-oltp-row_estimates.jsonl#L98](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L98), [sql-wwi-oltp-objects.csv#L212](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L212).
Resolved: reads → sql-wwi-oltp:table:warehouse.coldroomtemperatures_archive. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-037. Questions: Q-005, Q-008.

## Warehouse.ColdRoomTemperatures_Archive

ID: sql-wwi-oltp:table:warehouse.coldroomtemperatures_archive. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L295](../../exports/discovery/sql-wwi-oltp-git.jsonl#L295), [sql-wwi-oltp-objects.jsonl#L210](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L210), [sql-wwi-oltp-row_estimates.jsonl#L99](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L99), [sql-wwi-oltp-objects.csv#L213](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L213).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-023. Questions: Q-005, Q-008.

## Warehouse.Colors

ID: sql-wwi-oltp:table:warehouse.colors. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L296](../../exports/discovery/sql-wwi-oltp-git.jsonl#L296), [sql-wwi-oltp-objects.jsonl#L211](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L211), [sql-wwi-oltp-row_estimates.jsonl#L100](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L100), [sql-wwi-oltp-objects.csv#L214](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L214).
Resolved: depends_on → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:warehouse.colors_archive. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-056. Questions: Q-005, Q-008.

## Warehouse.Colors_Archive

ID: sql-wwi-oltp:table:warehouse.colors_archive. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L297](../../exports/discovery/sql-wwi-oltp-git.jsonl#L297), [sql-wwi-oltp-objects.jsonl#L212](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L212), [sql-wwi-oltp-row_estimates.jsonl#L101](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L101), [sql-wwi-oltp-objects.csv#L215](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L215).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-024. Questions: Q-005, Q-008.

## Warehouse.CycleCountLines

ID: sql-wwi-oltp:table:warehouse.cyclecountlines. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L23](../../exports/discovery/sql-wwi-oltp-git.jsonl#L23), [sql-wwi-oltp-objects.jsonl#L213](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L213), [sql-wwi-oltp-row_estimates.jsonl#L102](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L102), [sql-wwi-oltp-objects.csv#L216](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L216).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:warehouse.bins; depends_on → sql-wwi-oltp:table:warehouse.cyclecounts; depends_on → sql-wwi-oltp:table:warehouse.stockitems; depends_on → sql-wwi-oltp:table:warehouse.stockmovementdetails; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:warehouse.bins; reads → sql-wwi-oltp:table:warehouse.cyclecounts; reads → sql-wwi-oltp:table:warehouse.stockitems; reads → sql-wwi-oltp:table:warehouse.stockmovementdetails. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-120. Questions: Q-005, Q-008.

## Warehouse.CycleCounts

ID: sql-wwi-oltp:table:warehouse.cyclecounts. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L22](../../exports/discovery/sql-wwi-oltp-git.jsonl#L22), [sql-wwi-oltp-objects.jsonl#L214](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L214), [sql-wwi-oltp-row_estimates.jsonl#L103](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L103), [sql-wwi-oltp-objects.csv#L217](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L217).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:warehouse.cyclecounts; depends_on → sql-wwi-oltp:table:warehouse.warehousesites; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:warehouse.warehousesites. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-120. Questions: Q-005, Q-008.

## Warehouse.PackageTypes

ID: sql-wwi-oltp:table:warehouse.packagetypes. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L298](../../exports/discovery/sql-wwi-oltp-git.jsonl#L298), [sql-wwi-oltp-objects.jsonl#L215](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L215), [sql-wwi-oltp-row_estimates.jsonl#L104](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L104), [sql-wwi-oltp-objects.csv#L218](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L218).
Resolved: depends_on → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:warehouse.packagetypes_archive. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-056. Questions: Q-005, Q-008.

## Warehouse.PackageTypes_Archive

ID: sql-wwi-oltp:table:warehouse.packagetypes_archive. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L299](../../exports/discovery/sql-wwi-oltp-git.jsonl#L299), [sql-wwi-oltp-objects.jsonl#L216](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L216), [sql-wwi-oltp-row_estimates.jsonl#L105](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L105), [sql-wwi-oltp-objects.csv#L219](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L219).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-024. Questions: Q-005, Q-008.

## Warehouse.ReplenishmentOrders

ID: sql-wwi-oltp:table:warehouse.replenishmentorders. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L25](../../exports/discovery/sql-wwi-oltp-git.jsonl#L25), [sql-wwi-oltp-objects.jsonl#L217](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L217), [sql-wwi-oltp-row_estimates.jsonl#L106](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L106), [sql-wwi-oltp-objects.csv#L220](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L220).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:purchasing.purchaseorders; depends_on → sql-wwi-oltp:table:warehouse.replenishmentrules; depends_on → sql-wwi-oltp:table:warehouse.stockitems; depends_on → sql-wwi-oltp:table:warehouse.stocktransfers; depends_on → sql-wwi-oltp:table:warehouse.warehousesites; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:purchasing.purchaseorders; reads → sql-wwi-oltp:table:warehouse.replenishmentrules; reads → sql-wwi-oltp:table:warehouse.stockitems; reads → sql-wwi-oltp:table:warehouse.stocktransfers; reads → sql-wwi-oltp:table:warehouse.warehousesites. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-132. Questions: Q-005, Q-008.

## Warehouse.ReplenishmentRules

ID: sql-wwi-oltp:table:warehouse.replenishmentrules. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L24](../../exports/discovery/sql-wwi-oltp-git.jsonl#L24), [sql-wwi-oltp-objects.jsonl#L218](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L218), [sql-wwi-oltp-row_estimates.jsonl#L107](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L107), [sql-wwi-oltp-objects.csv#L221](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L221).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:warehouse.stockitems; depends_on → sql-wwi-oltp:table:warehouse.warehousesites; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:warehouse.stockitems; reads → sql-wwi-oltp:table:warehouse.warehousesites. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-132. Questions: Q-005, Q-008.

## Warehouse.StockGroups

ID: sql-wwi-oltp:table:warehouse.stockgroups. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L300](../../exports/discovery/sql-wwi-oltp-git.jsonl#L300), [sql-wwi-oltp-objects.jsonl#L219](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L219), [sql-wwi-oltp-row_estimates.jsonl#L108](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L108), [sql-wwi-oltp-objects.csv#L222](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L222).
Resolved: depends_on → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:warehouse.stockgroups_archive. Unresolved: 3 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-056. Questions: Q-005, Q-008.

## Warehouse.StockGroups_Archive

ID: sql-wwi-oltp:table:warehouse.stockgroups_archive. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L301](../../exports/discovery/sql-wwi-oltp-git.jsonl#L301), [sql-wwi-oltp-objects.jsonl#L220](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L220), [sql-wwi-oltp-row_estimates.jsonl#L109](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L109), [sql-wwi-oltp-objects.csv#L223](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L223).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-024. Questions: Q-005, Q-008.

## Warehouse.StockItemDeletionLog

ID: sql-wwi-oltp:table:warehouse.stockitemdeletionlog. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L72](../../exports/discovery/sql-wwi-oltp-git.jsonl#L72), [sql-wwi-oltp-objects.jsonl#L221](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L221), [sql-wwi-oltp-row_estimates.jsonl#L110](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L110), [sql-wwi-oltp-objects.csv#L224](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L224).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-127. Questions: Q-005, Q-008.

## Warehouse.StockItemHoldings

ID: sql-wwi-oltp:table:warehouse.stockitemholdings. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L302](../../exports/discovery/sql-wwi-oltp-git.jsonl#L302), [sql-wwi-oltp-objects.jsonl#L222](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L222), [sql-wwi-oltp-row_estimates.jsonl#L111](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L111), [sql-wwi-oltp-objects.csv#L225](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L225).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:warehouse.stockitems; depends_on → sql-wwi-oltp:table:warehouse.warehousesites; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:warehouse.stockitems. Unresolved: 8 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-119. Questions: Q-005, Q-008.

## Warehouse.StockItems

ID: sql-wwi-oltp:table:warehouse.stockitems. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L305](../../exports/discovery/sql-wwi-oltp-git.jsonl#L305), [sql-wwi-oltp-objects.jsonl#L223](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L223), [sql-wwi-oltp-row_estimates.jsonl#L112](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L112), [sql-wwi-oltp-objects.csv#L226](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L226).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:purchasing.suppliers; depends_on → sql-wwi-oltp:table:warehouse.colors; depends_on → sql-wwi-oltp:table:warehouse.packagetypes; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:purchasing.suppliers; reads → sql-wwi-oltp:table:warehouse.colors; reads → sql-wwi-oltp:table:warehouse.packagetypes; reads → sql-wwi-oltp:table:warehouse.stockitems_archive. Unresolved: 27 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-103. Questions: Q-005, Q-008.

## Warehouse.StockItems_Archive

ID: sql-wwi-oltp:table:warehouse.stockitems_archive. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L306](../../exports/discovery/sql-wwi-oltp-git.jsonl#L306), [sql-wwi-oltp-objects.jsonl#L224](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L224), [sql-wwi-oltp-row_estimates.jsonl#L113](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L113), [sql-wwi-oltp-objects.csv#L227](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L227).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-024. Questions: Q-005, Q-008.

## Warehouse.StockItemStockGroups

ID: sql-wwi-oltp:table:warehouse.stockitemstockgroups. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L303](../../exports/discovery/sql-wwi-oltp-git.jsonl#L303), [sql-wwi-oltp-objects.jsonl#L225](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L225), [sql-wwi-oltp-row_estimates.jsonl#L114](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L114), [sql-wwi-oltp-objects.csv#L228](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L228).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:warehouse.stockgroups; depends_on → sql-wwi-oltp:table:warehouse.stockitems; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:warehouse.stockgroups; reads → sql-wwi-oltp:table:warehouse.stockitems. Unresolved: 6 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-110. Questions: Q-005, Q-008.

## Warehouse.StockItemTransactions

ID: sql-wwi-oltp:table:warehouse.stockitemtransactions. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L304](../../exports/discovery/sql-wwi-oltp-git.jsonl#L304), [sql-wwi-oltp-objects.jsonl#L226](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L226), [sql-wwi-oltp-row_estimates.jsonl#L115](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L115), [sql-wwi-oltp-objects.csv#L229](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L229).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:application.transactiontypes; depends_on → sql-wwi-oltp:table:purchasing.purchaseorders; depends_on → sql-wwi-oltp:table:purchasing.suppliers; depends_on → sql-wwi-oltp:table:sales.customers; depends_on → sql-wwi-oltp:table:sales.invoices; depends_on → sql-wwi-oltp:table:warehouse.stockitems; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:application.transactiontypes; reads → sql-wwi-oltp:table:purchasing.purchaseorders; reads → sql-wwi-oltp:table:purchasing.suppliers; reads → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:sales.invoices; reads → sql-wwi-oltp:table:warehouse.stockitems. Unresolved: 16 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-127. Questions: Q-005, Q-008.

## Warehouse.StockMovementDetails

ID: sql-wwi-oltp:table:warehouse.stockmovementdetails. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L19](../../exports/discovery/sql-wwi-oltp-git.jsonl#L19), [sql-wwi-oltp-objects.jsonl#L227](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L227), [sql-wwi-oltp-row_estimates.jsonl#L116](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L116), [sql-wwi-oltp-objects.csv#L230](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L230).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:warehouse.bins; depends_on → sql-wwi-oltp:table:warehouse.stockitems; depends_on → sql-wwi-oltp:table:warehouse.stockmovementdetails; depends_on → sql-wwi-oltp:table:warehouse.warehousesites; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:warehouse.bins; reads → sql-wwi-oltp:table:warehouse.stockitems; reads → sql-wwi-oltp:table:warehouse.warehousesites. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-110. Questions: Q-005, Q-008.

## Warehouse.StockTransferLines

ID: sql-wwi-oltp:table:warehouse.stocktransferlines. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L21](../../exports/discovery/sql-wwi-oltp-git.jsonl#L21), [sql-wwi-oltp-objects.jsonl#L228](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L228), [sql-wwi-oltp-row_estimates.jsonl#L117](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L117), [sql-wwi-oltp-objects.csv#L231](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L231).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:warehouse.bins; depends_on → sql-wwi-oltp:table:warehouse.stockitems; depends_on → sql-wwi-oltp:table:warehouse.stocktransfers; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:warehouse.bins; reads → sql-wwi-oltp:table:warehouse.stockitems; reads → sql-wwi-oltp:table:warehouse.stocktransfers. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-111. Questions: Q-005, Q-008.

## Warehouse.StockTransfers

ID: sql-wwi-oltp:table:warehouse.stocktransfers. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L20](../../exports/discovery/sql-wwi-oltp-git.jsonl#L20), [sql-wwi-oltp-objects.jsonl#L229](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L229), [sql-wwi-oltp-row_estimates.jsonl#L118](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L118), [sql-wwi-oltp-objects.csv#L232](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L232).
Resolved: depends_on → sql-wwi-oltp:table:application.people; depends_on → sql-wwi-oltp:table:warehouse.warehousesites; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:warehouse.warehousesites. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-111. Questions: Q-005, Q-008.

## Warehouse.VehicleTemperatures

ID: sql-wwi-oltp:table:warehouse.vehicletemperatures. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L307](../../exports/discovery/sql-wwi-oltp-git.jsonl#L307), [sql-wwi-oltp-objects.jsonl#L237](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L237), [sql-wwi-oltp-row_estimates.jsonl#L119](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L119), [sql-wwi-oltp-objects.csv#L240](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L240).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-037. Questions: Q-005, Q-008.

## Warehouse.WarehouseSites

ID: sql-wwi-oltp:table:warehouse.warehousesites. Depth: parsed. Fixture presence: True; drift: unknown.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_table.
Evidence: [sql-wwi-oltp-git.jsonl#L16](../../exports/discovery/sql-wwi-oltp-git.jsonl#L16), [sql-wwi-oltp-objects.jsonl#L241](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L241), [sql-wwi-oltp-row_estimates.jsonl#L120](../../exports/discovery/sql-wwi-oltp-row_estimates.jsonl#L120), [sql-wwi-oltp-objects.csv#L244](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L244).
Resolved: depends_on → sql-wwi-oltp:table:application.cities; depends_on → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:application.cities; reads → sql-wwi-oltp:table:application.people. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-098. Questions: Q-005, Q-008.

## Ecommerce.vw_WebConversionFunnel

ID: sql-wwi-oltp:view:ecommerce.vw_webconversionfunnel. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-oltp-git.jsonl#L93](../../exports/discovery/sql-wwi-oltp-git.jsonl#L93), [sql-wwi-oltp-objects.jsonl#L42](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L42), [sql-wwi-oltp-objects.csv#L43](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L43).
Resolved: reads → sql-wwi-oltp:table:ecommerce.cartheaders; reads → sql-wwi-oltp:table:ecommerce.websessions. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-131. Questions: Q-005, Q-008.

## Integration.vw_ChangedKeysSinceWatermark

ID: sql-wwi-oltp:view:integration.vw_changedkeyssincewatermark. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-oltp-git.jsonl#L94](../../exports/discovery/sql-wwi-oltp-git.jsonl#L94), [sql-wwi-oltp-objects.jsonl#L67](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L67), [sql-wwi-oltp-objects.csv#L68](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L68).
Resolved: reads → sql-wwi-oltp:table:integration.changetrackingwatermark; reads → sql-wwi-oltp:table:returns.returnauthorizations; reads → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:sales.invoices; reads → sql-wwi-oltp:table:sales.orders; reads → sql-wwi-oltp:table:shipping.shipmentheaders. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-131. Questions: Q-005, Q-008.

## Integration.vw_DeletedKeysForExtract

ID: sql-wwi-oltp:view:integration.vw_deletedkeysforextract. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-oltp-git.jsonl#L95](../../exports/discovery/sql-wwi-oltp-git.jsonl#L95), [sql-wwi-oltp-objects.jsonl#L68](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L68), [sql-wwi-oltp-objects.csv#L69](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L69).
Resolved: reads → sql-wwi-oltp:table:integration.deletedrowlog; reads → sql-wwi-oltp:table:sales.orderdeletionlog; reads → sql-wwi-oltp:table:warehouse.stockitemdeletionlog. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-134. Questions: Q-005, Q-008.

## Loyalty.vw_LoyaltyBalance

ID: sql-wwi-oltp:view:loyalty.vw_loyaltybalance. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-oltp-git.jsonl#L92](../../exports/discovery/sql-wwi-oltp-git.jsonl#L92), [sql-wwi-oltp-objects.jsonl#L79](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L79), [sql-wwi-oltp-objects.csv#L80](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L80).
Resolved: reads → sql-wwi-oltp:table:loyalty.loyaltymembers; reads → sql-wwi-oltp:table:loyalty.loyaltypointsledger; reads → sql-wwi-oltp:table:loyalty.loyaltyprograms; reads → sql-wwi-oltp:table:loyalty.loyaltytiers. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-127. Questions: Q-005, Q-008.

## Returns.vw_CreditNoteExtract

ID: sql-wwi-oltp:view:returns.vw_creditnoteextract. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-oltp-git.jsonl#L91](../../exports/discovery/sql-wwi-oltp-git.jsonl#L91), [sql-wwi-oltp-objects.jsonl#L97](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L97), [sql-wwi-oltp-objects.csv#L98](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L98).
Resolved: reads → sql-wwi-oltp:table:returns.creditnotelines; reads → sql-wwi-oltp:table:returns.creditnotes; reads → sql-wwi-oltp:table:sales.paymentallocations. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-134. Questions: Q-005, Q-008.

## Returns.vw_ReturnExtract

ID: sql-wwi-oltp:view:returns.vw_returnextract. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-oltp-git.jsonl#L90](../../exports/discovery/sql-wwi-oltp-git.jsonl#L90), [sql-wwi-oltp-objects.jsonl#L98](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L98), [sql-wwi-oltp-objects.csv#L99](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L99).
Resolved: reads → sql-wwi-oltp:table:returns.returnauthorizations; reads → sql-wwi-oltp:table:returns.returninspections; reads → sql-wwi-oltp:table:returns.returnlines; reads → sql-wwi-oltp:table:returns.returnreasons. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-131. Questions: Q-005, Q-008.

## Sales.vw_CustomerSegmentCurrent

ID: sql-wwi-oltp:view:sales.vw_customersegmentcurrent. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-oltp-git.jsonl#L83](../../exports/discovery/sql-wwi-oltp-git.jsonl#L83), [sql-wwi-oltp-objects.jsonl#L150](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L150), [sql-wwi-oltp-objects.csv#L152](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L152).
Resolved: reads → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:sales.customersegmentassignments; reads → sql-wwi-oltp:table:sales.customersegments. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-110. Questions: Q-005, Q-008.

## Sales.vw_InvoiceExtract

ID: sql-wwi-oltp:view:sales.vw_invoiceextract. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-oltp-git.jsonl#L81](../../exports/discovery/sql-wwi-oltp-git.jsonl#L81), [sql-wwi-oltp-objects.jsonl#L151](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L151), [sql-wwi-oltp-objects.csv#L153](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L153).
Resolved: reads → sql-wwi-oltp:table:sales.customerdisputes; reads → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:sales.invoices; reads → sql-wwi-oltp:table:sales.paymentallocations; reads → sql-wwi-oltp:table:sales.salesterritories. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-134. Questions: Q-005, Q-008.

## Sales.vw_OrderActivitySummary

ID: sql-wwi-oltp:view:sales.vw_orderactivitysummary. Depth: inventory. Fixture presence: True; drift: prod_only.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-objects.csv#L154](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L154).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-006, Q-008.

## Sales.vw_OrderLineExtract

ID: sql-wwi-oltp:view:sales.vw_orderlineextract. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-oltp-git.jsonl#L80](../../exports/discovery/sql-wwi-oltp-git.jsonl#L80), [sql-wwi-oltp-objects.jsonl#L152](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L152), [sql-wwi-oltp-objects.csv#L155](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L155).
Resolved: reads → sql-wwi-oltp:table:sales.orderholds; reads → sql-wwi-oltp:table:sales.orderlines; reads → sql-wwi-oltp:table:sales.orders; reads → sql-wwi-oltp:table:sales.saleschannels; reads → sql-wwi-oltp:table:sales.salesterritories. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-127. Questions: Q-005, Q-008.

## Sales.vw_PromotionEffectiveness

ID: sql-wwi-oltp:view:sales.vw_promotioneffectiveness. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-oltp-git.jsonl#L82](../../exports/discovery/sql-wwi-oltp-git.jsonl#L82), [sql-wwi-oltp-objects.jsonl#L153](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L153), [sql-wwi-oltp-objects.csv#L156](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L156).
Resolved: reads → sql-wwi-oltp:table:sales.orderdiscounts; reads → sql-wwi-oltp:table:sales.promotionredemptions; reads → sql-wwi-oltp:table:sales.promotions. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-127. Questions: Q-005, Q-008.

## Sales.vw_SalespersonPerformance

ID: sql-wwi-oltp:view:sales.vw_salespersonperformance. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-oltp-git.jsonl#L84](../../exports/discovery/sql-wwi-oltp-git.jsonl#L84), [sql-wwi-oltp-objects.jsonl#L154](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L154), [sql-wwi-oltp-objects.csv#L157](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L157).
Resolved: reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:application.salesteammembers; reads → sql-wwi-oltp:table:application.salesteams; reads → sql-wwi-oltp:table:sales.commissionaccruals; reads → sql-wwi-oltp:table:sales.salesquotas. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-137. Questions: Q-005, Q-008.

## Shipping.vw_DeliveryPerformance

ID: sql-wwi-oltp:view:shipping.vw_deliveryperformance. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-oltp-git.jsonl#L89](../../exports/discovery/sql-wwi-oltp-git.jsonl#L89), [sql-wwi-oltp-objects.jsonl#L205](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L205), [sql-wwi-oltp-objects.csv#L208](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L208).
Resolved: reads → sql-wwi-oltp:table:shipping.carriers; reads → sql-wwi-oltp:table:shipping.deliverystops; reads → sql-wwi-oltp:table:shipping.shipmentevents; reads → sql-wwi-oltp:table:shipping.shipmentheaders. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-131. Questions: Q-005, Q-008.

## Shipping.vw_ShipmentExtract

ID: sql-wwi-oltp:view:shipping.vw_shipmentextract. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-oltp-git.jsonl#L88](../../exports/discovery/sql-wwi-oltp-git.jsonl#L88), [sql-wwi-oltp-objects.jsonl#L206](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L206), [sql-wwi-oltp-objects.csv#L209](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L209).
Resolved: reads → sql-wwi-oltp:table:shipping.carriers; reads → sql-wwi-oltp:table:shipping.customsdeclarations; reads → sql-wwi-oltp:table:shipping.shipmentheaders; reads → sql-wwi-oltp:table:shipping.shipmentlines; reads → sql-wwi-oltp:table:warehouse.warehousesites. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-131. Questions: Q-005, Q-008.

## Warehouse.vw_CycleCountVariance

ID: sql-wwi-oltp:view:warehouse.vw_cyclecountvariance. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-oltp-git.jsonl#L87](../../exports/discovery/sql-wwi-oltp-git.jsonl#L87), [sql-wwi-oltp-objects.jsonl#L238](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L238), [sql-wwi-oltp-objects.csv#L241](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L241).
Resolved: reads → sql-wwi-oltp:table:warehouse.bins; reads → sql-wwi-oltp:table:warehouse.cyclecountlines; reads → sql-wwi-oltp:table:warehouse.cyclecounts; reads → sql-wwi-oltp:table:warehouse.warehousesites. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-123. Questions: Q-005, Q-008.

## Warehouse.vw_StockMovementExtract

ID: sql-wwi-oltp:view:warehouse.vw_stockmovementextract. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-oltp-git.jsonl#L86](../../exports/discovery/sql-wwi-oltp-git.jsonl#L86), [sql-wwi-oltp-objects.jsonl#L239](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L239), [sql-wwi-oltp-objects.csv#L242](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L242).
Resolved: reads → sql-wwi-oltp:table:warehouse.bins; reads → sql-wwi-oltp:table:warehouse.stockmovementdetails; reads → sql-wwi-oltp:table:warehouse.warehousesites. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-119. Questions: Q-005, Q-008.

## Warehouse.vw_StockOnHandBySite

ID: sql-wwi-oltp:view:warehouse.vw_stockonhandbysite. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-oltp-git.jsonl#L85](../../exports/discovery/sql-wwi-oltp-git.jsonl#L85), [sql-wwi-oltp-objects.jsonl#L240](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L240), [sql-wwi-oltp-objects.csv#L243](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L243).
Resolved: reads → sql-wwi-oltp:table:warehouse.bincontents; reads → sql-wwi-oltp:table:warehouse.bins; reads → sql-wwi-oltp:table:warehouse.stockitemholdings; reads → sql-wwi-oltp:table:warehouse.warehousesites. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-127. Questions: Q-005, Q-008.

## WebApi.BuyingGroups

ID: sql-wwi-oltp:view:webapi.buyinggroups. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L361](../../exports/discovery/sql-wwi-oltp-git.jsonl#L361).
Resolved: reads → sql-wwi-oltp:table:sales.buyinggroups. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.Cities

ID: sql-wwi-oltp:view:webapi.cities. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L362](../../exports/discovery/sql-wwi-oltp-git.jsonl#L362).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.Colors

ID: sql-wwi-oltp:view:webapi.colors. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L363](../../exports/discovery/sql-wwi-oltp-git.jsonl#L363).
Resolved: reads → sql-wwi-oltp:table:warehouse.colors. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.Countries

ID: sql-wwi-oltp:view:webapi.countries. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L364](../../exports/discovery/sql-wwi-oltp-git.jsonl#L364).
Resolved: reads → sql-wwi-oltp:table:application.countries. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.CustomerCategories

ID: sql-wwi-oltp:view:webapi.customercategories. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L365](../../exports/discovery/sql-wwi-oltp-git.jsonl#L365).
Resolved: reads → sql-wwi-oltp:table:sales.customercategories. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.Customers

ID: sql-wwi-oltp:view:webapi.customers. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L367](../../exports/discovery/sql-wwi-oltp-git.jsonl#L367).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.CustomerTransactions

ID: sql-wwi-oltp:view:webapi.customertransactions. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L366](../../exports/discovery/sql-wwi-oltp-git.jsonl#L366).
Resolved: reads → sql-wwi-oltp:table:application.paymentmethods; reads → sql-wwi-oltp:table:application.transactiontypes; reads → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:sales.customertransactions; reads → sql-wwi-oltp:table:sales.invoices. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.DeliveryMethods

ID: sql-wwi-oltp:view:webapi.deliverymethods. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L368](../../exports/discovery/sql-wwi-oltp-git.jsonl#L368).
Resolved: reads → sql-wwi-oltp:table:application.deliverymethods. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.Invoices

ID: sql-wwi-oltp:view:webapi.invoices. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L369](../../exports/discovery/sql-wwi-oltp-git.jsonl#L369).
Resolved: reads → sql-wwi-oltp:table:application.deliverymethods; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:sales.invoices. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.PackageTypes

ID: sql-wwi-oltp:view:webapi.packagetypes. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L370](../../exports/discovery/sql-wwi-oltp-git.jsonl#L370).
Resolved: reads → sql-wwi-oltp:table:warehouse.packagetypes. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.PaymentMethods

ID: sql-wwi-oltp:view:webapi.paymentmethods. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L371](../../exports/discovery/sql-wwi-oltp-git.jsonl#L371).
Resolved: reads → sql-wwi-oltp:table:application.paymentmethods. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.PurchaseOrderLines

ID: sql-wwi-oltp:view:webapi.purchaseorderlines. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L372](../../exports/discovery/sql-wwi-oltp-git.jsonl#L372).
Resolved: reads → sql-wwi-oltp:table:purchasing.purchaseorderlines; reads → sql-wwi-oltp:table:warehouse.colors; reads → sql-wwi-oltp:table:warehouse.packagetypes; reads → sql-wwi-oltp:table:warehouse.stockitems. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.PurchaseOrders

ID: sql-wwi-oltp:view:webapi.purchaseorders. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L373](../../exports/discovery/sql-wwi-oltp-git.jsonl#L373).
Resolved: reads → sql-wwi-oltp:table:application.deliverymethods; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:purchasing.purchaseorders. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.SalesOrderLines

ID: sql-wwi-oltp:view:webapi.salesorderlines. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L374](../../exports/discovery/sql-wwi-oltp-git.jsonl#L374).
Resolved: reads → sql-wwi-oltp:table:sales.orderlines; reads → sql-wwi-oltp:table:warehouse.colors; reads → sql-wwi-oltp:table:warehouse.packagetypes; reads → sql-wwi-oltp:table:warehouse.stockitems. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.SalesOrders

ID: sql-wwi-oltp:view:webapi.salesorders. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L375](../../exports/discovery/sql-wwi-oltp-git.jsonl#L375).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.SpecialDeals

ID: sql-wwi-oltp:view:webapi.specialdeals. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L376](../../exports/discovery/sql-wwi-oltp-git.jsonl#L376).
Resolved: reads → sql-wwi-oltp:table:sales.buyinggroups; reads → sql-wwi-oltp:table:sales.customercategories; reads → sql-wwi-oltp:table:sales.customers; reads → sql-wwi-oltp:table:sales.specialdeals; reads → sql-wwi-oltp:table:warehouse.stockitems. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.StateProvinces

ID: sql-wwi-oltp:view:webapi.stateprovinces. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L377](../../exports/discovery/sql-wwi-oltp-git.jsonl#L377).
Resolved: reads → sql-wwi-oltp:table:application.countries; reads → sql-wwi-oltp:table:application.stateprovinces. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.StockGroups

ID: sql-wwi-oltp:view:webapi.stockgroups. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L378](../../exports/discovery/sql-wwi-oltp-git.jsonl#L378).
Resolved: reads → sql-wwi-oltp:table:warehouse.stockgroups. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.StockItems

ID: sql-wwi-oltp:view:webapi.stockitems. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L379](../../exports/discovery/sql-wwi-oltp-git.jsonl#L379).
Resolved: reads → sql-wwi-oltp:table:purchasing.suppliers; reads → sql-wwi-oltp:table:warehouse.colors; reads → sql-wwi-oltp:table:warehouse.packagetypes; reads → sql-wwi-oltp:table:warehouse.stockitemholdings; reads → sql-wwi-oltp:table:warehouse.stockitems. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.SupplierCategories

ID: sql-wwi-oltp:view:webapi.suppliercategories. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L380](../../exports/discovery/sql-wwi-oltp-git.jsonl#L380).
Resolved: reads → sql-wwi-oltp:table:purchasing.suppliercategories. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.Suppliers

ID: sql-wwi-oltp:view:webapi.suppliers. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L382](../../exports/discovery/sql-wwi-oltp-git.jsonl#L382).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.SupplierTransactions

ID: sql-wwi-oltp:view:webapi.suppliertransactions. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L381](../../exports/discovery/sql-wwi-oltp-git.jsonl#L381).
Resolved: reads → sql-wwi-oltp:table:application.paymentmethods; reads → sql-wwi-oltp:table:application.transactiontypes; reads → sql-wwi-oltp:table:purchasing.purchaseorders; reads → sql-wwi-oltp:table:purchasing.suppliers; reads → sql-wwi-oltp:table:purchasing.suppliertransactions. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WebApi.TransactionTypes

ID: sql-wwi-oltp:view:webapi.transactiontypes. Depth: parsed. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [sql-wwi-oltp-git.jsonl#L383](../../exports/discovery/sql-wwi-oltp-git.jsonl#L383).
Resolved: reads → sql-wwi-oltp:table:application.transactiontypes. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## Website.Customers

ID: sql-wwi-oltp:view:website.customers. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-oltp-git.jsonl#L400](../../exports/discovery/sql-wwi-oltp-git.jsonl#L400), [sql-wwi-oltp-objects.jsonl#L245](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L245), [sql-wwi-oltp-objects.csv#L248](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L248).
Resolved: reads → sql-wwi-oltp:table:application.cities; reads → sql-wwi-oltp:table:application.deliverymethods; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:sales.buyinggroups; reads → sql-wwi-oltp:table:sales.customercategories; reads → sql-wwi-oltp:table:sales.customers. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-103. Questions: Q-005, Q-008.

## Website.Suppliers

ID: sql-wwi-oltp:view:website.suppliers. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-oltp-git.jsonl#L401](../../exports/discovery/sql-wwi-oltp-git.jsonl#L401), [sql-wwi-oltp-objects.jsonl#L255](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L255), [sql-wwi-oltp-objects.csv#L257](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L257).
Resolved: reads → sql-wwi-oltp:table:application.cities; reads → sql-wwi-oltp:table:application.deliverymethods; reads → sql-wwi-oltp:table:application.people; reads → sql-wwi-oltp:table:purchasing.suppliercategories; reads → sql-wwi-oltp:table:purchasing.suppliers. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-103. Questions: Q-005, Q-008.

## Website.VehicleTemperatures

ID: sql-wwi-oltp:view:website.vehicletemperatures. Depth: parsed. Fixture presence: True; drift: none.
Disposition: Migrate — Confirmed fixture deployment; provisional migration candidate, usage not known. Target: uc_view.
Evidence: [sql-wwi-oltp-git.jsonl#L402](../../exports/discovery/sql-wwi-oltp-git.jsonl#L402), [sql-wwi-oltp-objects.jsonl#L256](../../exports/discovery/sql-wwi-oltp-objects.jsonl#L256), [sql-wwi-oltp-objects.csv#L258](../../exports/prod-pack/accepted/observed/sql-wwi-oltp-objects.csv#L258).
Resolved: reads → sql-wwi-oltp:table:warehouse.vehicletemperatures. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: WP-056. Questions: Q-005, Q-008.
