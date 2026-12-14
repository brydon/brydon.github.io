param([ValidateRange(1,8)][int]$Workers=5)
$ErrorActionPreference='Stop'
Add-Type -LiteralPath (Join-Path $PSScriptRoot 'HighTraces.cs') -CompilerOptions /optimize
$target=Join-Path $PSScriptRoot 'direct'
New-Item -ItemType Directory -Path $target -Force | Out-Null
foreach($trial in @(@(5,5),@(7,4),@(7,5),@(11,3),@(11,4),@(13,3),@(13,4))) {
    $q,$g=$trial
    $file="q$($q)g$($g).csv"
    [HighTraces]::new($q,$g,$Workers).Run((Join-Path $target $file))
    [System.GC]::Collect()
}
