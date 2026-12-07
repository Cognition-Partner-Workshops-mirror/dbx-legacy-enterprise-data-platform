
CREATE FUNCTION stg.ufn_SafeDecimal
(
    @Value            NVARCHAR(100),
    @DecimalSeparator NCHAR(1) = N'.'
)
RETURNS DECIMAL(19,6)
WITH SCHEMABINDING
AS
BEGIN
    DECLARE @Text       NVARCHAR(100) = UPPER(LTRIM(RTRIM(ISNULL(@Value, N''))));
    DECLARE @IsNegative BIT = 0;

    IF @Text = N'' OR @Text IN (N'NULL', N'N/A', N'-', N'.')
        RETURN NULL;

    IF LEFT(@Text, 1) = N'(' AND RIGHT(@Text, 1) = N')'
    BEGIN
        SET @IsNegative = 1;
        SET @Text = SUBSTRING(@Text, 2, LEN(@Text) - 2);
    END;

    IF RIGHT(@Text, 2) = N'CR'
    BEGIN
        SET @IsNegative = 1;
        SET @Text = LEFT(@Text, LEN(@Text) - 2);
    END
    ELSE IF RIGHT(@Text, 2) = N'DR'
        SET @Text = LEFT(@Text, LEN(@Text) - 2);

    IF RIGHT(@Text, 1) = N'-'
    BEGIN
        SET @IsNegative = 1;
        SET @Text = LEFT(@Text, LEN(@Text) - 1);
    END;

    IF LEFT(@Text, 1) = N'-'
    BEGIN
        SET @IsNegative = 1;
        SET @Text = SUBSTRING(@Text, 2, LEN(@Text) - 1);
    END;

    SET @Text = REPLACE(REPLACE(REPLACE(@Text, N' ', N''), NCHAR(160), N''), N'+', N'');
    SET @Text = REPLACE(REPLACE(@Text, N'$', N''), N'%', N'');

    IF @DecimalSeparator = N','
    BEGIN
        SET @Text = REPLACE(@Text, N'.', N'');      -- '.' is the group separator in this shape
        SET @Text = REPLACE(@Text, N',', N'.');
    END
    ELSE
        SET @Text = REPLACE(@Text, N',', N'');

    IF @Text = N'' OR @Text LIKE N'%[^0-9.]%'
        RETURN NULL;

    DECLARE @Result DECIMAL(19,6) = TRY_CONVERT(DECIMAL(19,6), @Text);

    IF @Result IS NULL
        RETURN NULL;

    RETURN CASE WHEN @IsNegative = 1 THEN -@Result ELSE @Result END;
END;
