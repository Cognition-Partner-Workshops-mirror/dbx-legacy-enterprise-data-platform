import os
import sys

import pyodbc


CHECKS = {
    "sql-wwi-oltp": ("WideWorldImporters", "Sales.Orders", "Returns.usp_AuthorizeReturn", True),
    "sql-wwi-dw": ("WideWorldImportersDW", "Fact.Sale", "etl.usp_StartBatch", True),
    "sql-wwi-staging": (
        "WideWorldImportersStaging",
        "stg.vw_OrderLineReadyForFact",
        "stg.vw_OrderLineReadyForFact",
        False,
    ),
}

password = os.environ["E1_READER_PASSWORD"]
requested = set(sys.argv[1:])
for system, (database, anchor, module, sample) in CHECKS.items():
    operations = {
        operation
        for operation in ("identity", "listing", "definition", "constraints", "dependencies", "sample")
        if not requested or system in requested or f"{system}:{operation}" in requested
    }
    if not operations:
        continue
    options = (
        "DRIVER={ODBC Driver 18 for SQL Server};SERVER=127.0.0.1,14331;"
        f"DATABASE={database};UID=e1_metadata_reader;"
        f"PWD={{{password.replace('}', '}}')}}};Encrypt=yes;TrustServerCertificate=yes"
    )
    try:
        with pyodbc.connect(options, autocommit=True, timeout=5) as conn:
            cursor = conn.cursor()
            identity = cursor.execute(
                "SELECT ORIGINAL_LOGIN(), DB_NAME(), CONVERT(varchar(32), SERVERPROPERTY('ProductVersion')),"
                " HAS_PERMS_BY_NAME(DB_NAME(), 'DATABASE', 'VIEW DEFINITION')"
            ).fetchone()
            if tuple(identity[:2]) != ("e1_metadata_reader", database):
                raise SystemExit(f"{system}: unexpected identity or database; stopping probes")
            if "identity" in operations:
                print(f"{system}: principal={identity[0]} database={identity[1]} version={identity[2]} view_definition={identity[3]}")
            if "listing" in operations:
                found = cursor.execute(
                    "SELECT COUNT(*) FROM sys.objects WHERE object_id = OBJECT_ID(?)", anchor
                ).fetchval()
                print(f"{system}: anchor={anchor} visible={found}")
            if "definition" in operations:
                definition = cursor.execute(
                    "SELECT CONVERT(int, CASE WHEN OBJECT_DEFINITION(OBJECT_ID(?)) IS NOT NULL"
                    " THEN 1 ELSE 0 END)", module
                ).fetchval()
                print(f"{system}: module={module} definition={definition}")
            if sample and "constraints" in operations:
                relations = cursor.execute(
                    "SELECT COUNT(*) FROM sys.foreign_keys WHERE parent_object_id = OBJECT_ID(?)",
                    anchor,
                ).fetchval()
                print(f"{system}: anchor={anchor} foreign_keys={relations}")
            if "dependencies" in operations:
                try:
                    relations = cursor.execute(
                        "SELECT COUNT(*) FROM sys.sql_expression_dependencies"
                        " WHERE referencing_id = OBJECT_ID(?)",
                        module,
                    ).fetchval()
                except pyodbc.Error as error:
                    if "(229)" not in str(error) or "sql_expression_dependencies" not in str(error):
                        raise
                    print(f"{system}: sys.sql_expression_dependencies SELECT denied (229)")
                    relations = cursor.execute(
                        "SELECT COUNT(*) FROM sys.dm_sql_referenced_entities(?, 'OBJECT')",
                        module,
                    ).fetchval()
                    print(f"{system}: module={module} targeted dependency rows={relations}")
                else:
                    print(f"{system}: module={module} catalog dependency rows={relations}")
            if sample and "sample" in operations:
                acl = cursor.execute(
                    "SELECT HAS_PERMS_BY_NAME(?, 'OBJECT', 'SELECT'),"
                    " HAS_PERMS_BY_NAME(?, 'OBJECT', 'UPDATE'),"
                    " HAS_PERMS_BY_NAME(DB_NAME(), 'DATABASE', 'CREATE TABLE')",
                    anchor, anchor,
                ).fetchone()
                # The identifiers come only from the fixed anchor map above.
                row = cursor.execute(f"SELECT TOP (0) 1 FROM {anchor}").fetchone()
                print(f"{system}: sample_select={acl[0]} sample_update={acl[1]} create_table={acl[2]} no_row_probe={row is None}")
    except pyodbc.Error as error:
        # Do not print connection strings or unrestricted driver diagnostics.
        state = str(error.args[0])
        if len(state) != 5 or not state.isalnum():
            state = "unknown"
        raise SystemExit(f"{system}: ODBC SQLSTATE {state}; stopping probes") from None
