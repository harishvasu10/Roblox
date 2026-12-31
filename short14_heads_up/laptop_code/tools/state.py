import sys
sys.stdout.reconfigure(encoding="utf-8")
from studio import Studio
from filmio import *
s=Studio(); load(s)
DUMP='''local L=game.Lighting local o={} local function put(k,v) o[k]=typeof(v)=="number" and string.format("%.3f",v) or tostring(v) end
for _,p in {"Ambient","OutdoorAmbient","Brightness","ExposureCompensation","ClockTime","ColorShift_Top","ColorShift_Bottom","EnvironmentDiffuseScale","EnvironmentSpecularScale","FogEnd","FogStart","FogColor","ShadowSoftness"} do put(p,L[p]) end
for _,c in L:GetDescendants() do for _,p in {"Enabled","Brightness","Contrast","Saturation","TintColor","Intensity","Size","Threshold","Density","Color","Haze","Glare","Decay","Offset"} do local ok,v=pcall(function() return c[p] end) if ok then put(c.Name.."."..p,v) end end end
local n={} for _,c in workspace:GetDescendants() do if c:IsA("Light") and c.Enabled and c.Brightness>0 then n[c.Name..c.Parent.Name]=(n[c.Name..c.Parent.Name] or 0)+1 put("light "..c.Name.." "..c.Parent.Name.." "..n[c.Name..c.Parent.Name],string.format("%.2f %s %d %s",c.Brightness,tostring(c.Color),c.Range,tostring((c.Parent:IsA("BasePart") and c.Parent.Position or c.Parent.WorldPosition)))) end end return game.HttpService:JSONEncode(o)'''
import json
def at(l):
    for f in l: r=s.luau(f'local ok,e=pcall(shared.F.at,{f}/30) task.wait(.25) return tostring(ok and "ok" or e)',"Client"); assert "ok" in r,(f,r)
    return json.loads(s.luau(DUMP,"Client"))
try:
    if not play(s): raise SystemExit("no")
    def diff(n,a,b):
        print("==",n)
        for k in sorted(set(a)|set(b)):
            if a.get(k)!=b.get(k): print("  ",k,"| fresh",a.get(k),"| after",b.get(k))
    for f,before in ((4410,[4140,4160,4200,4225,4240,4260,4300,4350,4380]),(2426,[2300,2320,2350,2365,2390,2424]),(4868,[4820,4840,4860])):
        at([1300]) ; a=at([f]); at(before); b=at([f]); diff(f,a,b)
finally: stop(s); s.close()
