CREATE OR REPLACE VIEW devin_dev.e1_pass3_samples.vw_daily_sales_trend AS
WITH rolled AS (
  SELECT sales_date, region_code, tk, ck, MAX(fy) AS fy, SUM(ic) AS ic, SUM(ld) AS ld, SUM(pd) AS pd,
         SUM(ns) AS ns, SUM(gm) AS gm, SUM(nsr) AS nsr, SUM(py) AS py
  FROM devin_dev.e1_pass3_samples.syn_agg_daily_sales_summary GROUP BY sales_date, region_code, tk, ck)
SELECT sales_date, DAYOFWEEK(sales_date) AS day_of_week, region_code, ic AS invoices,
       ld + COALESCE(pd, 0) AS total_discount, ns AS net_sales, gm AS gross_margin,
       ROUND(100.0 * gm / NULLIF(ns, 0), 2) AS margin_pct,
       ROUND(100.0 * (ns - py) / NULLIF(py, 0), 2) AS py_growth_pct,
       SUM(nsr) OVER (PARTITION BY tk, ck, fy ORDER BY sales_date ROWS UNBOUNDED PRECEDING) AS fytd_revenue,
       RANK() OVER (PARTITION BY sales_date, region_code ORDER BY nsr DESC) AS rank_in_region
FROM rolled;
