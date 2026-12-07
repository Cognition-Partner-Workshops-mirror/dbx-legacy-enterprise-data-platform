WITH sales AS (
  SELECT CAST(sale_key AS BIGINT) AS sale_key, invoice_date, delivery_date,
         CAST(quantity AS INT) AS quantity, CAST(price AS DECIMAL(18,2)) AS price,
         CAST(tax_rate AS DECIMAL(18,3)) AS tax_rate
  FROM VALUES (1, DATE'2016-01-01', DATE'2016-01-02', 2, 3.10, 5.125),
              (2, DATE'2016-01-07', CAST(NULL AS DATE), 3, 2.35, 5.125),
              (3, DATE'2016-01-08', DATE'2016-01-09', 4, 3.40, 5.125)
       AS fixture(sale_key, invoice_date, delivery_date, quantity, price, tax_rate)
  WHERE invoice_date >= DATE'2016-01-01' AND invoice_date < DATE'2016-01-08'
)
SELECT count(*) AS retained, count_if(delivery_date IS NULL) AS missing_delivery,
       sum(quantity * price) AS net_amount, sum(tax_rate) AS tax_rate_sum
FROM sales
