$R='SHORT14_FOLDER'; Set-Location "$R\tools"; $py='C:\Python313\python.exe'
[IO.File]::WriteAllText("$R\look\hold", "gap6")
while ((Select-String -Path "$R\look\queue_log.txt" -Pattern 'film: 1834-2336' -Quiet) -and ((Test-Path "$R\look\k4.lock") -or (Get-CimInstance Win32_Process -Filter "Name='python.exe'" | Where-Object { $_.CommandLine -match 'hu_4k|hu_recp' }))) { Start-Sleep 1 }
"PART ENDED $(Get-Date -Format HH:mm:ss)"
try {
& $py hu_probe.py 3980,4590 "$R\look\tune120.luau" 2>&1 | Select-Object -Skip 1 | ForEach-Object { "$_" }
.\hu_quick.ps1 fix6 '2337-2400,3786-3800' 3
$env:PAR='1'; $env:STILL='1'; $env:SMALL='1'; $env:LIST='2350-2350,2400-2400,3300-3300,3330-3330,3344-3344,1240-1240,1225-1225,2500-2500'; & $py -u hu_recp.py 0 0 fix6 960 .2 8 2>$null | Select-Object -Last 1
} finally { Remove-Item Env:STILL,Env:LIST,Env:PAR,Env:SMALL -EA SilentlyContinue; Remove-Item "$R\look\hold" }
"GAP6 DONE $(Get-Date -Format HH:mm:ss)"