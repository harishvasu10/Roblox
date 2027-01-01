# lua.ps1 -File x.luau [-Sec n] : runs one file in the open place, pushes nothing
param([string]$File, [int]$Sec = 120)
$script:Place = 'tilt_street.rbxl'; . "$PSScriptRoot\mcp.ps1"; function Test-Memory([double]$limit = 0) { 0 }
try { Connect-Studio; Invoke-Lua ([IO.File]::ReadAllText("$PSScriptRoot\$File")) 'Edit' $Sec; "free {0:N2} GB" -f (Get-FreeGB) } catch { "ERR $_" } finally { Close-Mcp }
