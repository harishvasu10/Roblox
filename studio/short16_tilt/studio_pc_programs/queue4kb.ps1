# queue4kb.ps1 : after part 1398-2648: loads the strap repair (place16), sets the two takes with flashing straps aside and films them again together with the rest
$r='C:\Users\HP\Downloads\roblox_studio_short16'; $py="$r\venv\Scripts\python.exe"; $log="$r\rec\queue4kb.log"; function Say($t){ Add-Content $log ("{0:HH:mm:ss} {1}" -f (Get-Date),$t) -Encoding utf8 }
Say WAIT
while (-not (Select-String "$r\rec\film4k_run.log" -Pattern 'FILMED 1398-2648' -Quiet)) { Start-Sleep -Milliseconds 700 }
foreach($x in (Get-CimInstance Win32_Process -Filter "Name='powershell.exe'" | Where-Object { $_.CommandLine -match '-File .*queue4k\.ps1' })){ Stop-Process -Id $x.ProcessId -Force; Say "first queue stopped $($x.ProcessId)" }
Start-Sleep 2; Set-Location "$r\tools"; Say (& $py patch27.py)
$ok=$false; foreach($try in 1..3){ $o=(& "$r\tools\start16.ps1" 2>$null) -join ' | '; if($o -match 'film ready' -and $o -notmatch 'ERR'){ $ok=$true; break }; Say "load $try failed: $o"; Start-Sleep 10 }
if(-not $ok){ Say 'STOP, not loaded'; exit }
Say 'loaded'; & "$r\tools\save.ps1" 2>$null | Select-Object -Last 1 | ForEach-Object { Say $_ }
$d="$r\rec\film4k_straps_0420"; [void](New-Item -ItemType Directory -Force $d)
foreach($n in (565..738)+(890..1059)){ $f="$r\rec\film4k\{0:0000}.jpg" -f $n; if(Test-Path $f){ Move-Item $f $d } }
foreach($n in '0560','0700','0840','0980'){ foreach($f in "$r\tilt_4k\cap\c_$n.mp4","$r\tilt_4k\q\q_$n.mp4"){ if(Test-Path $f){ Move-Item $f $d } } }
Say 'set aside'
foreach ($a in '565-738,890-1059', '2649-3647', '3648-4679') { & "$r\tools\film4k.ps1" -Ranges $a; Start-Sleep 5 }
Say 'ALL FILMED'; Add-Content "$r\rec\film4k_run.log" ("{0:HH:mm:ss} ALL FILMED" -f (Get-Date)) -Encoding utf8
