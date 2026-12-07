
CREATE VIEW stg.vw_ShipmentReadyForFact
AS
SELECT
    sl.ShipmentLineBusinessKey,
    s.ShipmentBusinessKey,
    s.ShipmentReference,
    s.SaleBusinessKey,
    s.CustomerBusinessKey,
    s.ShipToGeographyBusinessKey,
    s.ShipToCountryCode,
    s.ShipToPostalCodeStandardized,
    sl.SaleLineBusinessKey,
    sl.StockItemBusinessKey,
    s.CarrierCode,
    s.ServiceLevelCode,
    s.DeliveryRouteCode,
    s.ShipFromWarehouseCode,
    s.ShippedDate,
    s.ShippedDateTimeUtc,
    s.PromisedDeliveryUtc,
    COALESCE(s.DeliveredDateTimeUtc, scan.DeliveredAtUtc)   AS DeliveredDateTimeUtc,
    scan.ScanEventCount,
    scan.LastScanEventCode,
    scan.ExceptionScanCount,
    CASE
        WHEN COALESCE(s.DeliveredDateTimeUtc, scan.DeliveredAtUtc) IS NULL THEN NULL
        ELSE DATEDIFF(HOUR, s.PromisedDeliveryUtc, COALESCE(s.DeliveredDateTimeUtc, scan.DeliveredAtUtc))
    END                                                     AS DeliveryVarianceHours,
    CASE
        WHEN COALESCE(s.DeliveredDateTimeUtc, scan.DeliveredAtUtc) IS NULL THEN N'IN_TRANSIT'
        WHEN COALESCE(s.DeliveredDateTimeUtc, scan.DeliveredAtUtc) <= s.PromisedDeliveryUtc THEN N'ON_TIME'
        ELSE N'LATE'
    END                                                     AS DeliveryPerformanceCode,
    s.OnTimeDeliveryFlag,
    s.DeliveryLatencyHours,
    sl.PackageTypeCode,
    sl.ShippedQuantity,
    sl.WeightKg                                             AS ShippedWeightKg,
    sl.SerialNumberCount,
    sl.TemperatureAtLoadC,
    sl.ColdChainBreachFlag,
    s.TotalWeightKg,
    s.TotalVolumeM3,
    s.FreightChargeAmount,
    s.FreightCurrencyCode,
    s.FreightChargeAmountUsd,
    s.CustomsRequiredFlag,
    s.CustomsDeclarationRef,
    s.ShipmentStatusCode,
    sl.LineStatusCode,
    s.RegionCode,
    sl.BatchId,
    sl.PackageExecutionId
FROM stg.ShipmentLine AS sl
INNER JOIN stg.Shipment AS s
    ON  s.ShipmentBusinessKey = sl.ShipmentBusinessKey
    AND s.BatchId             = sl.BatchId
OUTER APPLY
(
    SELECT
        MAX(CASE WHEN r.ScanEventCode IN (N'DL', N'POD', N'DEL')
                 THEN TRY_CONVERT(DATETIME2(3), r.ScanTimestampLocal, 120) END)         AS DeliveredAtUtc,
        COUNT_BIG(*)                                                                    AS ScanEventCount,
        MAX(r.ScanEventCode)                                                            AS LastScanEventCode,
        SUM(CASE WHEN NULLIF(r.ExceptionReasonCode, N'') IS NOT NULL THEN 1 ELSE 0 END) AS ExceptionScanCount
    FROM raw.FileCarrierScan AS r
    WHERE r.ShipmentReference = s.ShipmentReference
      AND r.CarrierCode       = s.CarrierCode
) AS scan
WHERE sl.DqStatusCode IN (N'PASS', N'WARN')
  AND ISNULL(s.ShipmentStatusCode, N'OPEN') <> N'CANCELLED';
