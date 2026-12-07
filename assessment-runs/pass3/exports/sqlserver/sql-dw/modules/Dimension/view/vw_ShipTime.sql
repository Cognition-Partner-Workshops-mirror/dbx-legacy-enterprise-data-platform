
CREATE VIEW [Dimension].[vw_ShipTime]
AS
SELECT
      [Time Key]                        AS [Ship Time Key]
    , [Time Label 24]                   AS [Ship Time]
    , [Hour 24]                         AS [Ship Hour]
    , [Hour Label]                      AS [Ship Hour Label]
    , [Daypart Code]                    AS [Ship Daypart]
    , [NA Shift Code]                   AS [Ship NA Shift]
    , [EU Shift Code]                   AS [Ship EU Shift]
    , [APAC Shift Code]                 AS [Ship APAC Shift]
    , [Is Batch Window]                 AS [Ship Is Batch Window]
FROM [Dimension].[Time];
