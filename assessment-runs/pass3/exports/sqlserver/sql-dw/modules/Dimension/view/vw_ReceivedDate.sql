
CREATE VIEW [Dimension].[vw_ReceivedDate]
AS
SELECT
      [Date]                            AS [Received Date Key]
    , [Date]                            AS [Received Date]
    , [Day of Week]                     AS [Received Day of Week]
    , [Calendar Month Number]           AS [Received Calendar Month Number]
    , [Calendar Year]                   AS [Received Calendar Year]
    , [NA Fiscal Period Label]          AS [Received NA Fiscal Period]
    , [EU Fiscal Period Label]          AS [Received EU Fiscal Period]
    , [APAC Fiscal Period Label]        AS [Received APAC Fiscal Period]
    , [NA Is Trading Day]               AS [Received NA Is Trading Day]
    , [Is Reserved Member]              AS [Received Date Is Reserved Member]
FROM [Dimension].[Date];
