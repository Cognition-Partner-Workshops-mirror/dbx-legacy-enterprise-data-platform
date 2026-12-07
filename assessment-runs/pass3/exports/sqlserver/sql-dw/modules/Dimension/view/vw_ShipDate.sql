
CREATE VIEW [Dimension].[vw_ShipDate]
AS
SELECT
      [Date]                            AS [Ship Date Key]
    , [Date]                            AS [Ship Date]
    , [Day of Week]                     AS [Ship Day of Week]
    , [Calendar Month Number]           AS [Ship Calendar Month Number]
    , [Calendar Year]                   AS [Ship Calendar Year]
    , [NA Fiscal Week Label]            AS [Ship NA Fiscal Week]
    , [EU ISO Week Label]               AS [Ship EU ISO Week]
    , [APAC Fiscal Period Label]        AS [Ship APAC Fiscal Period]
    , [NA Is Trading Day]               AS [Ship NA Is Trading Day]
    , [EU Is Trading Day]               AS [Ship EU Is Trading Day]
    , [APAC Is Trading Day]             AS [Ship APAC Is Trading Day]
    , [Is Weekend NA]                   AS [Ship Is Weekend NA]
    , [Is Reserved Member]              AS [Ship Date Is Reserved Member]
FROM [Dimension].[Date];
