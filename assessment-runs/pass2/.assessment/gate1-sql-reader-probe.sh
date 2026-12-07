#!/usr/bin/env bash
set -euo pipefail
: "${E1_READER_PASSWORD:?run in the private non-prod reader shell}"

reader() {
    SQLCMDPASSWORD="$E1_READER_PASSWORD" docker exec -e SQLCMDPASSWORD \
        e1-wwi-nonprod /opt/mssql-tools18/bin/sqlcmd -S localhost \
        -U e1_metadata_reader -C -b -W -s '|' -d "$1" -Q "SET NOCOUNT ON; $2"
}

date -u +%Y-%m-%dT%H:%M:%SZ
for spec in 'WideWorldImporters|Integration.GetOrderUpdates|P|Sales.Orders' \
    'WideWorldImportersDW|Report.vw_DailySalesTrend|V|Fact.Sale' \
    'WideWorldImportersStaging|stg.ufn_CleanString|FN|'; do
    IFS='|' read -r db object kind sample <<< "$spec"
    reader "$db" "
        IF ORIGINAL_LOGIN() <> 'e1_metadata_reader' OR DB_NAME() <> '$db'
            THROW 50000, 'Unexpected reader identity or database', 1;
        IF OBJECT_DEFINITION(OBJECT_ID(N'$object', N'$kind')) IS NULL
            THROW 50001, 'Expected anchor definition not visible', 1;
        SELECT DB_NAME() AS db, ORIGINAL_LOGIN() AS [login],
            CONVERT(varchar(30), SERVERPROPERTY('ProductVersion')) AS product_version,
            HAS_PERMS_BY_NAME(DB_NAME(), 'DATABASE', 'VIEW DEFINITION') AS metadata;
        SELECT OBJECT_SCHEMA_NAME(object_id) AS [schema], name, type,
            CONVERT(varchar(64), HASHBYTES('SHA2_256', OBJECT_DEFINITION(object_id)), 2) AS definition_sha256
        FROM sys.objects WHERE object_id = OBJECT_ID(N'$object', N'$kind');"
    if deps="$(reader "$db" "SELECT COUNT_BIG(*) AS anchor_dependency_rows
        FROM sys.sql_expression_dependencies WHERE referencing_id = OBJECT_ID(N'$object');" 2>&1)"; then
        printf '%s\n' "$deps"
    else
        printf '%s\n' "$deps" >&2
        [[ "$deps" == *"permission was denied"* ]] || exit 1
        reader "$db" "SELECT COUNT_BIG(*) AS narrow_dependency_rows
            FROM sys.dm_sql_referenced_entities(N'$object', N'OBJECT');"
    fi
    if [[ -n "$sample" ]]; then
        reader "$db" "SELECT TOP (0) 1 AS compiled FROM $sample;
            SELECT COUNT_BIG(*) AS visible_constraints FROM sys.objects
            WHERE parent_object_id = OBJECT_ID(N'$sample') AND type IN ('PK','F','UQ','C','D');"
    fi
done
date -u +%Y-%m-%dT%H:%M:%SZ
