# save.ps1 : writes the open place back to tilt_street.rbxl on this laptop (never to Roblox)
$script:Place='tilt_street.rbxl'; . "$PSScriptRoot\mcp.ps1"; function Test-Memory([double]$limit = 0) { 0 }
try { Connect-Studio; $h = Invoke-Lua ([IO.File]::ReadAllText("$PSScriptRoot\whole.luau")) 'Edit' 60; $h; if ($h -match 'MISSING') { throw 'NOT SAVED, a model is missing' }; Get-Text (Invoke-Tool 'save_place' @{ studio_id = $script:Sid } 60) } catch { "ERR $_" } finally { Close-Mcp }
$q = Get-Item 'C:\Users\HP\Downloads\roblox_studio_short16\tilt_street.rbxl'; "{0:N2} MB, {1}" -f ($q.Length/1MB), $q.LastWriteTime
