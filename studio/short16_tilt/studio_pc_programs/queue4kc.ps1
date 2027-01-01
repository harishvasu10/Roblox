# films the repaired spots again, then the rest of the film; the older pictures and pieces go to a dated folder
$r='C:\Users\HP\Downloads\roblox_studio_short16'; Set-Location "$r\tools"
function Say($t){ Add-Content "$r\rec\queue4kb.log" ("{0:HH:mm:ss} {1}" -f (Get-Date), $t) -Encoding utf8 }
Say 'QUEUE C'; & "$r\tools\save.ps1" 2>$null | Select-Object -Last 1 | ForEach-Object { Say $_ }
$d="$r\rec\film4k_hands_0503"; [void](New-Item -ItemType Directory -Force $d)
foreach($n in 2436..2568){ $f="$r\rec\film4k\{0:0000}.jpg" -f $n; if(Test-Path $f){ Move-Item $f $d } }
foreach($n in '2371','2521'){ foreach($f in "$r\tilt_4k\cap\c_$n.mp4","$r\tilt_4k\q\q_$n.mp4"){ if(Test-Path $f){ Move-Item $f $d } } }
Say 'set aside'
foreach ($a in '565-738,890-1059,2436-2568', '2649-3647', '3648-4679') { & "$r\tools\film4k.ps1" -Ranges $a; Start-Sleep 5 }
Say 'ALL FILMED'; Add-Content "$r\rec\film4k_run.log" ("{0:HH:mm:ss} ALL FILMED" -f (Get-Date)) -Encoding utf8
