WITH fs (dt, item, reg, inv, ld, pk, na, gm) AS (SELECT CAST('2026-02-01' AS DATE),101,'NA','INV-1',CAST(25.00 AS DECIMAL(18,2)),1,CAST(475.00 AS DECIMAL(18,2)),CAST(175.00 AS DECIMAL(18,2))
UNION ALL SELECT CAST('2026-02-01' AS DATE),101,'NA','INV-2',CAST(10.00 AS DECIMAL(18,2)),0,CAST(290.00 AS DECIMAL(18,2)),CAST(110.00 AS DECIMAL(18,2))
UNION ALL SELECT CAST('2026-02-01' AS DATE),102,'EU','INV-3',CAST(20.00 AS DECIMAL(18,2)),2,CAST(380.00 AS DECIMAL(18,2)),CAST(140.00 AS DECIMAL(18,2))
UNION ALL SELECT CAST('2026-02-01' AS DATE),103,'APAC','INV-4',CAST(200.00 AS DECIMAL(18,2)),0,CAST(0.00 AS DECIMAL(18,2)),CAST(-120.00 AS DECIMAL(18,2))),
dd AS (SELECT CAST('2026-02-01' AS DATE) AS dt, 2026 AS fy, 2 AS fm, 2026 AS eu_fy, 11 AS eu_fp, 2025 AS apac_fy, 8 AS apac_fp),
g AS (SELECT s.dt AS sales_date, s.item AS stock_item_key, s.reg AS region_code,
  CASE s.reg WHEN 'EU' THEN d.eu_fy WHEN 'APAC' THEN d.apac_fy ELSE d.fy END AS fiscal_year,
  CASE s.reg WHEN 'EU' THEN d.eu_fp WHEN 'APAC' THEN d.apac_fp ELSE d.fm END AS fiscal_period,
  COUNT(DISTINCT s.inv) AS invoice_count, COUNT(*) AS line_count,
  SUM(CASE WHEN s.pk > 0 THEN s.ld ELSE 0 END) AS promo_discount,
  SUM(s.na) AS net_sales, SUM(s.gm) AS gross_margin,
  CASE WHEN SUM(s.na) = 0 THEN NULL ELSE ROUND(100.0 * SUM(s.gm) / SUM(s.na), 2) END AS margin_pct
FROM fs s JOIN dd d ON d.dt = s.dt
GROUP BY s.dt, s.item, s.reg,
  CASE s.reg WHEN 'EU' THEN d.eu_fy WHEN 'APAC' THEN d.apac_fy ELSE d.fy END,
  CASE s.reg WHEN 'EU' THEN d.eu_fp WHEN 'APAC' THEN d.apac_fp ELSE d.fm END)
SELECT COUNT(*), SUM(fiscal_year), SUM(fiscal_period), SUM(invoice_count), SUM(line_count),
 CAST(SUM(promo_discount) AS DECIMAL(18,2)), CAST(SUM(net_sales) AS DECIMAL(18,2)), CAST(SUM(gross_margin) AS DECIMAL(18,2)),
 SUM(CASE WHEN margin_pct IS NULL THEN 1 ELSE 0 END), CAST(SUM(COALESCE(margin_pct,0)) AS DECIMAL(18,2)) FROM g;
