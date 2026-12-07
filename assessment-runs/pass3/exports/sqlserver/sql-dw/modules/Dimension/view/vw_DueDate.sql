
CREATE VIEW [Dimension].[vw_DueDate]
AS
SELECT
      [Date]                            AS [Due Date Key]
    , [Date]                            AS [Due Date]
    , [Day of Week]                     AS [Due Day of Week]
    , [Calendar Month Number]           AS [Due Calendar Month Number]
    , [Calendar Year]                   AS [Due Calendar Year]
    , [NA Fiscal Period Label]          AS [Due NA Fiscal Period]
    , [EU Fiscal Period Label]          AS [Due EU Fiscal Period]
    , [APAC Fiscal Period Label]        AS [Due APAC Fiscal Period]
    , [NA Is Trading Day]               AS [Due NA Is Trading Day]
    , [EU Is Trading Day]               AS [Due EU Is Trading Day]
    , [APAC Is Trading Day]             AS [Due APAC Is Trading Day]
    , [Is Reserved Member]              AS [Due Date Is Reserved Member]
FROM [Dimension].[Date];
