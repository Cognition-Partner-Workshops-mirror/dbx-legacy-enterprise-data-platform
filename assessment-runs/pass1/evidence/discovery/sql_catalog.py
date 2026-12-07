"""Export non-production SQL Server metadata through the approved reader."""
import json
import os
import sys
from pathlib import Path

import pyodbc

DATABASES = {
    "sql-wwi-oltp": ("WideWorldImporters", "Returns.usp_AuthorizeReturn"),
    "sql-wwi-dw": ("WideWorldImportersDW", "etl.usp_StartBatch"),
    "sql-wwi-staging": ("WideWorldImportersStaging", "stg.vw_OrderLineReadyForFact"),
}
QUERIES = {
    "objects": """
SELECT s.name AS schema_name,o.name AS name,o.type AS type,o.type_desc AS type_description,
 CASE WHEN p.type='R' THEN p.name END AS owning_role,
 CONVERT(char(64),HASHBYTES('SHA2_256',m.definition),2) AS module_sha256
FROM sys.objects o JOIN sys.schemas s ON o.schema_id=s.schema_id
LEFT JOIN sys.sql_modules m ON o.object_id=m.object_id
LEFT JOIN sys.database_principals p ON COALESCE(o.principal_id,s.principal_id)=p.principal_id
WHERE o.is_ms_shipped=0 AND o.type IN ('U','V','P','PC','FN','IF','TF','FS','FT','SN','SO','ET','TR')
ORDER BY s.name,o.name,o.type;
""",
    "columns": """
SELECT s.name AS schema_name,o.name AS name,c.name AS column_name,c.column_id AS ordinal,
 t.name AS data_type,c.max_length,c.precision,c.scale,c.is_nullable,c.is_identity,c.is_computed
FROM sys.columns c JOIN sys.objects o ON c.object_id=o.object_id
JOIN sys.schemas s ON s.schema_id=o.schema_id JOIN sys.types t ON t.user_type_id=c.user_type_id
WHERE o.is_ms_shipped=0 AND o.type IN ('U','V','ET','IF','TF','FT') ORDER BY s.name,o.name,c.column_id;
""",
    "indexes": """
SELECT s.name AS schema_name,o.name AS name,i.name AS index_name,i.type_desc,i.is_primary_key,i.is_unique,
 c.name AS column_name,ic.key_ordinal,ic.is_included_column
FROM sys.indexes i JOIN sys.objects o ON o.object_id=i.object_id JOIN sys.schemas s ON s.schema_id=o.schema_id
JOIN sys.index_columns ic ON i.object_id=ic.object_id AND i.index_id=ic.index_id
JOIN sys.columns c ON c.object_id=ic.object_id AND c.column_id=ic.column_id
WHERE o.is_ms_shipped=0 AND o.type='U' AND i.is_hypothetical=0
ORDER BY s.name,o.name,i.name,ic.index_column_id;
""",
    "constraints": """
SELECT s.name AS schema_name,o.name AS name,k.name AS constraint_name,k.type AS type
FROM sys.objects k JOIN sys.objects o ON k.parent_object_id=o.object_id
JOIN sys.schemas s ON s.schema_id=o.schema_id
WHERE o.is_ms_shipped=0 AND k.type IN ('PK','UQ','C','D','F')
ORDER BY s.name,o.name,k.type,k.name;
""",
    "foreign_keys": """
SELECT s.name AS schema_name,o.name AS name,f.name AS constraint_name,pc.name AS column_name,
 rs.name AS referenced_schema,ro.name AS referenced_name,rc.name AS referenced_column,f.is_disabled
FROM sys.foreign_key_columns fc JOIN sys.foreign_keys f ON f.object_id=fc.constraint_object_id
JOIN sys.objects o ON o.object_id=fc.parent_object_id JOIN sys.schemas s ON s.schema_id=o.schema_id
JOIN sys.columns pc ON pc.object_id=fc.parent_object_id AND pc.column_id=fc.parent_column_id
JOIN sys.objects ro ON ro.object_id=fc.referenced_object_id JOIN sys.schemas rs ON rs.schema_id=ro.schema_id
JOIN sys.columns rc ON rc.object_id=fc.referenced_object_id AND rc.column_id=fc.referenced_column_id
WHERE o.is_ms_shipped=0 ORDER BY s.name,o.name,f.name,fc.constraint_column_id;
""",
    "row_estimates": """
SELECT s.name AS schema_name,o.name AS name,SUM(CAST(p.rows AS bigint)) AS estimated_rows,COUNT(*) AS partition_count
FROM sys.partitions p JOIN sys.objects o ON o.object_id=p.object_id
JOIN sys.schemas s ON s.schema_id=o.schema_id
WHERE o.is_ms_shipped=0 AND o.type='U' AND p.index_id IN (0,1)
GROUP BY s.name,o.name ORDER BY s.name,o.name;
""",
    "role_grants": """
SELECT p.name AS role_name,g.class_desc,g.permission_name,g.state_desc,
 CASE WHEN g.class=1 THEN OBJECT_SCHEMA_NAME(g.major_id)
      WHEN g.class=3 THEN SCHEMA_NAME(g.major_id) END AS schema_name,
 CASE WHEN g.class=1 THEN OBJECT_NAME(g.major_id) END AS name,g.minor_id
FROM sys.database_permissions g JOIN sys.database_principals p ON p.principal_id=g.grantee_principal_id
WHERE p.type='R' AND g.class IN (0,1,3)
ORDER BY p.name,g.class,g.major_id,g.minor_id,g.permission_name;
""",
    "targeted_dependencies": """
SELECT DISTINCT referenced_database_name,referenced_schema_name,referenced_entity_name,
 referenced_minor_name,is_caller_dependent
FROM sys.dm_sql_referenced_entities(?, 'OBJECT')
ORDER BY referenced_database_name,referenced_schema_name,referenced_entity_name,referenced_minor_name;
""",
}

out = Path(sys.argv[1])
out.mkdir(exist_ok=True, parents=True)
secret = os.environ["E1_READER_PASSWORD"]
for system, (database, anchor) in DATABASES.items():
    options = (
        "DRIVER={ODBC Driver 18 for SQL Server};SERVER=127.0.0.1,14331;"
        f"DATABASE={database};UID=e1_metadata_reader;"
        f"PWD={{{secret.replace('}', '}}')}}};Encrypt=yes;TrustServerCertificate=yes"
    )
    try:
        with pyodbc.connect(options, autocommit=True, timeout=5) as conn:
            cursor = conn.cursor()
            assert tuple(cursor.execute("SELECT ORIGINAL_LOGIN(),DB_NAME()").fetchone()) == ("e1_metadata_reader", database)
            for kind, query in QUERIES.items():
                cursor.execute(query, anchor) if kind == "targeted_dependencies" else cursor.execute(query)
                fields = [c[0] for c in cursor.description]
                rows = [dict(zip(fields, row)) for row in cursor.fetchall()]
                if kind == "targeted_dependencies":
                    for row in rows:
                        row["anchor"] = anchor
                data = "".join(json.dumps(row, sort_keys=True, ensure_ascii=False) + "\n" for row in rows)
                (out / f"{system}-{kind}.jsonl").write_text(data, encoding="utf-8")
                print(f"{system} {kind}: {len(rows)}")
    except pyodbc.Error as exc:
        state = str(exc.args[0])
        if not (len(state) == 5 and state.isalnum()):
            state = "unknown"
        raise SystemExit(f"{system}: SQLSTATE {state}; catalog export stopped") from None
