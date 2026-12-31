# .\hu_finish.ps1 : after filming. Checks all pictures, saves the place, closes only OUR Studio (id in look\studio_pid.txt), encodes the missing pieces one by one, joins them into film\joined.mp4.
# Run again after a piece was removed from final\seg: only the missing pieces are encoded. Log: look\finish_log.txt
param([switch]$keep)  # -keep : Studio stays open and is not saved
$R = 'SHORT14_FOLDER'; Set-Location "$R\tools"; $py = 'C:\Python313\python.exe'; $log = "$R\look\finish_log.txt"
function Write-Note($t) { $l = "$(Get-Date -Format HH:mm:ss) $t"; $l; Add-Content -Path $log -Value $l -Encoding utf8 }
$gone = @((0..90 | ForEach-Object { 10000 + $_ }) + (91..5123) | Where-Object { -not (Test-Path ("$R\film\k4\{0:d5}.jpg" -f $_)) })
if ($gone.Count) { Write-Note "missing $($gone.Count) pictures, first $($gone[0..4] -join ' '), nothing done"; exit 1 }
Write-Note 'all 5124 pictures are there'
$id = [int](Get-Content "$R\look\studio_pid.txt"); $p = Get-Process -Id $id -ErrorAction SilentlyContinue
if ($p -and -not $keep) {
  if ($p.Name -ne 'RobloxStudioBeta' -or $p.MainWindowTitle -notlike '*heads_up_classroom_0730.rbxlx*') { Write-Note 'that program is not our Studio, nothing closed'; exit 1 }
  & $py hu_calm.py 2>$null | Select-Object -Last 1; $s = & $py hu_save.py after_4k.rbxlx | Select-Object -Last 1; Write-Note "save: $s"
  if ($LASTEXITCODE -ne 0) { Write-Note 'saving failed, Studio stays open'; exit 1 }
  Stop-Process -Id $id -Force -Confirm:$false; Write-Note "closed my Studio $id"; Start-Sleep 5
}
$cuts = @(0, 91, 291) + @(1..12 | ForEach-Object { 291 + 400 * $_ }) + @(5124)
for ($i = 0; $i -lt $cuts.Count - 1; $i++) {
  $a = $cuts[$i]; $b = $cuts[$i + 1] - 1
  if (Test-Path ("$R\final\seg\s_{0:d5}.mp4" -f $a)) { Write-Note "piece $a is there"; continue }
  for ($w = 0; $w -lt 60; $w++) { $f = (Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory / 1MB; if ($f -ge 1.8) { break }; Start-Sleep 5 }
  if ($f -lt 1.8) { Write-Note ('free memory {0:n2} GB, stopped before piece {1}' -f $f, $a); exit 1 }
  $o = & $py "$R\final\seg4k.py" make $a $b; if ($LASTEXITCODE -ne 0) { Write-Note "piece $a FAILED"; exit 1 }
  Write-Note "$($o | Select-Object -Last 1)"
}
$o = & $py "$R\final\seg4k.py" join "$R/film/joined.mp4"; if ($LASTEXITCODE -ne 0) { Write-Note 'joining FAILED'; exit 1 }
Write-Note "$($o | Select-Object -Last 1)"
