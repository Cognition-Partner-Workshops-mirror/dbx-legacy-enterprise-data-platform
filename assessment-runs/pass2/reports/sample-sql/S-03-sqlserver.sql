WITH input AS (SELECT * FROM (VALUES ('a',1,CAST(4.00 AS DECIMAL(12,2))),
('a',2,CAST(5.00 AS DECIMAL(12,2))),
('b',1,CAST(NULL AS DECIMAL(12,2))),
('c',4,CAST(1.00 AS DECIMAL(12,2))),
('c',4,CAST(2.00 AS DECIMAL(12,2))),
('d',3,CAST(3.25 AS DECIMAL(12,2)))) AS v(natural_key_hash,source_row_version,sale_amount)),
 ranked AS (SELECT *,ROW_NUMBER() OVER(PARTITION BY natural_key_hash ORDER BY source_row_version DESC) AS rn,
                   COUNT(*) OVER(PARTITION BY natural_key_hash,source_row_version) AS ties FROM input),
 results AS (SELECT natural_key_hash,source_row_version,sale_amount FROM ranked WHERE rn=1 AND ties=1)
SELECT COUNT(*) AS m0,COUNT(DISTINCT natural_key_hash) AS m1,COALESCE(SUM(CASE WHEN natural_key_hash IS NULL THEN 1 ELSE 0 END),0) AS m2,(SELECT COUNT(*) FROM ranked WHERE rn=1 AND ties>1) AS m3,COUNT(*)-COUNT(natural_key_hash) AS m4,COUNT(DISTINCT natural_key_hash) AS m5,COUNT(*)-COUNT(source_row_version) AS m6,COUNT(DISTINCT source_row_version) AS m7,COUNT(*)-COUNT(sale_amount) AS m8,COUNT(DISTINCT sale_amount) AS m9,CONCAT_WS(',',COALESCE(CONVERT(varchar(100),MIN(source_row_version),23),'~NULL~'),COALESCE(CONVERT(varchar(100),MAX(source_row_version),23),'~NULL~'),COALESCE(CONVERT(varchar(100),SUM(source_row_version),23),'~NULL~'),COALESCE(CONVERT(varchar(100),MIN(sale_amount),23),'~NULL~'),COALESCE(CONVERT(varchar(100),MAX(sale_amount),23),'~NULL~'),COALESCE(CONVERT(varchar(100),SUM(sale_amount),23),'~NULL~')) AS m10,LOWER(CONVERT(varchar(64),HASHBYTES('SHA2_256',STRING_AGG(LOWER(CONVERT(varchar(64),HASHBYTES('SHA2_256',CONVERT(varchar(max),CONCAT_WS('|',COALESCE(CAST(natural_key_hash AS nvarchar(100)),'~NULL~'),COALESCE(CAST(source_row_version AS nvarchar(100)),'~NULL~'),COALESCE(CAST(sale_amount AS nvarchar(100)),'~NULL~')) COLLATE Latin1_General_100_BIN2_UTF8)),2)),',') WITHIN GROUP (ORDER BY LOWER(CONVERT(varchar(64),HASHBYTES('SHA2_256',CONVERT(varchar(max),CONCAT_WS('|',COALESCE(CAST(natural_key_hash AS nvarchar(100)),'~NULL~'),COALESCE(CAST(source_row_version AS nvarchar(100)),'~NULL~'),COALESCE(CAST(sale_amount AS nvarchar(100)),'~NULL~')) COLLATE Latin1_General_100_BIN2_UTF8)),2)))),2)) AS m11 FROM results;

-- Projection used for schema-only description (do not execute directly):
-- WITH input AS (SELECT * FROM (VALUES ('a',1,CAST(4.00 AS DECIMAL(12,2))),
-- ('a',2,CAST(5.00 AS DECIMAL(12,2))),
-- ('b',1,CAST(NULL AS DECIMAL(12,2))),
-- ('c',4,CAST(1.00 AS DECIMAL(12,2))),
-- ('c',4,CAST(2.00 AS DECIMAL(12,2))),
-- ('d',3,CAST(3.25 AS DECIMAL(12,2)))) AS v(natural_key_hash,source_row_version,sale_amount)),
--  ranked AS (SELECT *,ROW_NUMBER() OVER(PARTITION BY natural_key_hash ORDER BY source_row_version DESC) AS rn,
--                    COUNT(*) OVER(PARTITION BY natural_key_hash,source_row_version) AS ties FROM input),
--  results AS (SELECT natural_key_hash,source_row_version,sale_amount FROM ranked WHERE rn=1 AND ties=1)
-- SELECT natural_key_hash,source_row_version,sale_amount FROM results;
