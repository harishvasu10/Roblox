# stopplay.ps1 : ends a recording and Play after rec17 was stopped from outside
$script:Place = 'tilt_street.rbxl'; . "$PSScriptRoot\mcp.ps1"; function Test-Memory([double]$limit = 0) { 0 }
try { Connect-Studio; try { [void](Invoke-Tool 'video_capture' @{studio_id = $script:Sid; is_start = $false; datamodel_type = 'Client' } 40) } catch {}
    [void](Invoke-Tool 'start_stop_play' @{studio_id = $script:Sid; is_start = $false } 40); Start-Sleep 2
    Invoke-Lua "local v=game:GetService('StudioDeviceSimulatorService') v:SetDeviceAsync('hd_1080') task.wait(.3) v:SetPixelDensityAsync(110) return 'back in edit, running '..tostring(game:GetService('RunService'):IsRunning())" 'Edit' 20
} catch { "ERR $_" } finally { Close-Mcp }
