WITH input AS (SELECT * FROM (VALUES (1,CAST(NULL AS NVARCHAR(80)),0),
(2,'',0),
(3,'n/a',0),
(4,'  a   b  ',0),
(5,CONCAT('x',NCHAR(160),'y'),0),
(6,CONCAT('a',NCHAR(9),'b'),0),
(7,CONCAT('a',NCHAR(13),NCHAR(10),'b'),0),
(8,'miXeD',1),
(9,' UNKNOWN ',1),
(10,'?',0),
(11,' spaced ',0),
(12,CONCAT('a',NCHAR(0),'b'),0)) AS v(case_id, v, upper_flag)),
 cleaned AS (SELECT case_id,upper_flag,TRIM(REPLACE(REPLACE(REPLACE(REPLACE(REPLACE(REPLACE(REPLACE(v,NCHAR(9),' '),NCHAR(10),' '),NCHAR(13),' '),NCHAR(160),' '),' ','<~>'),'><',''),'<~>',' ')) AS clean FROM input),
 results AS (SELECT case_id,CAST(CASE WHEN UPPER(clean) IN ('','NULL','N/A','NA','?','-','UNKNOWN','.') THEN NULL WHEN upper_flag=1 THEN UPPER(clean) ELSE clean END AS NVARCHAR(80)) AS clean_value FROM cleaned WHERE case_id<>12)
SELECT COUNT(*) AS m0,COUNT(DISTINCT case_id) AS m1,COALESCE(SUM(CASE WHEN case_id IS NULL THEN 1 ELSE 0 END),0) AS m2,(SELECT COUNT(*) FROM input WHERE case_id=12 AND REPLACE(v,NCHAR(0),'')='ab') AS m3,COUNT(*)-COUNT(case_id) AS m4,COUNT(DISTINCT case_id) AS m5,COUNT(*)-COUNT(clean_value) AS m6,COUNT(DISTINCT clean_value) AS m7,CONCAT_WS(',',COALESCE(CONVERT(varchar(100),MIN(case_id),23),'~NULL~'),COALESCE(CONVERT(varchar(100),MAX(case_id),23),'~NULL~'),COALESCE(CONVERT(varchar(100),SUM(case_id),23),'~NULL~')) AS m8,LOWER(CONVERT(varchar(64),HASHBYTES('SHA2_256',STRING_AGG(LOWER(CONVERT(varchar(64),HASHBYTES('SHA2_256',CONVERT(varchar(max),CONCAT_WS('|',COALESCE(CAST(case_id AS nvarchar(100)),'~NULL~'),COALESCE(CAST(clean_value AS nvarchar(100)),'~NULL~')) COLLATE Latin1_General_100_BIN2_UTF8)),2)),',') WITHIN GROUP (ORDER BY LOWER(CONVERT(varchar(64),HASHBYTES('SHA2_256',CONVERT(varchar(max),CONCAT_WS('|',COALESCE(CAST(case_id AS nvarchar(100)),'~NULL~'),COALESCE(CAST(clean_value AS nvarchar(100)),'~NULL~')) COLLATE Latin1_General_100_BIN2_UTF8)),2)))),2)) AS m9 FROM results;

-- Projection used for schema-only description (do not execute directly):
-- WITH input AS (SELECT * FROM (VALUES (1,CAST(NULL AS NVARCHAR(80)),0),
-- (2,'',0),
-- (3,'n/a',0),
-- (4,'  a   b  ',0),
-- (5,CONCAT('x',NCHAR(160),'y'),0),
-- (6,CONCAT('a',NCHAR(9),'b'),0),
-- (7,CONCAT('a',NCHAR(13),NCHAR(10),'b'),0),
-- (8,'miXeD',1),
-- (9,' UNKNOWN ',1),
-- (10,'?',0),
-- (11,' spaced ',0),
-- (12,CONCAT('a',NCHAR(0),'b'),0)) AS v(case_id, v, upper_flag)),
--  cleaned AS (SELECT case_id,upper_flag,TRIM(REPLACE(REPLACE(REPLACE(REPLACE(REPLACE(REPLACE(REPLACE(v,NCHAR(9),' '),NCHAR(10),' '),NCHAR(13),' '),NCHAR(160),' '),' ','<~>'),'><',''),'<~>',' ')) AS clean FROM input),
--  results AS (SELECT case_id,CAST(CASE WHEN UPPER(clean) IN ('','NULL','N/A','NA','?','-','UNKNOWN','.') THEN NULL WHEN upper_flag=1 THEN UPPER(clean) ELSE clean END AS NVARCHAR(80)) AS clean_value FROM cleaned WHERE case_id<>12)
-- SELECT case_id,clean_value FROM results;
