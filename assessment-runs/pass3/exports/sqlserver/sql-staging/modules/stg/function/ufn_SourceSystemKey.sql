
CREATE FUNCTION stg.ufn_SourceSystemKey
(
    @SourceSystemCode           NVARCHAR(20),
    @NaturalKey                 NVARCHAR(100),
    @CollapseRegionalInstances  BIT = 1
)
RETURNS NVARCHAR(140)
WITH SCHEMABINDING
AS
BEGIN
    DECLARE @System NVARCHAR(20) = UPPER(LTRIM(RTRIM(ISNULL(@SourceSystemCode, N''))));
    DECLARE @Key    NVARCHAR(100) = UPPER(LTRIM(RTRIM(ISNULL(@NaturalKey, N''))));

    IF @Key = N'' OR @System = N''
        RETURN NULL;

    IF @CollapseRegionalInstances = 1
    BEGIN
        IF @System IN (N'ORA_ERP_NA', N'ORA_ERP_EU', N'ORA_ERP_AP')
            SET @System = N'ORA_ERP';
        IF @System = N'WWI_WEB'
            SET @System = N'WWI_OLTP';
    END;

    -- Oracle pads its numeric identifiers; the OLTP database does not.
    IF @System = N'ORA_ERP' AND @Key NOT LIKE N'%[^0-9]%'
        SET @Key = RIGHT(N'0000000000' + @Key, 10);

    -- The partner feeds have sent keys with embedded pipes since the 2013 format
    -- change; a pipe would break every downstream split, so it is escaped.
    SET @Key = REPLACE(@Key, N'|', N'/');

    RETURN @System + N'|' + @Key;
END;
