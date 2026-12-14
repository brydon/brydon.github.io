# Use a fresh x64 PowerShell 7.3+ session. Full run may use several GB of RAM.
param([ValidateRange(1,12)][int]$Workers=8,[switch]$Quick)
$ErrorActionPreference='Stop'
Add-Type -LiteralPath (Join-Path $PSScriptRoot 'Kernels.cs') -CompilerOptions /optimize
$target=Join-Path $PSScriptRoot 'rerun'
New-Item -ItemType Directory -Force -Path $target | Out-Null
$csv=Join-Path $PSScriptRoot 'residues.csv'
foreach ($job in @(@('constant',0,0),@('small',1,10),@('mid',11,13),@('high',14,14))) {
    $base,$lo,$hi=$job
    if ($Quick -and $lo -ge 11){break}
    $file="$base.csv"
    $out=Join-Path $target $file
    [Kernels]::Compute($csv,$out,$Workers,$lo,$hi)
    $a=[System.IO.File]::ReadAllLines((Join-Path $PSScriptRoot $file))
    $b=[System.IO.File]::ReadAllLines($out)
    if (($a -join '|') -cne ($b -join '|')) {throw "Mismatch in $file"}
    Write-Output "Verified $file"
    [System.GC]::Collect()
}
