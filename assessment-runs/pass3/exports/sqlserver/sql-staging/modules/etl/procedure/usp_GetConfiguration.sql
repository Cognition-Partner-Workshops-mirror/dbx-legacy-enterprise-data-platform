
CREATE PROCEDURE etl.usp_GetConfiguration
(
    @ConfigurationKey   NVARCHAR(100),
    @EnvironmentCode    NVARCHAR(10) = NULL,
    @ConfigurationValue NVARCHAR(500) OUTPUT
)
AS
BEGIN
    SET NOCOUNT ON;

    SET @EnvironmentCode = ISNULL(@EnvironmentCode,
                                  etl.ufn_GetConfigurationValue(N'EnvironmentCode', N'ALL'));

    SET @ConfigurationValue = etl.ufn_GetConfigurationValue(@ConfigurationKey, ISNULL(@EnvironmentCode, N'DEV'));

    IF @ConfigurationValue IS NULL
    BEGIN
        DECLARE @msg NVARCHAR(400) =
            CONCAT(N'Configuration key ', @ConfigurationKey, N' is not defined for environment ',
                   ISNULL(@EnvironmentCode, N'(unknown)'), N'.');
        THROW 51020, @msg, 1;
    END;

    SELECT @ConfigurationValue AS ConfigurationValue;

    RETURN 0;
END;
