
CREATE FUNCTION stg.ufn_StandardizePostalCode
(
    @PostalCode  NVARCHAR(40),
    @CountryCode NCHAR(2)
)
RETURNS NVARCHAR(20)
WITH SCHEMABINDING
AS
BEGIN
    DECLARE @Text   NVARCHAR(40) = UPPER(LTRIM(RTRIM(ISNULL(@PostalCode, N''))));
    DECLARE @Digits NVARCHAR(40) = N'';
    DECLARE @Index  INT = 1;
    DECLARE @Char   NCHAR(1);

    IF @Text = N'' OR @Text IN (N'NULL', N'N/A', N'00000', N'0', N'-')
        RETURN NULL;

    SET @Text = REPLACE(REPLACE(REPLACE(@Text, N'.', N''), N'  ', N' '), NCHAR(160), N'');

    -- Hand-rolled digit extraction: still here from the SQL Server 2000 version.
    WHILE @Index <= LEN(@Text)
    BEGIN
        SET @Char = SUBSTRING(@Text, @Index, 1);
        IF @Char BETWEEN N'0' AND N'9'
            SET @Digits = @Digits + @Char;
        SET @Index = @Index + 1;
    END;

    IF @CountryCode = N'US'
    BEGIN
        IF LEN(@Digits) >= 5
            RETURN LEFT(@Digits, 5);
        RETURN NULL;
    END;

    IF @CountryCode = N'CA'
    BEGIN
        SET @Text = REPLACE(@Text, N' ', N'');
        IF LEN(@Text) = 6
            RETURN LEFT(@Text, 3) + N' ' + RIGHT(@Text, 3);
        RETURN NULL;
    END;

    IF @CountryCode = N'GB'
    BEGIN
        SET @Text = REPLACE(@Text, N' ', N'');
        IF LEN(@Text) BETWEEN 5 AND 7
            RETURN LEFT(@Text, LEN(@Text) - 3) + N' ' + RIGHT(@Text, 3);
        RETURN NULL;
    END;

    IF @CountryCode = N'NL'
    BEGIN
        SET @Text = REPLACE(@Text, N' ', N'');
        IF LEN(@Text) = 6
            RETURN LEFT(@Text, 4) + N' ' + RIGHT(@Text, 2);
        RETURN NULL;
    END;

    IF @CountryCode = N'PL'
    BEGIN
        IF LEN(@Digits) = 5
            RETURN LEFT(@Digits, 2) + N'-' + RIGHT(@Digits, 3);
        RETURN NULL;
    END;

    IF @CountryCode IN (N'DE', N'FR', N'ES', N'IT', N'FI')
    BEGIN
        IF LEN(@Digits) = 5
            RETURN @Digits;
        IF LEN(@Digits) = 4                          -- leading zero lost in a spreadsheet round-trip
            RETURN N'0' + @Digits;
        RETURN NULL;
    END;

    IF @CountryCode = N'JP'
    BEGIN
        IF LEN(@Digits) = 7
            RETURN LEFT(@Digits, 3) + N'-' + RIGHT(@Digits, 4);
        RETURN NULL;
    END;

    IF @CountryCode = N'SG'
    BEGIN
        IF LEN(@Digits) = 6
            RETURN @Digits;
        IF LEN(@Digits) = 5
            RETURN N'0' + @Digits;
        RETURN NULL;
    END;

    IF @CountryCode IN (N'AU', N'NZ')
    BEGIN
        IF LEN(@Digits) = 4
            RETURN @Digits;
        IF LEN(@Digits) = 3
            RETURN N'0' + @Digits;
        RETURN NULL;
    END;

    IF @CountryCode IN (N'HK', N'MO', N'AE')         -- no postal code system in use
        RETURN NULL;

    -- Fallback: keep whatever the source sent, single-spaced.
    IF LEN(@Text) > 20
        SET @Text = LEFT(@Text, 20);

    RETURN NULLIF(LTRIM(RTRIM(@Text)), N'');
END;
