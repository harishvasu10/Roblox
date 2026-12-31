# .\hu_tests.ps1 <name> '<first>-<last>,...' [step for legs]   all tests of one part of the film on EVERY picture, results in look\t_<name>_*.txt
param([string]$name, [string]$ranges, [int]$step = 1)
$ErrorActionPreference = 'Continue'; $R = 'SHORT14_FOLDER'; Set-Location "$R\tools"; $py = 'C:\Python313\python.exe'
$all = foreach ($p in $ranges.Split(',')) { $a, $b = $p.Split('-') | ForEach-Object { [int]$_ }; $a..$b }
$pics = @($all | Where-Object { ($_ % $step) -eq 0 }); $few = @($all | Where-Object { ($_ % 5) -eq 0 }); $zf = @($all | Where-Object { ($_ % 25) -eq 0 })
function Wait-Memory { & $py hu_calm.py 2>$null | Select-Object -Last 1; for ($z = 0; $z -lt 24 -and (Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory -lt 1.9MB; $z++) { Start-Sleep 5 } }
function Try-Job([string]$out, [string]$okText, [scriptblock]$job) { for ($n = 0; $n -lt 4; $n++) { Wait-Memory; & $job 2>$null | ForEach-Object { "$_" } | Out-File $out -Encoding utf8; if (Select-String $out -Pattern $okText -Quiet) { "$(Get-Date -Format HH:mm:ss) $out ok"; return } ; "$(Get-Date -Format HH:mm:ss) $out again: $((Get-Content $out -Tail 1))" } }
"$name : $($all.Count) pictures"
$env:PICS = $pics -join ','; Try-Job "$R\look\t_${name}_legs_log.txt" '^done' { & $py hu_legs.py 1 }; Remove-Item Env:PICS; Copy-Item "$R\look\legs.txt" "$R\look\t_${name}_legs.txt"
$env:LIST = ($ranges.Split(',') | ForEach-Object { $a, $b = $_.Split('-') | ForEach-Object { [int]$_ }; for ($i = $a; $i -le $b; $i += $step) { if ($step -eq 1) { "$a-$($b + 1)"; break } else { "$i-$($i + 1)" } } }) -join ','
Try-Job "$R\look\t_${name}_thru.txt" '^\d+ s' { & $py hu_check.py thru 0 1 1 }; Remove-Item Env:LIST
Try-Job "$R\look\t_${name}_wall.txt" 'WALLS DONE' { & $py hu_probe.py ($few -join ',') "$R\look\camwall.luau"; if ($LASTEXITCODE -eq 0) { 'WALLS DONE' } }
Try-Job "$R\look\t_${name}_zf.txt" '^TOTAL' { & $py hu_zfight.py ($zf -join ',') }
"tests of $name ready $(Get-Date -Format HH:mm:ss)"
