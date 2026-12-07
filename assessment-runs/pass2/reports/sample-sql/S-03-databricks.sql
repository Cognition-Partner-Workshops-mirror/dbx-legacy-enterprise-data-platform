WITH input AS (SELECT * FROM VALUES ('a',1,CAST(4.00 AS DECIMAL(12,2))),
('a',2,CAST(5.00 AS DECIMAL(12,2))),
('b',1,CAST(NULL AS DECIMAL(12,2))),
('c',4,CAST(1.00 AS DECIMAL(12,2))),
('c',4,CAST(2.00 AS DECIMAL(12,2))),
('d',3,CAST(3.25 AS DECIMAL(12,2))) AS v(natural_key_hash,source_row_version,sale_amount)),
 ranked AS (SELECT *,ROW_NUMBER() OVER(PARTITION BY natural_key_hash ORDER BY source_row_version DESC) AS rn,
                   COUNT(*) OVER(PARTITION BY natural_key_hash,source_row_version) AS ties FROM input),
 results AS (SELECT natural_key_hash,source_row_version,sale_amount FROM ranked WHERE rn=1 AND ties=1)
SELECT COUNT(*) AS m0,COUNT(DISTINCT natural_key_hash) AS m1,COALESCE(SUM(CASE WHEN natural_key_hash IS NULL THEN 1 ELSE 0 END),0) AS m2,(SELECT COUNT(*) FROM ranked WHERE rn=1 AND ties>1) AS m3,COUNT(*)-COUNT(natural_key_hash) AS m4,COUNT(DISTINCT natural_key_hash) AS m5,COUNT(*)-COUNT(source_row_version) AS m6,COUNT(DISTINCT source_row_version) AS m7,COUNT(*)-COUNT(sale_amount) AS m8,COUNT(DISTINCT sale_amount) AS m9,CONCAT_WS(',',COALESCE(CAST(MIN(source_row_version) AS STRING),'~NULL~'),COALESCE(CAST(MAX(source_row_version) AS STRING),'~NULL~'),COALESCE(CAST(SUM(source_row_version) AS STRING),'~NULL~'),COALESCE(CAST(MIN(sale_amount) AS STRING),'~NULL~'),COALESCE(CAST(MAX(sale_amount) AS STRING),'~NULL~'),COALESCE(CAST(SUM(sale_amount) AS STRING),'~NULL~')) AS m10,lower(sha2(concat_ws(',',array_sort(collect_list(sha2(CONCAT_WS('|',COALESCE(CAST(natural_key_hash AS STRING),'~NULL~'),COALESCE(CAST(source_row_version AS STRING),'~NULL~'),COALESCE(CAST(sale_amount AS STRING),'~NULL~')),256)))),256)) AS m11 FROM results;

-- Projection used for schema-only description (do not execute directly):
-- WITH input AS (SELECT * FROM VALUES ('a',1,CAST(4.00 AS DECIMAL(12,2))),
-- ('a',2,CAST(5.00 AS DECIMAL(12,2))),
-- ('b',1,CAST(NULL AS DECIMAL(12,2))),
-- ('c',4,CAST(1.00 AS DECIMAL(12,2))),
-- ('c',4,CAST(2.00 AS DECIMAL(12,2))),
-- ('d',3,CAST(3.25 AS DECIMAL(12,2))) AS v(natural_key_hash,source_row_version,sale_amount)),
--  ranked AS (SELECT *,ROW_NUMBER() OVER(PARTITION BY natural_key_hash ORDER BY source_row_version DESC) AS rn,
--                    COUNT(*) OVER(PARTITION BY natural_key_hash,source_row_version) AS ties FROM input),
--  results AS (SELECT natural_key_hash,source_row_version,sale_amount FROM ranked WHERE rn=1 AND ties=1)
-- SELECT natural_key_hash,source_row_version,sale_amount FROM results;
