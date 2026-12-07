
CREATE VIEW [Dimension].[vw_OrderTime]
AS
SELECT
      [Time Key]                        AS [Order Time Key]
    , [Time Label 24]                   AS [Order Time]
    , [Hour 24]                         AS [Order Hour]
    , [Hour Label]                      AS [Order Hour Label]
    , [Half Hour Label]                 AS [Order Half Hour]
    , [Daypart Code]                    AS [Order Daypart]
    , [Is Order Cutoff Minute]          AS [Order Is Cutoff Minute]
    , [NA Is Core Business Hour]        AS [Order NA Is Core Business Hour]
    , [EU Is Core Business Hour]        AS [Order EU Is Core Business Hour]
    , [APAC Is Core Business Hour]      AS [Order APAC Is Core Business Hour]
FROM [Dimension].[Time];
