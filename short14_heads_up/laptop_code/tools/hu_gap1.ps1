# waits until the running 4K part has ended (look\k4.lock gone), then tests what was changed after the last test and searches the arm positions. Films nothing.
$R = 'SHORT14_FOLDER'; Set-Location "$R\tools"; $py = 'C:\Python313\python.exe'
while (Test-Path "$R\look\k4.lock") { Start-Sleep 3 }
"4K part ended $(Get-Date -Format HH:mm:ss)"; Remove-Item "$R\look\stop_4k" -ErrorAction SilentlyContinue
.\hu_tests.ps1 reA '91-700,749-1026' 2
$env:MIN = '6'
& $py hu_calm.py 2>$null | Select-Object -Last 1; & $py hu_probe.py 3366 "$R\look\tune98.luau" | Out-File "$R\look\o_tune98.txt" -Encoding utf8; "tune98 $(Get-Date -Format HH:mm:ss)"
foreach ($q in @('4892', '5001', '5092', '737', (((10015..10090 | Where-Object { $_ % 4 -eq 0 -or $_ -eq 10090 }) -join ',')))) { & $py hu_calm.py 2>$null | Select-Object -Last 1; & $py hu_probe.py $q "$R\look\tune2.luau" | Out-File "$R\look\o_tune2_$($q.Substring(0,[Math]::Min(5,$q.Length))).txt" -Encoding utf8; "tune2 $($q.Substring(0,[Math]::Min(5,$q.Length))) $(Get-Date -Format HH:mm:ss)" }
Remove-Item Env:MIN; "GAP DONE $(Get-Date -Format HH:mm:ss)"
