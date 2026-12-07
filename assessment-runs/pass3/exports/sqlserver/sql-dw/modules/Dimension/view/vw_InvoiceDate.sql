
CREATE VIEW [Dimension].[vw_InvoiceDate]
AS
SELECT
      [Date]                            AS [Invoice Date Key]
    , [Date]                            AS [Invoice Date]
    , [Day]                             AS [Invoice Day]
    , [Month]                           AS [Invoice Month]
    , [Calendar Month Number]           AS [Invoice Calendar Month Number]
    , [Calendar Quarter Number]         AS [Invoice Calendar Quarter Number]
    , [Calendar Year]                   AS [Invoice Calendar Year]
    , [NA Fiscal Period Label]          AS [Invoice NA Fiscal Period]
    , [NA Is Period End]                AS [Invoice NA Is Period End]
    , [EU Fiscal Period Label]          AS [Invoice EU Fiscal Period]
    , [EU VAT Return Period Label]      AS [Invoice EU VAT Return Period]
    , [APAC Fiscal Period Label]        AS [Invoice APAC Fiscal Period]
    , [APAC GST Return Period Label]    AS [Invoice APAC GST Return Period]
    , [Is Month End Close Day]          AS [Invoice Is Month End Close Day]
    , [ETL Business Day Number]         AS [Invoice Business Day Number]
    , [Is Reserved Member]              AS [Invoice Date Is Reserved Member]
FROM [Dimension].[Date];
