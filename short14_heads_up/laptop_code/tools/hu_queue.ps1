# works through look\queue.txt line by line (one line = one hu_4k run, finished pictures are skipped). New lines may be added at any time. look\hold = wait between two lines. A line END ends it.
$R = 'SHORT14_FOLDER'; Set-Location "$R\tools"; $py = 'C:\Python313\python.exe'; $log = "$R\look\queue_log.txt"; $tries = @{}; $done = @{}
function Write-Q($s) { $l = "$(Get-Date -Format HH:mm:ss) $s"; $l; Add-Content $log $l -Encoding utf8 }
function Get-Missing($line) { $n = 0; foreach ($p in $line.Split(',')) { $a, $b = $p.Split('-') | ForEach-Object { [int]$_ }; for ($i = $a; $i -le $b; $i++) { if (-not (Test-Path ("$R\film\k4\{0:d5}.jpg" -f $i))) { $n++ } } }; $n }
while ($true) {
  while (Test-Path "$R\look\hold") { Start-Sleep 2 }
  $next = Get-Content "$R\look\queue.txt" | ForEach-Object { $_.Trim() } | Where-Object { $_ -and -not $done[$_] } | Select-Object -First 1
  if (-not $next) { Start-Sleep 5; continue }; if ($next -eq 'END') { Write-Q 'END'; break }
  if ((Get-Missing $next) -eq 0) { $done[$next] = 1; Write-Q "ready: $next"; continue }
  if ($tries[$next] -ge 4) { $done[$next] = 1; Write-Q "GIVEN UP: $next, missing $(Get-Missing $next)"; continue }
  $tries[$next] = 1 + $tries[$next]; if (Test-Path "$R\look\stop_4k") { Remove-Item "$R\look\stop_4k" }
  Write-Q "film: $next, missing $(Get-Missing $next), try $($tries[$next])"; & $py -u hu_4k.py go $next 2>&1 | Select-Object -Last 2 | ForEach-Object { "$_".Substring(0, [Math]::Min(160, "$_".Length)) }
}