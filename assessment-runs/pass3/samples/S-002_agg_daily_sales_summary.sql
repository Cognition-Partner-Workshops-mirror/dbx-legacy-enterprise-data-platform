CREATE OR REPLACE TABLE devin_dev.e1_pass3_samples.agg_daily_sales_summary AS
WITH fs AS (SELECT * FROM VALUES (DATE'2026-02-01',101,'NA','INV-1',CAST(25.00 AS DECIMAL(18,2)),1,CAST(475.00 AS DECIMAL(18,2)),CAST(175.00 AS DECIMAL(18,2))),
(DATE'2026-02-01',101,'NA','INV-2',CAST(10.00 AS DECIMAL(18,2)),0,CAST(290.00 AS DECIMAL(18,2)),CAST(110.00 AS DECIMAL(18,2))),
(DATE'2026-02-01',102,'EU','INV-3',CAST(20.00 AS DECIMAL(18,2)),2,CAST(380.00 AS DECIMAL(18,2)),CAST(140.00 AS DECIMAL(18,2))),
(DATE'2026-02-01',103,'APAC','INV-4',CAST(200.00 AS DECIMAL(18,2)),0,CAST(0.00 AS DECIMAL(18,2)),CAST(-120.00 AS DECIMAL(18,2))) AS t(dt, item, reg, inv, ld, pk, na, gm)),
dd AS (SELECT DATE'2026-02-01' AS dt, 2026 AS fy, 2 AS fm, 2026 AS eu_fy, 11 AS eu_fp, 2025 AS apac_fy, 8 AS apac_fp)
SELECT s.dt AS sales_date, s.item AS stock_item_key, s.reg AS region_code,
  CASE s.reg WHEN 'EU' THEN d.eu_fy WHEN 'APAC' THEN d.apac_fy ELSE d.fy END AS fiscal_year,
  CASE s.reg WHEN 'EU' THEN d.eu_fp WHEN 'APAC' THEN d.apac_fp ELSE d.fm END AS fiscal_period,
  COUNT(DISTINCT s.inv) AS invoice_count, COUNT(*) AS line_count,
  SUM(CASE WHEN s.pk > 0 THEN s.ld ELSE 0 END) AS promo_discount,
  SUM(s.na) AS net_sales, SUM(s.gm) AS gross_margin,
  CASE WHEN SUM(s.na) = 0 THEN NULL ELSE ROUND(100.0 * SUM(s.gm) / SUM(s.na), 2) END AS margin_pct
FROM fs s JOIN dd d ON d.dt = s.dt
GROUP BY s.dt, s.item, s.reg,
  CASE s.reg WHEN 'EU' THEN d.eu_fy WHEN 'APAC' THEN d.apac_fy ELSE d.fy END,
  CASE s.reg WHEN 'EU' THEN d.eu_fp WHEN 'APAC' THEN d.apac_fp ELSE d.fm END;
