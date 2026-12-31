$R='SHORT14_FOLDER'; Set-Location "$R\tools"; $py='C:\Python313\python.exe'
while (-not (Test-Path "$R\film\k4\01400.jpg")) { Start-Sleep 3 }; [IO.File]::WriteAllText("$R\look\stop_4k", "gap5")
while ((Test-Path "$R\look\k4.lock") -or (Get-CimInstance Win32_Process -Filter "Name='python.exe'" | Where-Object { $_.CommandLine -match 'hu_4k|hu_recp' })) { Start-Sleep 1 }
"PART ENDED $(Get-Date -Format HH:mm:ss)"
& $py hu_probe.py 3971 "$R\look\win2.luau" 2>&1 | Select-Object -Last 12
& $py hu_fr_dump.py 3215-3406 | Select-Object -Last 1; & $py hu_fr_solve.py > "$R\look\fr\solve.txt"; Select-String -Path "$R\look\fr\solve.txt" -Pattern '^3(2|3|4)\d\d-' | ForEach-Object { $_.Line }
.\hu_quick.ps1 op '10010-10090' 2
.\hu_quick.ps1 samx '3224-3345,3949-4026,4529-4603' 3
$env:PAR='1'; $env:STILL='1'; $env:SMALL='1'
$env:LIST='3240-3245,2806-2811,3005-3010'; & $py -u hu_recp.py 0 0 flk2 960 .2 6 2>$null | Select-Object -Last 1
$env:LIST='2618-2623,3060-3065,3262-3267'; & $py -u hu_recp.py 0 0 flk2 960 .2 6 2>$null | Select-Object -Last 1
$env:LIST='3300-3300,3330-3330,3344-3344,3976-3976,3990-3990,4590-4590'; & $py -u hu_recp.py 0 0 fix5 960 .2 6 2>$null | Select-Object -Last 1; Remove-Item Env:SMALL
$env:LIST='10024-10024,10058-10058,10068-10068,10074-10074,10080-10080'; & $py -u hu_recp.py 0 0 fix5 960 .2 6 2>$null | Select-Object -Last 1
Remove-Item Env:STILL,Env:LIST,Env:PAR; .\hu_flk.ps1 flk2 '3240,3246,0|2806,2812,0|3005,3011,0|2618,2624,0|3060,3066,0|3262,3268,0'
"GAP5 DONE $(Get-Date -Format HH:mm:ss)"