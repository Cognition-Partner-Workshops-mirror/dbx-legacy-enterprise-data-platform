
CREATE VIEW [Dimension].[vw_DeliveryDate]
AS
SELECT
      [Date]                            AS [Delivery Date Key]
    , [Date]                            AS [Delivery Date]
    , [Day of Week]                     AS [Delivery Day of Week]
    , [Calendar Month Number]           AS [Delivery Calendar Month Number]
    , [Calendar Year]                   AS [Delivery Calendar Year]
    , [NA Fiscal Week Label]            AS [Delivery NA Fiscal Week]
    , [EU ISO Week Label]               AS [Delivery EU ISO Week]
    , [APAC Fiscal Period Label]        AS [Delivery APAC Fiscal Period]
    , [NA Is Trading Day]               AS [Delivery NA Is Trading Day]
    , [EU Is Trading Day]               AS [Delivery EU Is Trading Day]
    , [APAC Is Trading Day]             AS [Delivery APAC Is Trading Day]
    , [Is Reserved Member]              AS [Delivery Date Is Reserved Member]
FROM [Dimension].[Date];
