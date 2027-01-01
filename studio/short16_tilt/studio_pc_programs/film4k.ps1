# film4k.ps1 -Ranges "0-1397" : films ranges in 4K (street pass, room pass, then once more what is missing). Keeps the laptop awake only while it runs. Log rec\film4k_run.log, ends "FILMED <ranges>". Stops between takes groups when tilt_4k\hold.txt exists
param([string]$Ranges)
$S = 'C:\Users\HP\Downloads\roblox_studio_short16'; $py = "$S\venv\Scripts\python.exe"; $log = "$S\rec\film4k_run.log"
Add-Type -Namespace K -Name A -MemberDefinition '[System.Runtime.InteropServices.DllImport("kernel32.dll")]public static extern uint SetThreadExecutionState(uint f);'
[void][K.A]::SetThreadExecutionState([uint32]2147483651)
function Say($t) { Add-Content $log ("{0:HH:mm:ss} {1}" -f (Get-Date), $t) -Encoding utf8 }
Say "START $Ranges"
$pass = 0
foreach ($m in 'street', 'room', 'street', 'room') {
    if ($pass -eq 2) { $w = 0; while ((Get-ChildItem "$S\rec\film4k\r_*.mp4" | Where-Object { -not (Test-Path "$($_.FullName).done") }) -and $w -lt 300) { Start-Sleep 2; $w++ } }
    $pass++
    $l = @(foreach ($r in $Ranges -split ',') { $a, $b = $r -split '-'; $x = & $py "$S\tools\missing.py" film4k $a $b $m; if ($x) { $x } }) -join ','
    if ($l) { Say "$m : $l"; & "$S\tools\rec4k.ps1" -List $l -Dir film4k -Mode $m 2>$null | Where-Object { $_ -notmatch 'WARN' } | ForEach-Object { Say $_ }; if ((Get-Content $log -Tail 4) -match 'ERR ') { Start-Sleep 15; & "$S\tools\stopplay.ps1" 2>$null | Out-Null; Start-Sleep 5; Say 'again'; & "$S\tools\rec4k.ps1" -List $l -Dir film4k -Mode $m 2>$null | Where-Object { $_ -notmatch 'WARN' } | ForEach-Object { Say $_ } } }
}
Say "FILMED $Ranges"
[void][K.A]::SetThreadExecutionState([uint32]2147483648)
