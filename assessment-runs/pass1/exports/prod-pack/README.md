# E1 DBA production metadata pack — review draft, do not execute yet

Run e1-wwi-pass1. These recipes are **proposed at Gate 2**, not a collection request. After exact-plan approval, wait for a separate request in the parent session before executing. The customer DBA runs and reviews in their own approved production environment. The assessor uses no production connection or credentials.

## Capture scope and files

Run `sqlserver-catalog.sql` independently in the three owner-confirmed in-scope SQL Server databases, mapping to `sql-wwi-oltp`, `sql-wwi-dw`, and `sql-wwi-staging`. Do not connect to Oracle, and do not export sample or production rows. Explain scope alias or SQL Server version differences in the manifest. Each result set becomes one UTF-8 CSV with its exact header, prefixed by the logical system. CSV separators/quotes follow RFC 4180; use empty fields for nulls, not literal or invented zeros.

| Output suffix | Expected columns / basis |
| --- | --- |
| environment.csv | database_name, product_version, compatibility_level, capture_utc, query_store_enabled; confirm environment separately in manifest |
| objects.csv | schema_name, name, type, type_description, module_sha256; full visible user object set for the listed SQL kinds |
| row-estimates.csv | schema_name, name, estimated_rows, reserved_bytes, partition_count; catalog allocation only, no sampled values or histograms |
| indexes.csv | schema_name, name, index_name, type_desc, is_primary_key, is_unique, column_name, key_ordinal, partition_ordinal; no indexed values |
| governance.csv | role_name, class_desc, permission_name, state_desc, schema_name, name, minor_id; approved role labels only |
| query-store-coverage.csv | actual_state_desc, query_capture_mode_desc, stale_query_threshold_days, interval_length_minutes, first_interval_utc, last_interval_utc; observation aid, not coverage proof |

Object identity joins use logical system + canonical kind and case-folded database schema and object name (original names retained). Report naming aliases, case-sensitive collisions and denied catalog visibility. SQL module SHA-256 hashes use SQL Server's stored UTF-16 module definition exactly as held (whitespace included). Compare only against the same SQL Server expression/representation used by the non-prod catalog exporter; missing module bytes, table DDL or differing serialization stay unknown. Do not fill null module hashes. If independently able to reproduce the same sanitized format on both sides, add comparable canonical digest rows or approved sanitized DDL for tables and other missing definition kinds; this is optional and not a deployment-count substitute.

Run `sqlserver-agent.sql` only in the owner-approved `msdb` if a production scheduler exists. Set the documented Windows timezone and attest scoping of names matching `WWI - %`; if the approved Job set differs, review a revised recipe first. Separate results: `agent-wwi-jobs.csv` (job_name, job_id, enabled, schedule_name, freq_type, freq_interval, freq_subday_type, freq_subday_interval, freq_relative_interval, freq_recurrence_factor, active_start_date, active_start_time, source_timezone) and `agent-wwi-history.csv` (job_name, job_id, window_start_utc, window_end_utc, runs, failures, last_run_utc, total_duration_seconds). Observed collected history is not a complete workload window unless the owner attests retention, visibility, UTC mapping and run completion semantics.

## Human-owned exports which have no implemented collector here

- SQL normalized query history, one file per in-scope SQL system: `system_id,template_digest,normalized_template,principal_hash,client_label,interval_start_utc,interval_end_utc,executions,total_duration_ms`, covering the prior 90 UTC days with actual coverage/retention. Normalize **inside production** with a reviewed tool/custodian: replace literals and parameter values with placeholders or irreversibly pseudonymize; stable digest over a declared normalization version and structural representation. Strip comments/free text and personal IDs; use only approved stable client labels and principal hashes. Query Store coverage report alone is not workload evidence. If source cannot support attribution/window, attest gaps rather than fabricate counts.
- SSIS deployed package list and run history (if a deployment exists): project/package names, package digest and digest format if comparable, allowlisted data-source aliases, start/end UTC, runs/failures, duration aggregates, and coverage. No raw package parameter values, connection strings, error payloads, command lines or executable binaries. Pinned Git cannot prove deployment.
- SQL Agent any required schedules/job definitions beyond the prefix or additional history: same identity fields; metadata only, reviewed structural step type and target aliases, no command strings or errors.
- SSAS canonical deployed cube/data-source metadata and Power BI deployed report/semantic-model metadata, refresh and usage (if such services exist): logical ID/name, object kind, sanitized dependencies/connection alias, comparable digest where possible, refresh cadence/timezone, usage window/counts. No cubes/caches, PBIX files, data rows, personal names or query literals. If no live service/report metadata exists, attest absent or operationally unavailable separately; don't supply a fabricated complete zero.
- Grant classes not covered by SQL catalog recipe: reviewed database/schema/object role permissions not obtained by the scoped collector, as actual owner-authorized role labels; no user/principal identifiers.

## Transfer and acceptance

Use `manifest-template.json` as a template only. List every expected delivered or missing file; each delivered file has filename, logical system, environment, capture timestamp UTC, source version, collector role, normalization version, digest comparability, SHA-256 of exact bytes and verified row count. Attest the intended scope, comparable object-kind set, visibility and completeness separately from query or job history coverage. For a missing file, describe omission and retention/permissions, with count and hash null. Production denominator and workload coverage are independent. Missing or shortened coverage is **unknown**, not zero.

After the separate request, return DBA-reviewed CSV, JSON and manifest as attachments in the parent session, no links to live systems. The assessor will quarantine unexpected files, verify content and hashes before accepting, and will not execute supplied files. No production pack has been requested or received.
