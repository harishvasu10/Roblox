$R='SHORT14_FOLDER'; Set-Location "$R\tools"
while (-not (Select-String -Path 'HOME_FOLDER\AppData\Local\Temp\claude\baddaab88a6eb939\e77c0d42-f479-40b6-8b19-1b06b6bee353\tasks\b1kzfqo4i.output' -Pattern 'STREET AND ROOMS TESTED' -Quiet)) { Start-Sleep 1 }
"TUNE $(Get-Date -Format HH:mm:ss)"; & C:\Python313\python.exe hu_probe.py 3980,4590 "$R\look\tunewin.luau" 2>&1 | Tee-Object "$R\look\o_tunewin.txt"
.\hu_quick.ps1 sam1a '2565-2871,2933-3214' 3
.\hu_quick.ps1 sam1b '3215-3437,3482-3541' 3
.\hu_quick.ps1 cl1 '1287-1359,10000-10090,701-748' 3
.\hu_quick.ps1 cl2 '1834-2336' 4
.\hu_quick.ps1 cl3 '3438-3481,3542-3710,4604-4860' 4
.\hu_quick.ps1 cl4 '4861-5123' 3
"GAP3 TESTS DONE $(Get-Date -Format HH:mm:ss)"