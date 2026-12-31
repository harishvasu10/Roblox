# waits until the running 4K part has ended, then tests Sam's house. Films nothing in 4K.
$R = 'SHORT14_FOLDER'; Set-Location "$R\tools"; $py = 'C:\Python313\python.exe'
while (-not (Test-Path "$R\film\k4\00770.jpg")) { Start-Sleep 3 }; [IO.File]::WriteAllText("$R\look\stop_4k", "gap2")
while ((Test-Path "$R\look\k4.lock") -or (Get-CimInstance Win32_Process -Filter "Name='python.exe'" | Where-Object { $_.CommandLine -match "hu_4k|hu_recp" })) { Start-Sleep 2 }
"4K part ended $(Get-Date -Format HH:mm:ss)"; Remove-Item "$R\look\stop_4k" -ErrorAction SilentlyContinue
& $py hu_calm.py 2>$null | Select-Object -Last 1; & $py hu_fr_dump.py 3215-3406 | Select-Object -Last 1; & $py hu_fr_solve.py > "$R\look\fr\solve.txt"; Select-String "$R\look\fr\solve.txt" -Pattern '^\s*(3215|3248|3292|3342)' | ForEach-Object Line
.\hu_quick.ps1 sam1 '2565-2871,2933-3437,3482-3541' 3
.\hu_quick.ps1 sam2 '3711-4361,4436-4603' 3
$env:MIN = '4'; & $py hu_calm.py 2>$null | Select-Object -Last 1; & $py hu_probe.py (((3248..3406 + 3482..3541 + 3823..4361 + 4436..4603) | Where-Object { $_ % 4 -eq 0 }) -join ',') "$R\look\win.luau" | Out-File "$R\look\o_win.txt" -Encoding utf8; Remove-Item Env:MIN; "window $((Get-Content "$R\look\o_win.txt").Count) lines $(Get-Date -Format HH:mm:ss)"
$env:PAR = '1'; $env:STILL = '1'; $env:SMALL = '1'
foreach ($g in @('2616-2616,2640-2640,2660-2660,2845-2845,3012-3012,3040-3040,3180-3180', '3218-3218,3232-3232,3244-3244,3275-3275,3312-3312,3330-3330,3344-3344,3355-3355', '3396-3396,3520-3520,3740-3740,3800-3800,3900-3900,3955-3955,4010-4010,4050-4050', '4100-4100,4150-4150,4200-4200,4260-4260,4330-4330,4460-4460,4510-4510,4570-4570')) { $env:LIST = $g; & $py -u hu_recp.py 0 0 sam_a 960 .2 6 2>$null | Select-String 'rror|pictures in|no picture' | ForEach-Object { $_.Line.Substring(0, [Math]::Min(250, $_.Line.Length)) } }
Remove-Item Env:STILL, Env:SMALL, Env:LIST; "GAP2 DONE $(Get-Date -Format HH:mm:ss)"