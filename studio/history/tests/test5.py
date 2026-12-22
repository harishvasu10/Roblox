import sys, time, json, urllib.request, gzip, re, os
sys.stdout.reconfigure(encoding="utf-8")
from studio import Studio
os.makedirs("../assets_raw", exist_ok=True)
def get(u):
    r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=40).read()
    return gzip.decompress(r) if r[:2] == b"\x1f\x8b" else r
for i, n in [(295456068, "hero"), (387255459, "lily"), (62745990, "mom"), (12270145, "dad")]:
    try:
        j = json.loads(get(f"https://assetdelivery.roblox.com/v2/assetId/{i}")); d = get(j["locations"][0]["location"])
        open(f"../assets_raw/hair_{n}.rbxm", "wb").write(d)
        print(n, len(d), d[:30], set(re.findall(rb"(?:rbxassetid://|asset/\?id=)\s*(\d+)", d)))
    except Exception as e: print(n, "ERR", repr(e)[:300])
s = Studio()
print(s.text(s.tool("start_stop_play", {"is_start": True}))[:300]); time.sleep(6)
print(s.text(s.tool("get_studio_state"))[:400])
print(s.text(s.tool("video_capture", {"is_start": True, "datamodel_type": "Client"}))[:600]); time.sleep(4)
print(s.text(s.tool("video_capture", {"is_start": False, "datamodel_type": "Client"}))[:3000])
print(s.shot("../cap_play.jpg", None, None, "Client"))
print(s.text(s.tool("start_stop_play", {"is_start": False}))[:300])
s.close()
