# Wins space without deleting: shrinks the raw recordings of Short 10 with the loss-free Windows file compression.
# Files stay normal files. powershell -File s10_shrink.ps1 <target free GB> <seconds at most>
param([double]$Goal = 4.2, [int]$Max = 90)
$t = Get-Date; $r = "$env:LOCALAPPDATA\Roblox\tmp-capture-storage"; $doneFile = "$PSScriptRoot\..\source\shrunk.txt"
$done = @{}; if (Test-Path $doneFile) { Get-Content $doneFile | ForEach-Object { $done[$_] = 1 } }
$m = @(Get-ChildItem $r -Recurse -File -Filter *.mp4 | Where-Object { $_.Name -like 'wob-25832*' -and -not $done[$_.FullName] } | Sort-Object Length -Descending | ForEach-Object FullName)
"to do $($m.Count), free $([math]::Round((Get-PSDrive C).Free/1GB,3))"
for ($i = 0; $i -lt $m.Count; $i += 6) {
    if ((Get-PSDrive C).Free / 1GB -gt $Goal -or ((Get-Date) - $t).TotalSeconds -gt $Max) { break }
    $g = @($m[$i..([math]::Min($i + 5, $m.Count - 1))])
    $p = $g | ForEach-Object { Start-Process compact.exe -ArgumentList '/c', '/exe:xpress16k', "`"$_`"" -WindowStyle Hidden -PassThru }
    $p | ForEach-Object { $_.WaitForExit() }; $g | Add-Content -Encoding utf8 $doneFile
}
"did $i, free $([math]::Round((Get-PSDrive C).Free/1GB,3)), $([math]::Round(((Get-Date) - $t).TotalSeconds)) s"
