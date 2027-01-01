# queue4k.ps1 : films the rest of the film in three whole parts, one after the other (every part ends at a real cut)
foreach ($a in '1398-2648', '2649-3647', '3648-4679') { & "$PSScriptRoot\film4k.ps1" -Ranges $a; Start-Sleep 5 }
Add-Content 'C:\Users\HP\Downloads\roblox_studio_short16\rec\film4k_run.log' ("{0:HH:mm:ss} ALL FILMED" -f (Get-Date)) -Encoding utf8
