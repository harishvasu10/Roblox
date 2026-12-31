# .\hu_repair.ps1 '291,1091' : puts these old pieces aside (final\seg_old), makes them again from the pictures, joins into film\joined.mp4
param([string]$pieces)
$base = 'SHORT14_FOLDER'
New-Item -ItemType Directory -Force "$base\final\seg_old" | Out-Null
foreach ($q in $pieces.Split(',')) { $n = 's_{0:d5}.mp4' -f [int]$q; if (Test-Path "$base\final\seg\$n") { Move-Item "$base\final\seg\$n" "$base\final\seg_old\$(Get-Date -Format HHmmss)_$n" } }
& "$base\tools\hu_finish.ps1" -keep
exit $LASTEXITCODE
