# Use 64-bit PowerShell 7. Outputs go to a separate folder next to the script.
param([ValidateRange(1,8)][int]$Workers = 5)
$ErrorActionPreference = 'Stop'
$folder = Join-Path $PSScriptRoot 'rerun'
New-Item -ItemType Directory -Force -Path $folder | Out-Null
if (-not ('HighTraces' -as [type])) {
    Add-Type -LiteralPath (Join-Path $PSScriptRoot 'HighTraces.cs') -CompilerOptions '/optimize'
}
foreach ($entry in @(@(3,6),@(5,5),@(3,8),@(5,6))) {
    $q,$g = $entry
    $file = "q$($q)g$($g).csv"
    $out = Join-Path $folder $file
    [HighTraces]::new($q,$g,$Workers).Run($out)
    $ref = Join-Path $PSScriptRoot $file
    $a = [System.IO.File]::ReadAllLines($ref)
    $b = [System.IO.File]::ReadAllLines($out)
    if (($a -join '|') -cne ($b -join '|')) { throw "Mismatch in $file" }
    Write-Output "Verified $file"
    [System.GC]::Collect()
}
