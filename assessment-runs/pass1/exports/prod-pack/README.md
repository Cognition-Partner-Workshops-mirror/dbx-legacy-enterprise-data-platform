# E1 DBA production metadata pack — formal request

Run `e1-wwi-pass1`; Gate 2 approved plan `66318ec` at `2026-12-07T05:02Z`. Execute after receiving this formal request in the parent session. The customer DBA runs and reviews in their own approved production environment. Do not send production credentials or give the assessor a live connection. Please return reviewed attachments by day 5 after Gate 2, **2026-12-12T05:02Z**; if delayed or incomplete, notify us and send the available safe subset. Missing evidence stays provisional.

## Run in the approved DBA environment

From this directory, use Python 3.10+, `pyodbc`, and Microsoft ODBC Driver 18. Set `E1_ODBC_CONNECT` in the private DBA process environment to the approved connection string **without a DATABASE or Initial Catalog attribute**, using encrypted transport with server certificate verification and your approved authentication. Do not paste the connection string into chat, a file, or a command that will be logged. Confirm the endpoint in your DBA environment: `--environment production` labels the output but cannot verify which server you chose.

```sh
python collect.py --environment production --output-dir ./e1-prod-pack \
  --database sql-wwi-oltp=WideWorldImporters \
  --database sql-wwi-dw=WideWorldImportersDW \
  --database sql-wwi-staging=WideWorldImportersStaging \
  --agent-timezone '<confirmed SQL Agent Windows time-zone name>' \
  --agent-job-pattern 'WWI - %'
```

Use a fresh output directory on approved DBA storage and restrict access. Substitute actual database names, add a separate `--database sql-wwi-custom-<alias>=<database>` for each additional approved custom database, and record the alias mapping. Confirm that the job pattern covers the approved deployed jobs; use the reviewed pattern if different. If Agent is unavailable, use `--skip-agent` instead of `--agent-timezone` and attest why. Do not connect to Oracle.

The collector runs `sqlserver-catalog.sql` in each selected database and `sqlserver-agent.sql` in `msdb`; only per-connection session settings and metadata SELECTs, no persisted writes, starts, or configuration changes. Use DBA-approved permissions sufficient to see the in-scope objects and definitions, partition stats, role grants, Query Store views, and Agent jobs/history. Do not enable Query Store or broaden grants in response to a gap. If a batch fails, don't transmit partial output as complete: collect the unaffected databases separately with fresh directories, or run and export only permitted result sets in the DBA client with the same session context names and reviewed scope; merge the reviewed manifest entries and attest omissions. No source rows or error logs should leave production.

## Capture files

Each selected database produces eight UTF-8 CSVs, prefixed by its logical ID (e.g. `sql-wwi-oltp-objects.csv`). The collector uses real CSV quoting and empty cells for nulls. The headers are defined by SQL result aliases.

| Output suffix | Expected columns / basis |
| --- | --- |
| environment.csv | database_name, product_version, compatibility_level, capture_utc, query_store_enabled; confirm environment separately in manifest |
| objects.csv | schema_name, name, type, type_description, module_sha256; full visible user object set for the listed SQL kinds |
| row-estimates.csv | schema_name, name, estimated_rows, reserved_bytes, partition_count; catalog allocation only, no sampled values or histograms |
| indexes.csv | schema_name, name, index_name, type_desc, is_primary_key, is_unique, column_name, key_ordinal, partition_ordinal; no indexed values |
| governance.csv | role_name, class_desc, permission_name, state_desc, schema_name, name, minor_id; approved role labels only |
| query-store-coverage.csv | actual_state_desc, query_capture_mode_desc, stale_query_threshold_days, interval_length_minutes, first_interval_utc, last_interval_utc; observation aid, not coverage proof |
| query-store-statements.csv | query_id, module_schema, module_name, interval_start_utc, interval_end_utc, execution_type_desc, executions, total_duration_ms; instance-local Query Store IDs, not stable template IDs |
| query-store-procedures.csv | module_schema, module_name, interval_start_utc, interval_end_utc, execution_type_desc, observed_statement_queries, statement_executions, total_statement_duration_ms; procedure-associated statement totals, **not** procedure invocation counts |

The Query Store queries include only fully closed intervals within the trailing 90 days. First/last intervals, short retention and successful execution of the collector do not imply continuous capture. Annotate material capture gaps, inclusion policy and usable UTC coverage in the manifest. Query Store does not itself provide reliable user/client attribution or normalized text in this collector; never infer missing attribution. The collector never selects raw Query Store text or plans.

Object identity joins use logical system + canonical kind and case-folded database schema and object name (original names retained). Report naming aliases, case-sensitive collisions and denied catalog visibility. SQL module SHA-256 hashes use SQL Server's stored UTF-16 module definition exactly as held (whitespace included). Compare only against the same SQL Server expression/representation used by the non-prod catalog exporter; missing module bytes, table DDL or differing serialization stay unknown. Do not fill null module hashes. If independently able to reproduce the same sanitized format on both sides, add comparable canonical digest rows or approved sanitized DDL for tables and other missing definition kinds; this is optional and not a deployment-count substitute.

Agent produces `agent-wwi-jobs.csv` (job_name, job_id, enabled, schedule_name, freq_type, freq_interval, freq_subday_type, freq_subday_interval, freq_relative_interval, freq_recurrence_factor, active_start_date, active_start_time, source_timezone) and `agent-wwi-history.csv` (job_name, job_id, window_start_utc, window_end_utc, runs, failures, last_run_utc, total_duration_seconds). History counts retained job-level terminal summaries (success, failure and cancellation); failures count the failed status only. UTC conversion uses the supplied source timezone. Attest retention and visibility and note any DST ambiguity, clock/zone changes, or incomplete history; a missing row is not a zero.

## Human-owned exports which have no implemented collector here

- **Observed** normalized templates: if safe normalization is available, send `<system>-normalized-usage-observed.csv`, with `system_id,template_digest,normalized_template,principal_hash,client_label,interval_start_utc,interval_end_utc,executions,total_duration_ms`. Normalize **inside production**: replace literals and parameter values with placeholders, strip comments and personal IDs, and hash the normalized structural representation using a declared normalization version. Keep attribution columns empty when unavailable; do not invent them. Attest the real short capture with actual UTC bounds; do not extrapolate it. If only text-free Query Store statistics are available, manifest the missing template file and why.
- **Synthetic evaluation fixture**: return `<system>-normalized-usage-synthetic.csv` separately using the same normalized schema, or list any unavailable logical system. Set manifest `evidence_class: "synthetic_fixture"` and `environment: "synthetic"`, include coverage dates and generation method, and do not combine with observed files. This can exercise evaluation tooling only; it cannot establish observed 90-day usage, ranking, zero use, or retirement eligibility.
- **Unavailable per Q-003**: SSIS catalog run history and Power BI usage. Add missing entries for `ssis-wwi-stock-run-history.csv`, `ssis-wwi-custom-run-history.csv` and `pbi-wwi-usage.csv` with null row counts and digests. Do not substitute source definitions or zeroes. Supply deployment-only metadata if it exists and is safe; otherwise mark the gap separately.
- SQL Agent any required schedules/job definitions beyond the prefix or additional history: same identity fields; metadata only, reviewed structural step type and target aliases, no command strings or errors.
- SSAS canonical deployed cube/data-source metadata and Power BI deployed report/semantic-model metadata, refresh and usage (if such services exist): logical ID/name, object kind, sanitized dependencies/connection alias, comparable digest where possible, refresh cadence/timezone, usage window/counts. No cubes/caches, PBIX files, data rows, personal names or query literals. If no live service/report metadata exists, attest absent or operationally unavailable separately; don't supply a fabricated complete zero.
- Grant classes not covered by SQL catalog recipe: reviewed database/schema/object role permissions not obtained by the scoped collector, as actual owner-authorized role labels; no user/principal identifiers.

## Transfer and acceptance

Review the generated `manifest.json` against `manifest-template.json`. Add every manual or missing export and fill the owner attestation and per-file scope, visibility, coverage, collector, source version, normalization and limitations. Use `evidence_class: "observed_production"` for real prod extracts only and `"synthetic_fixture"` for the fixture. Keep SHA-256 of exact bytes and verified row count for delivered files; recompute both after redaction, and use null for missing files. Attest deployment completeness independently from workload coverage. Missing or shortened coverage is **unknown**, not zero.

Before sending, review for credentials, host connection details, personal identifiers, raw SQL/literals, source rows, PBIX/cube caches, job commands and error payloads. Return only the completed `manifest.json` and DBA-reviewed CSV/JSON files as attachments in the parent session. Do not send links to live systems. The assessor will verify digests, schema and coverage, quarantine unexpected files, and will not execute supplied files.
