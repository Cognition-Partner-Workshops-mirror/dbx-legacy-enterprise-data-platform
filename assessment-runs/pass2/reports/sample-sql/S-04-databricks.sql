WITH input AS (SELECT * FROM VALUES (CAST('2024-01-01' AS DATE),'R',1,1,CAST(10 AS DECIMAL(12,2)),CAST(1 AS DECIMAL(12,2)),CAST(NULL AS DECIMAL(12,2)),CAST(4 AS DECIMAL(12,2))),
(CAST('2024-01-01' AS DATE),'R',1,1,CAST(5 AS DECIMAL(12,2)),CAST(2 AS DECIMAL(12,2)),CAST(1 AS DECIMAL(12,2)),CAST(1 AS DECIMAL(12,2))),
(CAST('2024-01-02' AS DATE),'R',1,1,CAST(0 AS DECIMAL(12,2)),CAST(0 AS DECIMAL(12,2)),CAST(0 AS DECIMAL(12,2)),CAST(0 AS DECIMAL(12,2))),
(CAST('2024-01-03' AS DATE),'R',1,1,CAST(30 AS DECIMAL(12,2)),CAST(1 AS DECIMAL(12,2)),CAST(0 AS DECIMAL(12,2)),CAST(15 AS DECIMAL(12,2))),
(CAST('2024-01-05' AS DATE),'R',1,1,CAST(9 AS DECIMAL(12,2)),CAST(1 AS DECIMAL(12,2)),CAST(0 AS DECIMAL(12,2)),CAST(2 AS DECIMAL(12,2))),
(CAST('2024-01-06' AS DATE),'R',1,1,CAST(10 AS DECIMAL(12,2)),CAST(1 AS DECIMAL(12,2)),CAST(0 AS DECIMAL(12,2)),CAST(3 AS DECIMAL(12,2))),
(CAST('2024-01-07' AS DATE),'R',1,1,CAST(7 AS DECIMAL(12,2)),CAST(1 AS DECIMAL(12,2)),CAST(0 AS DECIMAL(12,2)),CAST(2 AS DECIMAL(12,2))),
(CAST('2024-01-08' AS DATE),'R',1,1,CAST(8 AS DECIMAL(12,2)),CAST(0 AS DECIMAL(12,2)),CAST(0 AS DECIMAL(12,2)),CAST(4 AS DECIMAL(12,2))),
(CAST('2024-01-09' AS DATE),'R',1,1,CAST(11 AS DECIMAL(12,2)),CAST(1 AS DECIMAL(12,2)),CAST(1 AS DECIMAL(12,2)),CAST(6 AS DECIMAL(12,2))),
(CAST('2024-01-03' AS DATE),'R',2,1,CAST(20 AS DECIMAL(12,2)),CAST(1 AS DECIMAL(12,2)),CAST(0 AS DECIMAL(12,2)),CAST(12 AS DECIMAL(12,2))) AS v(sales_date,region_code,territory_key,channel_key,net_sales,discount,promotion,margin)),
 rolled AS (SELECT sales_date,region_code,territory_key,channel_key,
                   SUM(net_sales) AS net_sales,SUM(discount)+COALESCE(SUM(promotion),0) AS total_discount,SUM(margin) AS margin
            FROM input WHERE sales_date>=CAST('2024-01-01' AS DATE) AND sales_date<CAST('2024-01-11' AS DATE)
            GROUP BY sales_date,region_code,territory_key,channel_key),
 results AS (SELECT sales_date,region_code,territory_key,channel_key,
              CAST(net_sales AS DECIMAL(18,2)) AS net_sales,CAST(total_discount AS DECIMAL(18,2)) AS total_discount,
              CAST(ROUND(100.0*margin/NULLIF(net_sales,0),2) AS DECIMAL(18,2)) AS margin_pct,
              CAST(ROUND(AVG(net_sales) OVER(PARTITION BY territory_key,channel_key ORDER BY sales_date ROWS BETWEEN 6 PRECEDING AND CURRENT ROW),2) AS DECIMAL(18,2)) AS rolling_net_sales
              FROM rolled)
SELECT COUNT(*) AS m0,COUNT(DISTINCT CONCAT_WS('|',sales_date,region_code,territory_key,channel_key)) AS m1,COALESCE(SUM(CASE WHEN sales_date IS NULL OR region_code IS NULL OR territory_key IS NULL OR channel_key IS NULL THEN 1 ELSE 0 END),0) AS m2,(SELECT COUNT(*) FROM (SELECT sales_date,territory_key,channel_key FROM rolled GROUP BY sales_date,territory_key,channel_key HAVING COUNT(*)>1) peers) AS m3,COUNT(*)-COUNT(sales_date) AS m4,COUNT(DISTINCT sales_date) AS m5,COUNT(*)-COUNT(region_code) AS m6,COUNT(DISTINCT region_code) AS m7,COUNT(*)-COUNT(territory_key) AS m8,COUNT(DISTINCT territory_key) AS m9,COUNT(*)-COUNT(channel_key) AS m10,COUNT(DISTINCT channel_key) AS m11,COUNT(*)-COUNT(net_sales) AS m12,COUNT(DISTINCT net_sales) AS m13,COUNT(*)-COUNT(total_discount) AS m14,COUNT(DISTINCT total_discount) AS m15,COUNT(*)-COUNT(margin_pct) AS m16,COUNT(DISTINCT margin_pct) AS m17,COUNT(*)-COUNT(rolling_net_sales) AS m18,COUNT(DISTINCT rolling_net_sales) AS m19,CONCAT_WS(',',COALESCE(CAST(MIN(sales_date) AS STRING),'~NULL~'),COALESCE(CAST(MAX(sales_date) AS STRING),'~NULL~'),COALESCE(CAST(MIN(territory_key) AS STRING),'~NULL~'),COALESCE(CAST(MAX(territory_key) AS STRING),'~NULL~'),COALESCE(CAST(SUM(territory_key) AS STRING),'~NULL~'),COALESCE(CAST(MIN(channel_key) AS STRING),'~NULL~'),COALESCE(CAST(MAX(channel_key) AS STRING),'~NULL~'),COALESCE(CAST(SUM(channel_key) AS STRING),'~NULL~'),COALESCE(CAST(MIN(net_sales) AS STRING),'~NULL~'),COALESCE(CAST(MAX(net_sales) AS STRING),'~NULL~'),COALESCE(CAST(SUM(net_sales) AS STRING),'~NULL~'),COALESCE(CAST(MIN(total_discount) AS STRING),'~NULL~'),COALESCE(CAST(MAX(total_discount) AS STRING),'~NULL~'),COALESCE(CAST(SUM(total_discount) AS STRING),'~NULL~'),COALESCE(CAST(MIN(margin_pct) AS STRING),'~NULL~'),COALESCE(CAST(MAX(margin_pct) AS STRING),'~NULL~'),COALESCE(CAST(SUM(margin_pct) AS STRING),'~NULL~'),COALESCE(CAST(MIN(rolling_net_sales) AS STRING),'~NULL~'),COALESCE(CAST(MAX(rolling_net_sales) AS STRING),'~NULL~'),COALESCE(CAST(SUM(rolling_net_sales) AS STRING),'~NULL~')) AS m20,lower(sha2(concat_ws(',',array_sort(collect_list(sha2(CONCAT_WS('|',COALESCE(CAST(sales_date AS STRING),'~NULL~'),COALESCE(CAST(region_code AS STRING),'~NULL~'),COALESCE(CAST(territory_key AS STRING),'~NULL~'),COALESCE(CAST(channel_key AS STRING),'~NULL~'),COALESCE(CAST(net_sales AS STRING),'~NULL~'),COALESCE(CAST(total_discount AS STRING),'~NULL~'),COALESCE(CAST(margin_pct AS STRING),'~NULL~'),COALESCE(CAST(rolling_net_sales AS STRING),'~NULL~')),256)))),256)) AS m21 FROM results;

-- Projection used for schema-only description (do not execute directly):
-- WITH input AS (SELECT * FROM VALUES (CAST('2024-01-01' AS DATE),'R',1,1,CAST(10 AS DECIMAL(12,2)),CAST(1 AS DECIMAL(12,2)),CAST(NULL AS DECIMAL(12,2)),CAST(4 AS DECIMAL(12,2))),
-- (CAST('2024-01-01' AS DATE),'R',1,1,CAST(5 AS DECIMAL(12,2)),CAST(2 AS DECIMAL(12,2)),CAST(1 AS DECIMAL(12,2)),CAST(1 AS DECIMAL(12,2))),
-- (CAST('2024-01-02' AS DATE),'R',1,1,CAST(0 AS DECIMAL(12,2)),CAST(0 AS DECIMAL(12,2)),CAST(0 AS DECIMAL(12,2)),CAST(0 AS DECIMAL(12,2))),
-- (CAST('2024-01-03' AS DATE),'R',1,1,CAST(30 AS DECIMAL(12,2)),CAST(1 AS DECIMAL(12,2)),CAST(0 AS DECIMAL(12,2)),CAST(15 AS DECIMAL(12,2))),
-- (CAST('2024-01-05' AS DATE),'R',1,1,CAST(9 AS DECIMAL(12,2)),CAST(1 AS DECIMAL(12,2)),CAST(0 AS DECIMAL(12,2)),CAST(2 AS DECIMAL(12,2))),
-- (CAST('2024-01-06' AS DATE),'R',1,1,CAST(10 AS DECIMAL(12,2)),CAST(1 AS DECIMAL(12,2)),CAST(0 AS DECIMAL(12,2)),CAST(3 AS DECIMAL(12,2))),
-- (CAST('2024-01-07' AS DATE),'R',1,1,CAST(7 AS DECIMAL(12,2)),CAST(1 AS DECIMAL(12,2)),CAST(0 AS DECIMAL(12,2)),CAST(2 AS DECIMAL(12,2))),
-- (CAST('2024-01-08' AS DATE),'R',1,1,CAST(8 AS DECIMAL(12,2)),CAST(0 AS DECIMAL(12,2)),CAST(0 AS DECIMAL(12,2)),CAST(4 AS DECIMAL(12,2))),
-- (CAST('2024-01-09' AS DATE),'R',1,1,CAST(11 AS DECIMAL(12,2)),CAST(1 AS DECIMAL(12,2)),CAST(1 AS DECIMAL(12,2)),CAST(6 AS DECIMAL(12,2))),
-- (CAST('2024-01-03' AS DATE),'R',2,1,CAST(20 AS DECIMAL(12,2)),CAST(1 AS DECIMAL(12,2)),CAST(0 AS DECIMAL(12,2)),CAST(12 AS DECIMAL(12,2))) AS v(sales_date,region_code,territory_key,channel_key,net_sales,discount,promotion,margin)),
--  rolled AS (SELECT sales_date,region_code,territory_key,channel_key,
--                    SUM(net_sales) AS net_sales,SUM(discount)+COALESCE(SUM(promotion),0) AS total_discount,SUM(margin) AS margin
--             FROM input WHERE sales_date>=CAST('2024-01-01' AS DATE) AND sales_date<CAST('2024-01-11' AS DATE)
--             GROUP BY sales_date,region_code,territory_key,channel_key),
--  results AS (SELECT sales_date,region_code,territory_key,channel_key,
--               CAST(net_sales AS DECIMAL(18,2)) AS net_sales,CAST(total_discount AS DECIMAL(18,2)) AS total_discount,
--               CAST(ROUND(100.0*margin/NULLIF(net_sales,0),2) AS DECIMAL(18,2)) AS margin_pct,
--               CAST(ROUND(AVG(net_sales) OVER(PARTITION BY territory_key,channel_key ORDER BY sales_date ROWS BETWEEN 6 PRECEDING AND CURRENT ROW),2) AS DECIMAL(18,2)) AS rolling_net_sales
--               FROM rolled)
-- SELECT sales_date,region_code,territory_key,channel_key,net_sales,total_discount,margin_pct,rolling_net_sales FROM results;
