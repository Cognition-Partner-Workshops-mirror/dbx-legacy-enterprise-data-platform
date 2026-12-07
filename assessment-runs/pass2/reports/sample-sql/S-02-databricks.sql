WITH input AS (SELECT * FROM VALUES (1,CAST('2023-12-31' AS DATE),CAST('2024-01-04' AS DATE),CAST(0 AS BOOLEAN),NULL),
(2,CAST('2024-01-01' AS DATE),CAST('2024-01-04' AS DATE),CAST(0 AS BOOLEAN),NULL),
(3,CAST('2024-01-02' AS DATE),CAST('2024-01-04' AS DATE),CAST(1 AS BOOLEAN),2),
(4,CAST('2024-01-03' AS DATE),CAST('2024-01-04' AS DATE),CAST(1 AS BOOLEAN),NULL) AS v(order_id,order_date,expected_delivery_date,undersupply,backorder_id)),
 results AS (SELECT order_id,order_date,expected_delivery_date,undersupply,backorder_id
             FROM input WHERE order_date>=CAST('2024-01-01' AS DATE) AND order_date<CAST('2024-01-03' AS DATE))
SELECT COUNT(*) AS m0,COUNT(DISTINCT order_id) AS m1,COALESCE(SUM(CASE WHEN order_id IS NULL THEN 1 ELSE 0 END),0) AS m2,CAST(0 AS BIGINT) AS m3,COUNT(*)-COUNT(order_id) AS m4,COUNT(DISTINCT order_id) AS m5,COUNT(*)-COUNT(order_date) AS m6,COUNT(DISTINCT order_date) AS m7,COUNT(*)-COUNT(expected_delivery_date) AS m8,COUNT(DISTINCT expected_delivery_date) AS m9,COUNT(*)-COUNT(undersupply) AS m10,COUNT(DISTINCT undersupply) AS m11,COUNT(*)-COUNT(backorder_id) AS m12,COUNT(DISTINCT backorder_id) AS m13,CONCAT_WS(',',COALESCE(CAST(MIN(order_id) AS STRING),'~NULL~'),COALESCE(CAST(MAX(order_id) AS STRING),'~NULL~'),COALESCE(CAST(SUM(order_id) AS STRING),'~NULL~'),COALESCE(CAST(MIN(order_date) AS STRING),'~NULL~'),COALESCE(CAST(MAX(order_date) AS STRING),'~NULL~'),COALESCE(CAST(MIN(expected_delivery_date) AS STRING),'~NULL~'),COALESCE(CAST(MAX(expected_delivery_date) AS STRING),'~NULL~'),COALESCE(CAST(MIN(backorder_id) AS STRING),'~NULL~'),COALESCE(CAST(MAX(backorder_id) AS STRING),'~NULL~'),COALESCE(CAST(SUM(backorder_id) AS STRING),'~NULL~')) AS m14,lower(sha2(concat_ws(',',array_sort(collect_list(sha2(CONCAT_WS('|',COALESCE(CAST(order_id AS STRING),'~NULL~'),COALESCE(CAST(order_date AS STRING),'~NULL~'),COALESCE(CAST(expected_delivery_date AS STRING),'~NULL~'),COALESCE(CASE WHEN undersupply IS NULL THEN NULL WHEN undersupply=TRUE THEN '1' ELSE '0' END,'~NULL~'),COALESCE(CAST(backorder_id AS STRING),'~NULL~')),256)))),256)) AS m15 FROM results;

-- Projection used for schema-only description (do not execute directly):
-- WITH input AS (SELECT * FROM VALUES (1,CAST('2023-12-31' AS DATE),CAST('2024-01-04' AS DATE),CAST(0 AS BOOLEAN),NULL),
-- (2,CAST('2024-01-01' AS DATE),CAST('2024-01-04' AS DATE),CAST(0 AS BOOLEAN),NULL),
-- (3,CAST('2024-01-02' AS DATE),CAST('2024-01-04' AS DATE),CAST(1 AS BOOLEAN),2),
-- (4,CAST('2024-01-03' AS DATE),CAST('2024-01-04' AS DATE),CAST(1 AS BOOLEAN),NULL) AS v(order_id,order_date,expected_delivery_date,undersupply,backorder_id)),
--  results AS (SELECT order_id,order_date,expected_delivery_date,undersupply,backorder_id
--              FROM input WHERE order_date>=CAST('2024-01-01' AS DATE) AND order_date<CAST('2024-01-03' AS DATE))
-- SELECT order_id,order_date,expected_delivery_date,undersupply,backorder_id FROM results;
