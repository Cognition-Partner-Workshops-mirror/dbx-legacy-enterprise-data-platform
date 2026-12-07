
CREATE VIEW stg.vw_CustomerReadyForDimension
AS
SELECT
    c.CustomerBusinessKey,
    c.SourceSystemCode,
    c.SourceCustomerId,
    c.OltpCustomerId,
    c.ErpCustomerNumber,
    c.CustomerName,
    ISNULL(c.CustomerNameStandardized, c.CustomerName)  AS CustomerNameConformed,
    c.CustomerLegalName,
    c.ParentCustomerBusinessKey,
    c.BuyingGroupName,
    c.CustomerCategoryCode,
    c.CustomerStatusCode,
    c.CreditLimitAmountUsd,
    c.CreditRatingCode,
    c.PaymentTermsCode,
    c.StandardTermsNetDays,
    CASE
        WHEN c.RegionCode = N'EU' AND ISNULL(c.MarketingConsentFlag, 0) = 0 THEN NULL
        ELSE c.TaxRegistrationNumber
    END                                                 AS TaxRegistrationNumber,
    c.RegionCode,
    c.PrimaryCountryCode,
    c.SalespersonBusinessKey,
    a.AddressBusinessKey                                AS PrimaryAddressBusinessKey,
    a.CityNameStandardized                              AS PrimaryCityName,
    a.StateProvinceCode                                 AS PrimaryStateProvinceCode,
    a.PostalCodeStandardized                            AS PrimaryPostalCode,
    a.GeographyBusinessKey                              AS PrimaryGeographyBusinessKey,
    CASE
        WHEN c.RegionCode = N'EU' AND ISNULL(c.MarketingConsentFlag, 0) = 0 THEN CONVERT(BIT, 1)
        WHEN c.RetentionExpiryDate IS NOT NULL AND c.RetentionExpiryDate < CONVERT(DATE, SYSUTCDATETIME()) THEN CONVERT(BIT, 1)
        ELSE CONVERT(BIT, 0)
    END                                                 AS SuppressMarketingAttributesFlag,
    c.MarketingConsentFlag,
    c.RetentionClassCode,
    c.RetentionExpiryDate,
    c.AccountOpenedDate,
    c.LastActivityDate,
    c.RowHash,
    c.ChangeHash,
    c.BatchId,
    c.PackageExecutionId,
    c.LoadedAtUtc
FROM stg.Customer AS c
LEFT JOIN stg.CustomerAddress AS a
    ON  a.CustomerBusinessKey = c.CustomerBusinessKey
    AND a.BatchId             = c.BatchId
    AND a.IsPrimaryAddress    = 1
WHERE c.IsSurvivorRow = 1
  AND c.DqStatusCode IN (N'PASS', N'WARN');
