# .\hu_fresh.ps1 <copyname> : saves the place, closes only OUR Studio (id in look\studio_pid.txt) and opens it fresh. For more free memory before filming.
param([string]$copy)
$R = 'SHORT14_FOLDER'; Set-Location "$R\tools"; $py = 'C:\Python313\python.exe'
& $py hu_calm.py 2>$null | Select-Object -Last 1; & $py hu_save.py $copy | Select-Object -Last 1
$id = [int](Get-Content "$R\look\studio_pid.txt"); $p = Get-Process -Id $id -ErrorAction SilentlyContinue
if ($p -and $p.Name -eq 'RobloxStudioBeta' -and $p.MainWindowTitle -like '*heads_up_classroom_0730.rbxlx*') { Stop-Process -Id $id -Force -Confirm:$false; "closed my Studio $id" } elseif ($p) { 'not ours, nothing closed'; exit 1 }
for ($i = 0; $i -lt 20; $i++) { Start-Sleep 4; $f = (Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory / 1MB; if ($f -gt 2.8) { break } }; 'free {0:n2}' -f $f
& $py hu_start.py; Get-Date -Format HH:mm:ss
