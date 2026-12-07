
CREATE VIEW [Dimension].[vw_PaymentDate]
AS
SELECT
      [Date]                            AS [Payment Date Key]
    , [Date]                            AS [Payment Date]
    , [Calendar Month Number]           AS [Payment Calendar Month Number]
    , [Calendar Quarter Number]         AS [Payment Calendar Quarter Number]
    , [Calendar Year]                   AS [Payment Calendar Year]
    , [NA Fiscal Period Label]          AS [Payment NA Fiscal Period]
    , [EU Fiscal Period Label]          AS [Payment EU Fiscal Period]
    , [APAC Fiscal Period Label]        AS [Payment APAC Fiscal Period]
    , [Is Month End Close Day]          AS [Payment Is Month End Close Day]
    , [ETL Business Day Number]         AS [Payment Business Day Number]
    , [Is Reserved Member]              AS [Payment Date Is Reserved Member]
FROM [Dimension].[Date];
