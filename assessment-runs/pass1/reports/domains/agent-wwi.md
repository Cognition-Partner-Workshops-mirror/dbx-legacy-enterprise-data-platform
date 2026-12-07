# Domain appendix: agent-wwi

Run e1-wwi-pass1 · legacy input 137c0c044ae9f19e3e29f16dabe02a7a863d2fce

Records: 25. Owner role: technical owner. Scope, runtime evidence and unresolved relationships vary by asset.

## WWI - Calendar Close Verification

ID: agent-wwi:etl_job:wwi%20-%20calendar%20close%20verification. Depth: inventory. Fixture presence: True; drift: unknown.
Disposition: Undecided — Deployed fixture job seen, but invocation target and retained operational history not verified. Target: none.
Evidence: [agent-wwi-jobs.csv#L2](../../exports/prod-pack/accepted/observed/agent-wwi-jobs.csv#L2).
Resolved: none. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-006, Q-007, Q-008.

## WWI - Control History Purge

ID: agent-wwi:etl_job:wwi%20-%20control%20history%20purge. Depth: inventory. Fixture presence: False; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [agent-wwi-git.jsonl#L21](../../exports/discovery/agent-wwi-git.jsonl#L21).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-007, Q-008.

## WWI - Customer Master Sync

ID: agent-wwi:etl_job:wwi%20-%20customer%20master%20sync. Depth: inventory. Fixture presence: False; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [agent-wwi-git.jsonl#L7](../../exports/discovery/agent-wwi-git.jsonl#L7).
Resolved: schedules → ssis-wwi-custom:package:wwi_orchestration.master_customer_sync. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-007, Q-008.

## WWI - Daily ETL

ID: agent-wwi:etl_job:wwi%20-%20daily%20etl. Depth: inventory. Fixture presence: False; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [agent-wwi-git.jsonl#L1](../../exports/discovery/agent-wwi-git.jsonl#L1).
Resolved: schedules → ssis-wwi-custom:package:wwi_orchestration.master_daily_etl. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-007, Q-008.

## WWI - ETL Health Check

ID: agent-wwi:etl_job:wwi%20-%20etl%20health%20check. Depth: inventory. Fixture presence: False; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [agent-wwi-git.jsonl#L23](../../exports/discovery/agent-wwi-git.jsonl#L23).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-007, Q-008.

## WWI - File Ingestion

ID: agent-wwi:etl_job:wwi%20-%20file%20ingestion. Depth: inventory. Fixture presence: False; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [agent-wwi-git.jsonl#L9](../../exports/discovery/agent-wwi-git.jsonl#L9).
Resolved: schedules → ssis-wwi-custom:package:wwi_orchestration.master_file_ingestion. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-007, Q-008.

## WWI - Finance Close

ID: agent-wwi:etl_job:wwi%20-%20finance%20close. Depth: inventory. Fixture presence: False; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [agent-wwi-git.jsonl#L17](../../exports/discovery/agent-wwi-git.jsonl#L17).
Resolved: schedules → ssis-wwi-custom:package:wwi_orchestration.master_finance_close. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-007, Q-008.

## WWI - Hourly Incremental

ID: agent-wwi:etl_job:wwi%20-%20hourly%20incremental. Depth: inventory. Fixture presence: False; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [agent-wwi-git.jsonl#L3](../../exports/discovery/agent-wwi-git.jsonl#L3).
Resolved: schedules → ssis-wwi-custom:package:wwi_orchestration.master_hourly_incremental. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-007, Q-008.

## WWI - Intraday Inventory Refresh

ID: agent-wwi:etl_job:wwi%20-%20intraday%20inventory%20refresh. Depth: inventory. Fixture presence: False; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [agent-wwi-git.jsonl#L5](../../exports/discovery/agent-wwi-git.jsonl#L5).
Resolved: schedules → ssis-wwi-custom:package:wwi_orchestration.master_intraday_inventory. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-007, Q-008.

## WWI - Month End

ID: agent-wwi:etl_job:wwi%20-%20month%20end. Depth: inventory. Fixture presence: False; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [agent-wwi-git.jsonl#L15](../../exports/discovery/agent-wwi-git.jsonl#L15).
Resolved: schedules → ssis-wwi-custom:package:wwi_orchestration.master_month_end. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-007, Q-008.

## WWI - Reject Reprocessing

ID: agent-wwi:etl_job:wwi%20-%20reject%20reprocessing. Depth: inventory. Fixture presence: False; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [agent-wwi-git.jsonl#L19](../../exports/discovery/agent-wwi-git.jsonl#L19).
Resolved: none. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-007, Q-008.

## WWI - Weekly Maintenance

ID: agent-wwi:etl_job:wwi%20-%20weekly%20maintenance. Depth: inventory. Fixture presence: False; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [agent-wwi-git.jsonl#L13](../../exports/discovery/agent-wwi-git.jsonl#L13).
Resolved: schedules → ssis-wwi-custom:package:wwi_orchestration.master_weekly_maintenance. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-007, Q-008.

## WWI - Weekly Reference Refresh

ID: agent-wwi:etl_job:wwi%20-%20weekly%20reference%20refresh. Depth: inventory. Fixture presence: False; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [agent-wwi-git.jsonl#L11](../../exports/discovery/agent-wwi-git.jsonl#L11).
Resolved: schedules → ssis-wwi-custom:package:wwi_orchestration.master_weekly_reference_load. Unresolved: 1 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-007, Q-008.

## WWI - Every 15 Minutes

ID: agent-wwi:schedule:wwi%20-%20every%2015%20minutes. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [agent-wwi-git.jsonl#L10](../../exports/discovery/agent-wwi-git.jsonl#L10).
Resolved: schedules → agent-wwi:etl_job:wwi%20-%20file%20ingestion. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI - Every 20 Minutes 0500-2200

ID: agent-wwi:schedule:wwi%20-%20every%2020%20minutes%200500-2200. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [agent-wwi-git.jsonl#L6](../../exports/discovery/agent-wwi-git.jsonl#L6).
Resolved: schedules → agent-wwi:etl_job:wwi%20-%20intraday%20inventory%20refresh. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI - Every 30 Minutes

ID: agent-wwi:schedule:wwi%20-%20every%2030%20minutes. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [agent-wwi-git.jsonl#L24](../../exports/discovery/agent-wwi-git.jsonl#L24).
Resolved: schedules → agent-wwi:etl_job:wwi%20-%20etl%20health%20check. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI - Every 4 Hours 0010

ID: agent-wwi:schedule:wwi%20-%20every%204%20hours%200010. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [agent-wwi-git.jsonl#L20](../../exports/discovery/agent-wwi-git.jsonl#L20).
Resolved: schedules → agent-wwi:etl_job:wwi%20-%20reject%20reprocessing. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI - Hourly 0500-2300

ID: agent-wwi:schedule:wwi%20-%20hourly%200500-2300. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [agent-wwi-git.jsonl#L4](../../exports/discovery/agent-wwi-git.jsonl#L4).
Resolved: schedules → agent-wwi:etl_job:wwi%20-%20hourly%20incremental. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI - Monthly Day1 0500

ID: agent-wwi:schedule:wwi%20-%20monthly%20day1%200500. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [agent-wwi-git.jsonl#L18](../../exports/discovery/agent-wwi-git.jsonl#L18).
Resolved: schedules → agent-wwi:etl_job:wwi%20-%20finance%20close. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI - Nightly 0015

ID: agent-wwi:schedule:wwi%20-%20nightly%200015. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [agent-wwi-git.jsonl#L8](../../exports/discovery/agent-wwi-git.jsonl#L8).
Resolved: schedules → agent-wwi:etl_job:wwi%20-%20customer%20master%20sync. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI - Nightly 0130

ID: agent-wwi:schedule:wwi%20-%20nightly%200130. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [agent-wwi-git.jsonl#L2](../../exports/discovery/agent-wwi-git.jsonl#L2).
Resolved: schedules → agent-wwi:etl_job:wwi%20-%20daily%20etl. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI - Nightly 0400 Calendar Gated

ID: agent-wwi:schedule:wwi%20-%20nightly%200400%20calendar%20gated. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [agent-wwi-git.jsonl#L16](../../exports/discovery/agent-wwi-git.jsonl#L16).
Resolved: schedules → agent-wwi:etl_job:wwi%20-%20month%20end. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI - Weekly Saturday 2200

ID: agent-wwi:schedule:wwi%20-%20weekly%20saturday%202200. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [agent-wwi-git.jsonl#L14](../../exports/discovery/agent-wwi-git.jsonl#L14).
Resolved: schedules → agent-wwi:etl_job:wwi%20-%20weekly%20maintenance. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI - Weekly Sunday 0300

ID: agent-wwi:schedule:wwi%20-%20weekly%20sunday%200300. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [agent-wwi-git.jsonl#L12](../../exports/discovery/agent-wwi-git.jsonl#L12).
Resolved: schedules → agent-wwi:etl_job:wwi%20-%20weekly%20reference%20refresh. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.

## WWI - Weekly Sunday 0500

ID: agent-wwi:schedule:wwi%20-%20weekly%20sunday%200500. Depth: inventory. Fixture presence: None; drift: unknown.
Disposition: Undecided — Not confirmed deployed within comparable scope, or no authorized definition; no release/retirement. Target: none.
Evidence: [agent-wwi-git.jsonl#L22](../../exports/discovery/agent-wwi-git.jsonl#L22).
Resolved: schedules → agent-wwi:etl_job:wwi%20-%20control%20history%20purge. Unresolved: 0 (see [edge register](../../inventory/lineage.json) for complete IDs, refs, and confidence).
Packages: not scheduled. Questions: Q-005, Q-008.
