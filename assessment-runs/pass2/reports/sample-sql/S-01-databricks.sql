WITH input AS (SELECT * FROM VALUES (1,CAST(NULL AS STRING),0),
(2,'',0),
(3,'n/a',0),
(4,'  a   b  ',0),
(5,CONCAT('x',CHAR(160),'y'),0),
(6,CONCAT('a',CHAR(9),'b'),0),
(7,CONCAT('a',CHAR(13),CHAR(10),'b'),0),
(8,'miXeD',1),
(9,' UNKNOWN ',1),
(10,'?',0),
(11,' spaced ',0),
(12,CONCAT('a',CHAR(0),'b'),0) AS v(case_id, v, upper_flag)),
 cleaned AS (SELECT case_id,upper_flag,TRIM(REPLACE(REPLACE(REPLACE(REPLACE(REPLACE(REPLACE(REPLACE(v,CHAR(9),' '),CHAR(10),' '),CHAR(13),' '),CHAR(160),' '),' ','<~>'),'><',''),'<~>',' ')) AS clean FROM input),
 results AS (SELECT case_id,CAST(CASE WHEN UPPER(clean) IN ('','NULL','N/A','NA','?','-','UNKNOWN','.') THEN NULL WHEN upper_flag=1 THEN UPPER(clean) ELSE clean END AS STRING) AS clean_value FROM cleaned WHERE case_id<>12)
SELECT COUNT(*) AS m0,COUNT(DISTINCT case_id) AS m1,COALESCE(SUM(CASE WHEN case_id IS NULL THEN 1 ELSE 0 END),0) AS m2,(SELECT COUNT(*) FROM input WHERE case_id=12 AND REPLACE(v,CHAR(0),'')='ab') AS m3,COUNT(*)-COUNT(case_id) AS m4,COUNT(DISTINCT case_id) AS m5,COUNT(*)-COUNT(clean_value) AS m6,COUNT(DISTINCT clean_value) AS m7,CONCAT_WS(',',COALESCE(CAST(MIN(case_id) AS STRING),'~NULL~'),COALESCE(CAST(MAX(case_id) AS STRING),'~NULL~'),COALESCE(CAST(SUM(case_id) AS STRING),'~NULL~')) AS m8,lower(sha2(concat_ws(',',array_sort(collect_list(sha2(CONCAT_WS('|',COALESCE(CAST(case_id AS STRING),'~NULL~'),COALESCE(CAST(clean_value AS STRING),'~NULL~')),256)))),256)) AS m9 FROM results;

-- Projection used for schema-only description (do not execute directly):
-- WITH input AS (SELECT * FROM VALUES (1,CAST(NULL AS STRING),0),
-- (2,'',0),
-- (3,'n/a',0),
-- (4,'  a   b  ',0),
-- (5,CONCAT('x',CHAR(160),'y'),0),
-- (6,CONCAT('a',CHAR(9),'b'),0),
-- (7,CONCAT('a',CHAR(13),CHAR(10),'b'),0),
-- (8,'miXeD',1),
-- (9,' UNKNOWN ',1),
-- (10,'?',0),
-- (11,' spaced ',0),
-- (12,CONCAT('a',CHAR(0),'b'),0) AS v(case_id, v, upper_flag)),
--  cleaned AS (SELECT case_id,upper_flag,TRIM(REPLACE(REPLACE(REPLACE(REPLACE(REPLACE(REPLACE(REPLACE(v,CHAR(9),' '),CHAR(10),' '),CHAR(13),' '),CHAR(160),' '),' ','<~>'),'><',''),'<~>',' ')) AS clean FROM input),
--  results AS (SELECT case_id,CAST(CASE WHEN UPPER(clean) IN ('','NULL','N/A','NA','?','-','UNKNOWN','.') THEN NULL WHEN upper_flag=1 THEN UPPER(clean) ELSE clean END AS STRING) AS clean_value FROM cleaned WHERE case_id<>12)
-- SELECT case_id,clean_value FROM results;
