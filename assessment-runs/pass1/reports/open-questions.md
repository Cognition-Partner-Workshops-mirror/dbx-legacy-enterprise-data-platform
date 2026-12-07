# E1 open questions (from inventory)

## Q-001: Approve this exact Gate 2 plan revision as both DE and technical owner, including in-scope systems and the production-pack contract?

Owner: DE and technical owner; status: open; blocking: gate.

Assumption: No approval until explicit role- and revision-bound parent-session response.

Affected: run-level.

## Q-002: Approve the bounded non-Federation copy and fixture route, its sandbox grants, proposed TTL, cleanup owner and the per-sample caps?

Owner: DE and technical owner; status: open; blocking: gate.

Assumption: No data access for samples, transfer or sandbox writes before approval and prerequisites.

Affected: sql-wwi-oltp:table:sales.orders, sql-wwi-dw:table:fact.sale, sql-wwi-oltp:procedure:integration.getcustomerupdates, sql-wwi-dw:procedure:integration.usp_loadfactstockholding.

## Q-003: Confirm the production database and scheduler scope, and which of the human-owned sanitized usage exports can be supplied?

Owner: DBA; status: open; blocking: none.

Assumption: Unknown production presence and usage; no collection requested yet.

Affected: run-level.

## Q-004: Provide an authorized ACU meter or designate a cap monitor and budget stop signal before sample dispatch?

Owner: technical owner; status: open; blocking: none.

Assumption: Actual spend unknown; planned ceilings are not measured spend; hold dispatch until confirmed remaining allowance.

Affected: sql-wwi-oltp:table:sales.orders, sql-wwi-dw:table:fact.sale, sql-wwi-oltp:procedure:integration.getcustomerupdates, sql-wwi-dw:procedure:integration.usp_loadfactstockholding.

## Q-005: Who owns production retention, BI repointing and authorization of downstream target paths by domain?

Owner: technical owner; status: open; blocking: disposition.

Assumption: No retirement or final publish path proposed; provisional pattern mapping only.

Affected: run-level.
