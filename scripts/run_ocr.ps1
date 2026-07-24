param(
    [Parameter(Mandatory = $true)]
    [string]$ImagePath,

    [string]$Regex = '(?<!\d)(\d{1,6})(?!\d)',

    [int]$ZeroPadding = 6
)

$ErrorActionPreference = 'Stop'
$scriptPath = Join-Path $PSScriptRoot 'ocr_extract.py'
python $scriptPath $ImagePath --regex $Regex --zero-padding $ZeroPadding
