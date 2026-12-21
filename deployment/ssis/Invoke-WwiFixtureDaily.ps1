[CmdletBinding()]
param(
    [Parameter(Mandatory)][string] $Server,
    [Parameter(Mandatory)][string] $Folder,
    [Parameter(Mandatory)][string] $StagingDatabase,
    [Parameter(Mandatory)][string] $LogPath,
    [string] $BusinessDate = ((Get-Date).ToUniversalTime().AddDays(-1).ToString('yyyy-MM-dd'))
)

$ErrorActionPreference = 'Stop'
$env:WWI_ENVIRONMENT = 'DEV'
$env:SSIS_SERVER = $Server
$env:SSIS_FOLDER = $Folder
$env:SSIS_ENVIRONMENT = $Folder
$env:SQLSERVER_HOST = $Server
$env:SQLSERVER_PORT = '1433'
$env:SQLSERVER_STAGING_DB = $StagingDatabase

$global:LASTEXITCODE = 0
& (Join-Path $PSScriptRoot 'Invoke-EstateOrchestration.ps1') -Root Master_Daily_ETL `
    -BusinessDate $BusinessDate -LogPath $LogPath -IntegratedSecurity -SqlOnlyFixture
exit $LASTEXITCODE
