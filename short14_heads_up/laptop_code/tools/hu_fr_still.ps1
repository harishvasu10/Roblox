# .\hu_fr_still.ps1 <folder> <first clip> <last clip>  or  .\hu_fr_still.ps1 <folder> 'n,n,n' : first, middle, last picture of clips, without markers for the film
param($dir, $a, $b)
$py = 'C:\Python313\python.exe'; $code = "import sys; sys.argv=['x']; from hu_sheet3 import three, C; import json; w='$a'; n=[int(x) for x in w.split(',')] if ',' in w or '$b'=='' else range(int(w), int('$b' or 0)+1); print(' '.join(str(f) for c in C if c['n'] in n for f in three(c)))"
$L = @((& $py -c $code).Trim().Split(' ')); Remove-Item Env:SMALL -EA SilentlyContinue
$left = $null; $N = if ($env:GROUP) { [int]$env:GROUP } else { 18 }
for ($k = 0; $k -lt 4; $k++) { $left = @($L | Where-Object { -not (Test-Path "..\film\$dir\$('{0:d5}' -f [int]$_).jpg") }); if (-not $left.Count) { break }
  if ($k) { & $py hu_calm.py | Select-Object -Last 1; Start-Sleep 20 }
  # street, small rooms and Sam's house need the small textures, the school the big ones: separate runs
  $small = @($left | Where-Object { $f = [int]$_; ($f -ge 1027 -and $f -le 1097) -or ($f -ge 1204 -and $f -le 1286) -or ($f -ge 2337 -and $f -le 3437) -or ($f -ge 3482 -and $f -le 3541) -or ($f -ge 3711 -and $f -le 4603) })
  $big = @($left | Where-Object { $small -notcontains $_ })
  foreach ($set in 'big', 'small') { $w = if ($set -eq 'big') { $big } else { $small }; if (-not $w.Count) { continue }; if ($set -eq 'small') { $env:SMALL = '1' } else { Remove-Item Env:SMALL -EA SilentlyContinue }
  for ($i = 0; $i -lt $w.Count; $i += $N) { $q = $w[$i..([Math]::Min($i + $N - 1, $w.Count - 1))]
    if ((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory -lt 2.3MB) { & $py hu_calm.py 2>$null | Select-Object -Last 1; for ($z = 0; $z -lt 12 -and (Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory -lt 1.9MB; $z++) { Start-Sleep 5 } }
    $env:PAR = '1'; $env:STILL = '1'; $env:LIST = (@($q) | ForEach-Object { "$_-$_" }) -join ','
    & $py -u hu_recp.py 0 0 $dir 960 .2 6 2>$null | Tee-Object ..\look\still_log.txt | Where-Object { $_ -match 'STUDIO SAYS start: (?!Success \| end)|no picture|^guard: low' } | ForEach-Object { "$(Get-Date -Format HH:mm:ss) $set $($q[0]).. $("$_".Substring(0,[Math]::Min(150,"$_".Length)))" } } } }
Remove-Item Env:SMALL -EA SilentlyContinue
Remove-Item Env:STILL, Env:LIST -EA SilentlyContinue
"have $((Get-ChildItem "..\film\$dir\*.jpg").Count)"
