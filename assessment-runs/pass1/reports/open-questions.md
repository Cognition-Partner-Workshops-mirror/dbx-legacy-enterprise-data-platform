# E1 open questions (from inventory)

Answers: [Gate 2 approval](../.assessment/gate2-approval.md).

## Q-001: Approve this exact Gate 2 plan revision as both DE and technical owner, including in-scope systems and the production-pack contract?

Owner: DE and technical owner; status: answered; original blocking classification: gate.

Assumption before reply: No approval until explicit role- and revision-bound parent-session response.

Answer (2026-12-07T05:02Z): Approved as is: exact plan 66318ec, as both DE and technical owner.

Affected: run-level.

## Q-002: Approve the bounded non-Federation copy and fixture route, its sandbox grants, proposed TTL, cleanup owner and the per-sample caps?

Owner: DE and technical owner; status: answered; original blocking classification: gate.

Assumption before reply: No data access for samples, transfer or sandbox writes before approval and prerequisites.

Answer (2026-12-07T05:02Z): Approved the copy and fixture route, caps, 24h TTL and devin_dev sandbox. Mason’s delegate owns cleanup. Transport and grants remain unverified.

Affected: sql-wwi-oltp:table:sales.orders, sql-wwi-dw:table:fact.sale, sql-wwi-oltp:procedure:integration.getcustomerupdates, sql-wwi-dw:procedure:integration.usp_loadfactstockholding.

## Q-003: Confirm the production database and scheduler scope, and which of the human-owned sanitized usage exports can be supplied?

Owner: DBA; status: answered; original blocking classification: none.

Assumption before reply: Unknown production presence and usage; no collection requested yet.

Answer (2026-12-07T05:02Z): WWI OLTP, WWI DW and custom databases. Can provide catalog and definition checksums, real short Query Store query/procedure stats, separate synthetic 90-day fixture, SQL Agent msdb jobs/history, grants and stats. SSIS catalog run history and Power BI usage unavailable.

Affected: run-level.

## Q-004: Provide an authorized ACU meter or designate a cap monitor and budget stop signal before sample dispatch?

Owner: technical owner; status: answered; original blocking classification: none.

Assumption before reply: Actual spend unknown; planned ceilings are not measured spend; hold dispatch until confirmed remaining allowance.

Answer (2026-12-07T05:02Z): Mason’s delegate monitors the 60-ACU cap with the session meter, estimated about 6 ACUs at Gate 2, and will notify on stop; continue self-estimating.

Affected: sql-wwi-oltp:table:sales.orders, sql-wwi-dw:table:fact.sale, sql-wwi-oltp:procedure:integration.getcustomerupdates, sql-wwi-dw:procedure:integration.usp_loadfactstockholding.

## Q-005: Who owns production retention, BI repointing and authorization of downstream target paths by domain?

Owner: technical owner; status: answered; original blocking classification: disposition.

Assumption before reply: No retirement or final publish path proposed; provisional pattern mapping only.

Answer (2026-12-07T05:02Z): Mason’s delegate owns all domains in this test, including retention, BI repointing and target paths.

Affected: run-level.
