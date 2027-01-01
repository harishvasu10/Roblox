-- (*16*) Tilt: the few things our modules need from Room14, WITHOUT building the classroom (saves memory). local RM = require(TiltRM).init(ST, KT)
local RM = {SEAT = 2.4, desk = {}} local L = game:GetService("Lighting") local KT local sin = math.sin
function RM.r(s, k) return sin(s * 12.9898 + k * 78.233) * 43758.5453 % 1 end
local skies = {} function RM.sky(n) local s = skies[n] if s and not pcall(function() s.Parent = L end) then s = nil skies[n] = nil end for k, q in skies do if k ~= n and not pcall(function() q.Parent = nil end) then skies[k] = nil end end for _, q in L:GetChildren() do if q:IsA("Sky") and q ~= s then q:Destroy() end end
	if not s then s = Instance.new("Sky") s.CelestialBodiesShown = false s.StarCount = 0 for _, f in {"Bk", "Dn", "Ft", "Lf", "Rt", "Up"} do s["Skybox" .. f] = KT.B .. n .. f .. ".png" end skies[n] = s end s.Parent = L end
function RM.init(ST, kt) KT = kt for _, n in {"EHProps", "HURoom", "HWRoom"} do for k, v in require(script.Parent:WaitForChild(n)) do if k == "_pre" then RM.WP = v else KT.MF[k] = v end end end return RM end
return RM
