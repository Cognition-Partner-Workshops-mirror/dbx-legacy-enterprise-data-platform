CREATE VIEW etl.vw_RecentErrors
AS
SELECT TOP (1000)
       e.ErrorLogId,
       e.BatchId,
       e.PackageExecutionId,
       pe.PackageName,
       e.ErrorSeverity,
       e.SourceName,
       e.ProcedureName,
       e.ErrorDescription,
       e.LoggedAtUtc
FROM etl.ErrorLog AS e
LEFT JOIN etl.PackageExecution AS pe
       ON pe.PackageExecutionId = e.PackageExecutionId
ORDER BY e.LoggedAtUtc DESC;
