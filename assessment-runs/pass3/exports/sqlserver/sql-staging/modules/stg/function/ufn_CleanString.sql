
CREATE FUNCTION stg.ufn_CleanString
(
    @Value          NVARCHAR(4000),
    @UpperCaseFlag  BIT = 0
)
RETURNS NVARCHAR(4000)
WITH SCHEMABINDING
AS
BEGIN
    DECLARE @Result NVARCHAR(4000) = @Value;

    IF @Result IS NULL
        RETURN NULL;

    -- Control characters that survive the flat-file extracts.
    SET @Result = REPLACE(@Result, NCHAR(9),  N' ');
    SET @Result = REPLACE(@Result, NCHAR(10), N' ');
    SET @Result = REPLACE(@Result, NCHAR(13), N' ');
    SET @Result = REPLACE(@Result, NCHAR(0),  N'');
    SET @Result = REPLACE(@Result, NCHAR(160), N' ');   -- non-breaking space from the web feed

    -- Collapse runs of spaces without a loop: the classic three-replace trick.
    SET @Result = REPLACE(REPLACE(REPLACE(@Result, N' ', N'<~>'), N'><', N''), N'<~>', N' ');
    SET @Result = LTRIM(RTRIM(@Result));

    IF @Result = N''
        RETURN NULL;

    IF UPPER(@Result) IN (N'NULL', N'N/A', N'NA', N'?', N'-', N'UNKNOWN', N'.')
        RETURN NULL;

    IF @UpperCaseFlag = 1
        SET @Result = UPPER(@Result);

    RETURN @Result;
END;
