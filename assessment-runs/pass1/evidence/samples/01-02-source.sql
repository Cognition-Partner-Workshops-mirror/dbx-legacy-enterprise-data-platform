SET NOCOUNT ON;
EXECUTE AS LOGIN = 'e1_metadata_reader';
USE [WideWorldImporters];
WITH bounded AS (
    SELECT TOP (5001) OrderID, OrderDate, ExpectedDeliveryDate, IsUndersupplyBackordered
    FROM Sales.Orders
    WHERE OrderDate >= '20160101' AND OrderDate < '20160108'
)
SELECT CASE WHEN COUNT_BIG(*) BETWEEN 1 AND 5000 THEN 1 ELSE 0 END AS in_scope,
       CASE WHEN COUNT_BIG(*) = COUNT_BIG(DISTINCT OrderID) THEN 1 ELSE 0 END AS unique_key,
       CASE WHEN COUNT_BIG(*) = COUNT_BIG(OrderID) THEN 1 ELSE 0 END AS nonnull_key
FROM bounded;

USE [WideWorldImportersDW];
WITH bounded AS (
    SELECT TOP (5001) [Sale Key], [Invoice Date Key], [Quantity], [Unit Price]
    FROM Fact.Sale
    WHERE [Invoice Date Key] >= '20160101' AND [Invoice Date Key] < '20160108'
), grouped AS (
    SELECT [Sale Key], [Invoice Date Key], COUNT_BIG(*) AS key_count
    FROM bounded
    GROUP BY [Sale Key], [Invoice Date Key]
)
SELECT CASE WHEN SUM(key_count) BETWEEN 1 AND 5000 THEN 1 ELSE 0 END AS in_scope,
       CASE WHEN MAX(key_count) = 1 THEN 1 ELSE 0 END AS unique_key,
       CASE WHEN MAX(CASE WHEN [Sale Key] IS NULL OR [Invoice Date Key] IS NULL THEN 1 ELSE 0 END) = 0 THEN 1 ELSE 0 END AS nonnull_key
FROM grouped;
USE [WideWorldImporters];
REVERT;
