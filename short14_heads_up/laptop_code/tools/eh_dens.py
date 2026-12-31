"""python eh_dens.py : how is the recording device defined, and is a smaller one faster?"""
import time, sys, guard
from studio import Studio
sys.stdout.reconfigure(encoding="utf-8"); s = Studio(); OUT = "SHORT14_FOLDER/look/speed.raw"
print(s.luau('''local v=game:GetService("StudioDeviceSimulatorService") local function sh(x,d) if type(x)~="table" then return tostring(x) end if d>3 then return ".." end local o={} for k,y in x do o[#o+1]=tostring(k).."="..sh(y,d+1) end return "{"..table.concat(o,", ").."}" end
local o={} for _,n in {"GetDeviceInfoAsync","GetDeviceAsync"} do for _,a in {"Shorts_1080x1920"} do local ok,x=pcall(function() return v[n](v,a) end) o[#o+1]=n..": "..tostring(ok).." "..sh(x,0) end end return table.concat(o,"  ||  ")'''))
def shot(n):
    t = time.time(); m = s.shot(OUT); d = time.time() - t; print(n, m, round(d, 2), "s", s.luau('''local C=game:GetService("CaptureService") local id local t=os.clock() pcall(function() C:CaptureScreenshot(function(x) id=x end) end) while not id and os.clock()-t<9 do task.wait() end local d=os.clock()-t local im=game:GetService("AssetService"):CreateEditableImageAsync(Content.fromUri(tostring(id))) local z=im.Size im:Destroy() return tostring(workspace.CurrentCamera.ViewportSize).." inner "..tostring(z).." capture "..math.floor(d*100)/100'''), "free", round(guard.memory()[0], 2), flush=True)
shot("as it is")
for d in map(int, sys.argv[1:]):
    print(d, s.luau(f'local v=game:GetService("StudioDeviceSimulatorService") local ok,e=pcall(function() v:SetPixelDensityAsync({d}) end) task.wait(1) return tostring(ok).." "..tostring(e)')); shot(f"density {d}")
s.close()
