SET DATEFIRST 7;
WITH syn (sales_date, region_code, tk, ck, fy, fp, ic, lc, ld, pd, ns, gm, nsr, py) AS (SELECT CAST('2026-01-05' AS DATE),'NA',1,1,2026,1,10,25,CAST(50.00 AS DECIMAL(18,2)),CAST(20.00 AS DECIMAL(18,2)),CAST(930.00 AS DECIMAL(18,2)),CAST(330.00 AS DECIMAL(18,2)),CAST(930.00 AS DECIMAL(18,2)),CAST(850.00 AS DECIMAL(18,2))
UNION ALL SELECT CAST('2026-01-06' AS DATE),'NA',1,1,2026,1,12,30,CAST(60.00 AS DECIMAL(18,2)),CAST(NULL AS DECIMAL(18,2)),CAST(1140.00 AS DECIMAL(18,2)),CAST(440.00 AS DECIMAL(18,2)),CAST(1140.00 AS DECIMAL(18,2)),CAST(1000.00 AS DECIMAL(18,2))
UNION ALL SELECT CAST('2026-01-05' AS DATE),'EU',2,2,2026,1,8,20,CAST(40.00 AS DECIMAL(18,2)),CAST(10.00 AS DECIMAL(18,2)),CAST(750.00 AS DECIMAL(18,2)),CAST(250.00 AS DECIMAL(18,2)),CAST(825.00 AS DECIMAL(18,2)),CAST(0.00 AS DECIMAL(18,2))
UNION ALL SELECT CAST('2026-01-06' AS DATE),'APAC',3,1,2026,1,5,10,CAST(500.00 AS DECIMAL(18,2)),CAST(0.00 AS DECIMAL(18,2)),CAST(0.00 AS DECIMAL(18,2)),CAST(-300.00 AS DECIMAL(18,2)),CAST(0.00 AS DECIMAL(18,2)),CAST(400.00 AS DECIMAL(18,2))),
rolled AS (SELECT sales_date, region_code, tk, ck, MAX(fy) fy, SUM(ic) ic, SUM(ld) ld, SUM(pd) pd, SUM(ns) ns, SUM(gm) gm, SUM(nsr) nsr, SUM(py) py
           FROM syn GROUP BY sales_date, region_code, tk, ck),
v AS (SELECT sales_date, DATEPART(WEEKDAY, sales_date) AS day_of_week, ld + ISNULL(pd, 0) AS total_discount, ns AS net_sales, gm AS gross_margin,
             ROUND(100.0 * gm / NULLIF(ns, 0), 2) AS margin_pct, ROUND(100.0 * (ns - py) / NULLIF(py, 0), 2) AS py_growth_pct,
             SUM(nsr) OVER (PARTITION BY tk, ck, fy ORDER BY sales_date ROWS UNBOUNDED PRECEDING) AS fytd_revenue,
             RANK() OVER (PARTITION BY sales_date, region_code ORDER BY nsr DESC) AS rank_in_region FROM rolled)
SELECT COUNT(*), SUM(day_of_week), CAST(SUM(total_discount) AS DECIMAL(18,2)), CAST(SUM(net_sales) AS DECIMAL(18,2)),
 CAST(SUM(gross_margin) AS DECIMAL(18,2)), CAST(SUM(COALESCE(margin_pct,0)) AS DECIMAL(18,2)),
 SUM(CASE WHEN margin_pct IS NULL THEN 1 ELSE 0 END), SUM(CASE WHEN py_growth_pct IS NULL THEN 1 ELSE 0 END),
 CAST(SUM(fytd_revenue) AS DECIMAL(18,2)), SUM(rank_in_region) FROM v;
