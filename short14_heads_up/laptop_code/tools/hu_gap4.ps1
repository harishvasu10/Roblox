$R='SHORT14_FOLDER'; Set-Location "$R\tools"; $py='C:\Python313\python.exe'
while (-not (Select-String -Path 'HOME_FOLDER\AppData\Local\Temp\claude\baddaab88a6eb939\e77c0d42-f479-40b6-8b19-1b06b6bee353\tasks\budkmthph.output' -Pattern 'GAP3 TESTS DONE' -Quiet)) { Start-Sleep 1 }
.\hu_fresh.ps1 before_0321 | Select-Object -Last 3; "FRESH $(Get-Date -Format HH:mm:ss)"
& $py hu_probe.py 3980,4590 "$R\look\tunewin.luau" 2>&1 | Tee-Object "$R\look\o_tunewin.txt"
& $py hu_probe.py ((10015..10078 | Where-Object { $_ % 3 -eq 0 }) -join ',') "$R\look\fly.luau" 2>&1 | Tee-Object "$R\look\o_fly.txt"; "PROBES DONE $(Get-Date -Format HH:mm:ss)"
.\hu_quick.ps1 sam1a '2565-2871,2933-3214' 4
.\hu_quick.ps1 fix4 '2337-2426,3706-3712,3789-3795,4305-4316' 3
if (Test-Path "$R\look\stop_4k") { Remove-Item "$R\look\stop_4k" }
"FILM $(Get-Date -Format HH:mm:ss)"; & $py -u hu_4k.py go 1098-1203,1360-1833,1834-2336,3438-3481,3542-3710,4604-4860 2>&1 | ForEach-Object { "$_".Substring(0,[Math]::Min(200,"$_".Length)) }
"FILM ENDED $(Get-Date -Format HH:mm:ss)"