# waits until the whole film is filmed, then films every picture that is still missing (with a run-up). Ends "LAST PASS DONE"
$r='C:\Users\HP\Downloads\roblox_studio_short16'; Set-Location "$r\tools"
while (-not (Select-String "$r\rec\film4k_run.log" -Pattern 'ALL FILMED' -Quiet)) { Start-Sleep 2 }
& "$r\tools\film4k.ps1" -Ranges '0-4679'
Add-Content "$r\rec\film4k_run.log" ("{0:HH:mm:ss} LAST PASS DONE" -f (Get-Date)) -Encoding utf8
