
CREATE FUNCTION etl.ufn_GetConfigurationValue
(
    @ConfigurationKey NVARCHAR(100),
    @EnvironmentCode  NVARCHAR(10)
)
RETURNS NVARCHAR(500)
AS
BEGIN
    DECLARE @Value NVARCHAR(500);

    SELECT TOP (1) @Value = c.ConfigurationValue
    FROM etl.Configuration AS c
    WHERE c.ConfigurationKey = @ConfigurationKey
      AND c.EnvironmentCode IN (@EnvironmentCode, N'ALL')
      AND c.IsSensitive = 0
    ORDER BY CASE WHEN c.EnvironmentCode = @EnvironmentCode THEN 0 ELSE 1 END;

    RETURN @Value;
END;
