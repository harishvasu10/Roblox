# rec17.ps1 (better start, 4 drawings, no cut inside a clip) -List "29-67,1652-1700" [-Dir rev] [-W 1920 -H 1088] : records film pictures in Play, many short recordings in one go. Pictures that are on disk already are left out, so it can continue after a stop
param([string]$List = '29-67', [string]$Dir = 'rev', [int]$W = 3840, [int]$H = 2160, [double]$Sec = 24, [ValidateSet('street', 'room')][string]$Mode = 'street')
$script:Place = 'tilt_street.rbxl'; . "$PSScriptRoot\mcp.ps1"; function Test-Memory([double]$limit = 0) { 0 }
$S = 'C:\Users\HP\Downloads\roblox_studio_short16'; $out = "$S\rec\$Dir"; [void](New-Item -ItemType Directory -Force $out); $sw = [Diagnostics.Stopwatch]::StartNew(); $played = $false; $dev = "Tilt$($W)x$H"
function Say($t) { $l = "[{0,6:N1}] {1}" -f $sw.Elapsed.TotalSeconds, $t; $l; Add-Content "$out\log.txt" $l -Encoding utf8 }
function Get-Gaps { foreach ($r in $List -split ',') { $a, $b = $r -split '-'; [int]$a = $a; [int]$b = $(if ($b) { $b } else { $a }); while ($a -le $b) { while ($a -le $b -and (Test-Path ("$out\{0:0000}.jpg" -f $a))) { $a++ }; if ($a -gt $b) { break }; $e = $a; while ($e -lt $b -and -not (Test-Path ("$out\{0:0000}.jpg" -f ($e + 1)))) { $e++ }; , @($a, $e); $a = $e + 1 } } }
try {
    [void][Reflection.Assembly]::LoadWithPartialName('System.Windows.Forms'); [Windows.Forms.Cursor]::Position = New-Object Drawing.Point 2, 2
    Connect-Studio
    Say (Invoke-Lua "if shared.T and shared.T.real then shared.T.real(true) end if shared.FE then shared.FE.street(true) end for m,p in shared.tilt16away or {} do m.Parent=p end shared.tilt16away={} local R=game.ReplicatedStorage if not R:FindFirstChild('CastSaved') then game.ServerStorage.CastSaved:Clone().Parent=R end workspace.FallenPartsDestroyHeight=-20000 workspace.StreamingEnabled=false game:GetService('Players').CharacterAutoLoads=false return 'edit ready'" 'Edit' 30)
    [void](Invoke-Tool 'start_stop_play' @{studio_id = $script:Sid; is_start = $true } 60); $played = $true; Say 'Play started'
    $q = Invoke-Lua ("shared.recMode='$Mode' " + [IO.File]::ReadAllText("$PSScriptRoot\rec_in4k.luau")) 'Client' 100; Say $q; if ($q -notmatch 'street [\d.]+ s, film') { throw 'the film did not load in Play' }
    [void](Invoke-Lua "local v=game:GetService('StudioDeviceSimulatorService') pcall(function() v:CreateDeviceAsync({Name='$dev',DeviceId='$dev',Width=$W,Height=$H,PixelDensity=96,DeviceForm=Enum.DeviceForm.Desktop,ResolutionScale=1,PortraitKeyboardHeight=0,LandscapeKeyboardHeight=0,IsCustom=true}) end) v:SetDeviceAsync('$dev') task.wait(.4) v:SetPixelDensityAsync(110) task.wait(1.5) return 1" 'Edit' 30)
    Say (Invoke-Lua "local R=game:GetService('RunService').RenderStepped local a,n=os.clock(),0 repeat R:Wait() n+=1 until os.clock()-a>2 return string.format('%s, live %.1f pictures/s',tostring(workspace.CurrentCamera.ViewportSize),n/(os.clock()-a))" 'Client' 20)
    $first = @(Get-Gaps)[0][0]; Say (Invoke-Lua "shared.key($first) local a=os.clock() local R=game:GetService('RunService').RenderStepped while os.clock()-a<16 do R:Wait() end return 'light settled'" 'Client' 60)
    $n = 0
    foreach ($g in @(Get-Gaps)) { $i = $g[0]; while ($i -le $g[1]) {
        $a = Get-Text (Invoke-Tool 'video_capture' @{studio_id = $script:Sid; is_start = $true; datamodel_type = 'Client' } 40)
        $r = Invoke-Lua "return shared.recfilm($i,$($g[1]),$Sec)" 'Client' 60; $b = Get-Text (Invoke-Tool 'video_capture' @{studio_id = $script:Sid; is_start = $false; datamodel_type = 'Client' } 60)
        if (-not $b.Trim().StartsWith('{')) { Say "recording failed: $a | $b | $r"; break }
        $j = $b | ConvertFrom-Json; $n++; $f = "$out\r_{0:0000}.mp4" -f $i; if ($r -notmatch '\|0 pictures') { if (Test-Path "$f.done") { Remove-Item "$f.done" }; Copy-Item $j.artifacts.video "$f.tmp" -Force; Move-Item "$f.tmp" $f -Force }; Say ("from $i : $r | $($j.status) | free {0:N2}" -f (Get-FreeGB)); if ($r -match 'next (\d+)') { $i = [int]$Matches[1] } else { break }
    } }
} catch { Say "ERR $_" } finally {
    try { if ($played) { [void](Invoke-Tool 'start_stop_play' @{studio_id = $script:Sid; is_start = $false } 40); Say 'Play stopped' }; [void](Invoke-Lua "local v=game:GetService('StudioDeviceSimulatorService') v:SetDeviceAsync('hd_1080') task.wait(.3) v:SetPixelDensityAsync(110) return 1" 'Edit' 20) } catch { "could not stop: $_" }
    Close-Mcp
}

