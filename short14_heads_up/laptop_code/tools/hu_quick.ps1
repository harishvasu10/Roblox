# .\hu_quick.ps1 <name> 'a-b,c-d' [step] : only the two overlap tests (legs and bodies against things; bodies, arms and hands against each other), hits of .13 and more are printed
param([string]$name, [string]$ranges, [int]$step = 1)
$R = 'SHORT14_FOLDER'; Set-Location "$R\tools"; $py = 'C:\Python313\python.exe'
Get-CimInstance Win32_Process -Filter "Name='python.exe'" | Where-Object { $_.CommandLine -match 'hu_probe.py|hu_zfight.py|hu_legs.py' } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force -Confirm:$false }
$pics = foreach ($p in $ranges.Split(',')) { $a, $b = $p.Split('-') | ForEach-Object { [int]$_ }; for ($i = $a; $i -le $b; $i += $step) { $i } }
& $py hu_calm.py 2>$null | Select-Object -Last 1
$env:PICS = $pics -join ','; $o = & $py hu_legs.py 1 2>$null; Remove-Item Env:PICS; "legs: $(($o | Select-String '^done') -join '')"; Copy-Item "$R\look\legs.txt" "$R\look\q_${name}_legs.txt"
Get-Content "$R\look\q_${name}_legs.txt" | Where-Object { $_ -match '^(0\.(1[3-9]|[2-9])|[1-9])' -and $_ -notmatch 'R_leftW~|E_leaves~|R_frontW~|R_frontK~|R_rightK~|R_helpW~' } | ForEach-Object { $_.Substring(0, [Math]::Min(120, $_.Length)) }
$env:LIST = ($pics | ForEach-Object { "$_-$($_+1)" }) -join ','; $o = & $py hu_check.py thru 0 1 1 2>$null; Remove-Item Env:LIST; $o | Out-File "$R\look\q_${name}_thru.txt" -Encoding utf8
"thru: $(($o | Select-String '^\d+ s') -join '') $(($o | Select-String 'rror' | Select-Object -First 2) -join ' ')"; $o | Where-Object { $_ -match '^(0\.(1[3-9]|[2-9])|[1-9]\d*\.\d+ at)' } | ForEach-Object { $_.Substring(0, [Math]::Min(120, $_.Length)) }
"quick $name ready $(Get-Date -Format HH:mm:ss)"
