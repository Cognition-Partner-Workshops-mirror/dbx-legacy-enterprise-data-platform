/* DBA only, after Gate 2. Connect to each of the three approved databases.
   Replace an exceptional actual name in the guard only after confirming its
   logical system with the owner. Export each numbered result set separately.
   Does not read application rows, emit module bodies or grant permissions. */
SET NOCOUNT ON;
IF DB_NAME() NOT IN (N'WideWorldImporters', N'WideWorldImportersDW',
                     N'WideWorldImportersStaging', N'WideWorldImporters_Staging')
    THROW 50000, 'Not an approved WWI catalog; stop and confirm the alias.', 1;

-- 1: deployed_objects.csv. Module digest is SHA-256 of SQL Server nvarchar bytes.
SELECT s.name AS schema_name, o.name AS object_name, RTRIM(o.type) AS object_type,
       o.type_desc, CONVERT(char(64), HASHBYTES('SHA2_256', OBJECT_DEFINITION(o.object_id)), 2) AS module_sha256
FROM sys.objects AS o
JOIN sys.schemas AS s ON s.schema_id = o.schema_id
WHERE o.is_ms_shipped = 0 AND o.type IN ('U','V','P','PC','FN','IF','TF','FS','FT','SQ','SO','TR','TA','SN','ET')
ORDER BY s.name,o.name,o.type;

-- 2: schemas.csv. Ignore built-in role schemas; export custom roles separately.
SELECT name AS schema_name
FROM sys.schemas
WHERE name NOT IN ('dbo','sys','guest','INFORMATION_SCHEMA') AND name NOT LIKE 'db[_]%'
ORDER BY name;

-- 3: columns.csv. No computed expressions, defaults or sampled values.
SELECT s.name AS schema_name, o.name AS object_name, c.column_id, c.name AS column_name,
       t.name AS type_name, c.max_length, c.precision,c.scale,c.is_nullable,c.is_identity
FROM sys.objects AS o JOIN sys.schemas AS s ON s.schema_id=o.schema_id
JOIN sys.columns AS c ON c.object_id=o.object_id
JOIN sys.types AS t ON t.user_type_id=c.user_type_id
WHERE o.is_ms_shipped=0 AND o.type IN ('U','V','ET')
ORDER BY s.name,o.name,c.column_id;

-- 4: indexes_and_keys.csv. No index filters, raw partition values or statistics blobs.
SELECT s.name AS schema_name,t.name AS object_name,i.name AS index_name,i.type_desc AS index_type,
       i.is_primary_key,i.is_unique_constraint,i.is_unique,ic.key_ordinal,ic.partition_ordinal,
       ic.is_included_column,c.name AS column_name,p.name AS partition_scheme
FROM sys.tables AS t JOIN sys.schemas AS s ON s.schema_id=t.schema_id
JOIN sys.indexes AS i ON i.object_id=t.object_id
LEFT JOIN sys.index_columns AS ic ON ic.object_id=i.object_id AND ic.index_id=i.index_id
LEFT JOIN sys.columns AS c ON c.object_id=ic.object_id AND c.column_id=ic.column_id
LEFT JOIN sys.partition_schemes AS p ON p.data_space_id=i.data_space_id
WHERE t.is_ms_shipped=0 AND i.is_hypothetical=0
ORDER BY s.name,t.name,i.index_id,ic.index_column_id;

-- 5: table_estimates.csv. Aggregated engine metadata, not COUNT over user tables.
SELECT s.name AS schema_name,t.name AS object_name,
       SUM(CASE WHEN p.index_id IN(0,1) THEN CONVERT(bigint,p.rows) ELSE 0 END) AS estimated_rows,
       COUNT(DISTINCT CASE WHEN p.index_id IN(0,1) THEN p.partition_number END) AS partitions
FROM sys.tables AS t JOIN sys.schemas AS s ON s.schema_id=t.schema_id
JOIN sys.partitions AS p ON p.object_id=t.object_id
WHERE t.is_ms_shipped=0
GROUP BY s.name,t.name ORDER BY s.name,t.name;

-- 6: role_grants.csv. Roles only, no user/login membership. Review role names before delivery.
SELECT pr.name AS database_role, dp.class_desc,
       CASE WHEN dp.class=3 THEN SCHEMA_NAME(dp.major_id)
            WHEN dp.class=1 THEN OBJECT_SCHEMA_NAME(dp.major_id) END AS schema_name,
       CASE WHEN dp.class=1 THEN OBJECT_NAME(dp.major_id) END AS object_name,
       dp.minor_id AS column_id,dp.permission_name,dp.state_desc
FROM sys.database_permissions AS dp
JOIN sys.database_principals AS pr ON pr.principal_id=dp.grantee_principal_id
WHERE pr.type='R' AND dp.class IN (0,1,3)
ORDER BY database_role,dp.class_desc,schema_name,object_name,dp.minor_id,dp.permission_name;
