# Open questions and recorded answers

Run e1-wwi-pass1 · legacy input 137c0c044ae9f19e3e29f16dabe02a7a863d2fce

[Gate 2 approval and answers](../.assessment/gate2-approval.md).

## Q-001: Approve this exact Gate 2 plan revision as both DE and technical owner, including in-scope systems and the production-pack contract?

Owner: DE and technical owner; status: answered; blocking: gate.
Assumption: No approval until explicit role- and revision-bound parent-session response.
Affects: run-level.
Answer (2026-12-07T05:02Z): Approved as is: exact plan 66318ec, as both DE and technical owner.

## Q-002: Approve the bounded non-Federation copy and fixture route, its sandbox grants, proposed TTL, cleanup owner and the per-sample caps?

Owner: DE and technical owner; status: answered; blocking: gate.
Assumption: No data access for samples, transfer or sandbox writes before approval and prerequisites.
Affects: sql-wwi-oltp:table:sales.orders, sql-wwi-dw:table:fact.sale, sql-wwi-oltp:procedure:integration.getcustomerupdates, sql-wwi-dw:procedure:integration.usp_loadfactstockholding.
Answer (2026-12-07T05:02Z): Approved the copy and fixture route, caps, 24h TTL and devin_dev sandbox. Mason’s delegate owns cleanup. Transport and grants remain unverified.

## Q-003: Confirm the production database and scheduler scope, and which of the human-owned sanitized usage exports can be supplied?

Owner: DBA; status: answered; blocking: none.
Assumption: Unknown production presence and usage; no collection requested yet.
Affects: run-level.
Answer (2026-12-07T05:02Z): WWI OLTP, WWI DW and custom databases. Can provide catalog and definition checksums, real short Query Store query/procedure stats, separate synthetic 90-day fixture, SQL Agent msdb jobs/history, grants and stats. SSIS catalog run history and Power BI usage unavailable.

## Q-004: Provide an authorized ACU meter or designate a cap monitor and budget stop signal before sample dispatch?

Owner: technical owner; status: answered; blocking: none.
Assumption: Actual spend unknown; planned ceilings are not measured spend; hold dispatch until confirmed remaining allowance.
Affects: sql-wwi-oltp:table:sales.orders, sql-wwi-dw:table:fact.sale, sql-wwi-oltp:procedure:integration.getcustomerupdates, sql-wwi-dw:procedure:integration.usp_loadfactstockholding.
Answer (2026-12-07T05:02Z): Mason’s delegate monitors the 60-ACU cap with the session meter, estimated about 6 ACUs at Gate 2, and will notify on stop; continue self-estimating.

## Q-005: Who owns production retention, BI repointing and authorization of downstream target paths by domain?

Owner: technical owner; status: answered; blocking: disposition.
Assumption: No retirement or final publish path proposed; provisional pattern mapping only.
Affects: run-level.
Answer (2026-12-07T05:02Z): Mason’s delegate owns all domains in this test, including retention, BI repointing and target paths.

## Q-006: Can the owner provide safe definition or bindings for the unresolved production-only objects and the StockPosition source?

Owner: technical owner; status: open; blocking: disposition.
Assumption: Hold production-only work and unverified upstream readiness.
Affects: sql-wwi-dw:procedure:integration.usp_loadfactstockholding, agent-wwi:etl_job:wwi%20-%20calendar%20close%20verification, sql-wwi-oltp:procedure:sales.usp_getorderactivitycount, sql-wwi-oltp:view:sales.vw_orderactivitysummary.

## Q-007: Can the owner verify the report/model bindings and deployed Agent invocation targets before cutover?

Owner: technical owner; status: open; blocking: disposition.
Assumption: Keep BI and deployed Agent cutover on hold.
Affects: agent-wwi:etl_job:wwi%20-%20calendar%20close%20verification, pbi-wwi:report:wwi-salesorders, pbi-wwi:report:wwidw-sales, ssas-wwi:semantic_model:wide%20world%20importers.

## Q-008: Can the owner supply complete observed workload coverage, calibrated effort rates and vetted sample transport before implementation?

Owner: technical owner; status: open; blocking: disposition.
Assumption: No retirements, rates not calibrated, and no real-row parity claim.
Affects: sql-wwi-oltp:table:sales.orders, sql-wwi-dw:table:fact.sale, sql-wwi-oltp:procedure:integration.getcustomerupdates, sql-wwi-dw:procedure:integration.usp_loadfactstockholding.
