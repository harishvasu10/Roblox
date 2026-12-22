import sys, time, json, urllib.request, gzip
sys.stdout.reconfigure(encoding="utf-8")
from studio import Studio
from PIL import Image
import io
def get(u):
    r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=40).read()
    return gzip.decompress(r) if r[:2] == b"\x1f\x8b" else r
try:
    j = json.loads(get("https://assetdelivery.roblox.com/v2/assetId/295014681")); d = get(j["locations"][0]["location"])
    im = Image.open(io.BytesIO(d)); print("hair tex", im.size, im.mode); im.convert("RGB").save("../assets_raw/hair_hero_tex.png")
    j = json.loads(get("https://assetdelivery.roblox.com/v2/assetId/167549828")); d = get(j["locations"][0]["location"])
    open("../assets_raw/hair_hero.mesh", "wb").write(d); print("mesh", d[:14], len(d))
except Exception as e: print("ERR", repr(e))
s = Studio()
print(s.luau('''
local L=game.Lighting local o={}
for _,p in {"LightingStyle","PrioritizeLightingQuality","Technology"} do local ok,v=pcall(function() return L[p] end) table.insert(o,p.."="..tostring(v)) end
for _,t in {{"LightingStyle",function() L.LightingStyle=Enum.LightingStyle.Realistic end},{"Prio",function() L.PrioritizeLightingQuality=true end},{"Tech",function() L.Technology=Enum.Technology.Future end},{"Decoration",function() workspace.Terrain.Decoration=true end},{"Q",function() settings().Rendering.EditQualityLevel=Enum.QualityLevel.Level21 settings().Rendering.QualityLevel=Enum.QualityLevel.Level21 end}} do
 local ok,e=pcall(t[2]) table.insert(o,t[1].." set "..tostring(ok).." "..tostring(e)) end
game.Players.CharacterAutoLoads=false
return table.concat(o,"\\n")'''))
for q in ["realistic oak tree", "suburban house exterior", "sedan car", "street lamp", "birthday cake", "wooden fence"]:
    r = s.text(s.tool("search_asset", {"query": q, "keyword": q, "assetType": "Model", "scope": "creator_store"}))
    print("==", q, r[:1500])
print(json.dumps([t for t in s.c.req("tools/list", {})["result"]["tools"] if t["name"] == "search_asset"][0]["inputSchema"].get("required")))
s.close()
