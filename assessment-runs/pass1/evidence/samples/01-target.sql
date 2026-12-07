WITH orders AS (
  SELECT CAST(OrderID AS INT) AS order_id,
         CAST(OrderDate AS DATE) AS order_date,
         CAST(ExpectedDeliveryDate AS DATE) AS expected_delivery_date,
         CAST(IsUndersupplyBackordered AS BOOLEAN) AS is_undersupply_backordered
  FROM VALUES (1, DATE'2016-01-01', DATE'2016-01-02', true),
              (2, DATE'2016-01-07', DATE'2016-01-08', false),
              (3, DATE'2016-01-08', DATE'2016-01-08', false)
       AS fixture(OrderID, OrderDate, ExpectedDeliveryDate, IsUndersupplyBackordered)
  WHERE OrderDate >= DATE'2016-01-01' AND OrderDate < DATE'2016-01-08'
)
SELECT count(*) AS retained, count_if(is_undersupply_backordered) AS backorders,
       count(DISTINCT order_id) AS distinct_keys
FROM orders
