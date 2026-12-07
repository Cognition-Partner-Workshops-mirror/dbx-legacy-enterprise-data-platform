-- 03_export_grants.sql
-- Read-only DBA production pack script: database role grants on user objects (role labels only; no PII / no credentials)
-- Run separately in WideWorldImporters, WideWorldImportersDW, WideWorldImportersStaging.

SET NOCOUNT ON;

SELECT
    DB_NAME() AS database_name,
    dp.class_desc,
    OBJECT_SCHEMA_NAME(dp.major_id) AS object_schema,
    OBJECT_NAME(dp.major_id) AS object_name,
    dp.minor_id,
    pr.name AS database_role,
    dp.permission_name,
    dp.state_desc
FROM sys.database_permissions AS dp
JOIN sys.database_principals AS pr ON pr.principal_id = dp.grantee_principal_id
LEFT JOIN sys.objects AS o ON o.object_id = dp.major_id
WHERE pr.type = 'R'
  AND dp.class = 1
  AND (o.is_ms_shipped = 0 OR o.object_id IS NULL)
ORDER BY object_schema, object_name, dp.minor_id, database_role, dp.permission_name;
