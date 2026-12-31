# after filming: old versions where a clip is not complete, one read of all pictures, brightness steps, the 4K film, the phone copy
$sp='HOME_FOLDER\AppData\Local\Temp\claude\s\140431555436\scratchpad'; $b='C:\Program Files\Blender Foundation\Blender 5.3\5.3\python\bin\python.exe'
function Show-Step($t){ "$(Get-Date -Format HH:mm:ss) $t" }
$p=Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -match 'film7.py' -and $_.Name -match 'python' } | Select-Object -First 1; if($p){ Wait-Process -Id $p.ProcessId }
Show-Step 'filming over'; python "$sp\redo.py" back do; python k_pass.py; if($LASTEXITCODE){ exit 1 }
Show-Step 'pictures read'; & $b k_gain.py; if($LASTEXITCODE){ exit 1 }
Show-Step 'brightness done'; python -u k_fast.py film; if($LASTEXITCODE){ exit 1 }
Show-Step '4K done'; python -u k_fast.py phone; if($LASTEXITCODE){ exit 1 }
Show-Step 'phone copy done'
