"""Run scoped DBA metadata SQL and write review-only CSVs plus a draft manifest."""
import argparse
import csv
import hashlib
import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path

import pyodbc

ROOT = Path(__file__).resolve().parent
CATALOG = ("environment", "objects", "row-estimates", "indexes", "governance",
           "query-store-coverage", "query-store-statements", "query-store-procedures")
AGENT = ("jobs", "history")


def utc():
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def export(mode, database, system, script, names, connection_string, out, settings=()):
    captured = utc()
    payloads = []
    # ODBC attributes are braced and closing braces doubled, including database aliases.
    quoted_database = "{" + database.replace("}", "}}") + "}"
    connection = pyodbc.connect(connection_string.rstrip(";") + ";DATABASE=" + quoted_database,
                                autocommit=True, timeout=15)
    try:
        connection.timeout = 120
        cur = connection.cursor()
        db, version = cur.execute("SELECT DB_NAME(), CONVERT(varchar(32), SERVERPROPERTY('ProductVersion'))").fetchone()
        if db != database:
            raise ValueError(f"The connection did not select the expected database: {database}")
        for key, value in settings:
            cur.execute("EXEC sys.sp_set_session_context @key=?, @value=?", key, value)
        cur.execute((ROOT / script).read_text(encoding="utf-8"))
        for suffix in names:
            if cur.description is None:
                raise ValueError(f"Missing expected result: {suffix}")
            columns = [d[0] for d in cur.description]
            filename = f"{system}-{suffix}.csv"
            path = out / filename
            rows = 0
            with path.open("x", encoding="utf-8", newline="") as stream:
                writer = csv.writer(stream)
                writer.writerow(columns)
                for row in cur:
                    writer.writerow(row)
                    rows += 1
            digest = hashlib.sha256()
            with path.open("rb") as stream:
                for block in iter(lambda: stream.read(1024 * 1024), b""):
                    digest.update(block)
            sha256 = digest.hexdigest()
            payloads.append(dict(file_name=filename, system_id=system, environment=mode, artifact_kind=suffix,
                                 capture_at_utc=captured, complete=None, coverage_start_utc=None, coverage_end_utc=None,
                                 scope_description=f"Database {database}; DBA review required",
                                 exclusions_or_missing_reason=None, rows=rows, sha256=sha256, source_version=version,
                                 normalization_version=None, digest_comparability=(
                                     "SQL Server HASHBYTES SHA2_256 of stored sys.sql_modules.definition, UTF-16"
                                     if suffix == "objects" else None),
                                 collector_role="customer DBA" if mode == "production" else "non-prod dry run",
                                 evidence_class="observed_production" if mode == "production" else "nonprod_dry_run"))
            has_next = cur.nextset()
        if has_next:
            raise ValueError(f"Unexpected extra result for {system}")
    finally:
        connection.close()
    return payloads


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--environment", required=True, choices=("production", "nonprod"))
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--database", required=True, action="append", metavar="SYSTEM=DATABASE")
    agent = parser.add_mutually_exclusive_group(required=True)
    agent.add_argument("--agent-timezone", metavar="WINDOWS_ZONE")
    agent.add_argument("--skip-agent", action="store_true")
    parser.add_argument("--agent-job-pattern", default="WWI - %", metavar="SQL_LIKE_PATTERN")
    args = parser.parse_args()
    connection_string = os.environ.get("E1_ODBC_CONNECT")
    if not connection_string:
        parser.error("Configure E1_ODBC_CONNECT in the DBA session; omit DATABASE/Initial Catalog.")
    selected = {}
    for spec in args.database:
        system, sep, db = spec.partition("=")
        if not sep or not re.fullmatch(r"sql-wwi-[a-z0-9][a-z0-9_-]*", system) or not db.strip():
            parser.error("Expected sql-wwi-<logical-id>=<approved database>.")
        if system in selected or db.casefold() in (v.casefold() for v in selected.values()):
            parser.error("Duplicate logical ID or database")
        selected[system] = db
    args.output_dir.mkdir(mode=0o700)
    files = []
    for system, db in selected.items():
        files.extend(export(args.environment, db, system, "sqlserver-catalog.sql", CATALOG, connection_string,
                            args.output_dir, [("e1_expected_database", db)]))
    if args.agent_timezone:
        files.extend(export(args.environment, "msdb", "agent-wwi", "sqlserver-agent.sql", AGENT, connection_string,
                            args.output_dir, [("e1_agent_timezone", args.agent_timezone),
                                              ("e1_job_pattern", args.agent_job_pattern)]))
    elif args.skip_agent:
        for artifact in AGENT:
            files.append(dict(file_name=f"agent-wwi-{artifact}.csv", system_id="agent-wwi",
                              environment=args.environment, artifact_kind=artifact, rows=None, sha256=None,
                              complete=False, exclusions_or_missing_reason="Agent capture skipped; DBA to specify why"))
    manifest = dict(version="e1-prod-pack@2", run_id="e1-wwi-pass1", environment=args.environment,
                    digest_algorithm="SHA-256", generated_at_utc=utc(),
                    collector_role="customer DBA" if args.environment == "production" else "non-prod dry run",
                    owner_attestation=dict(attested_by_role=None, scope_description=None, visibility_limitations=None,
                                           object_scope_complete=None, coverage_limitations=None),
                    files=files)
    (args.output_dir / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    for f in files:
        print(f"{f['file_name']}: {f['rows'] if f['rows'] is not None else 'not collected'}")
    print(f"Draft manifest written: {len(files)} file records; DBA review and attestation required.")


if __name__ == "__main__":
    main()
