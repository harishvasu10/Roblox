"""Download CC0 Poly Haven PBR texture sets (diff, nor_gl, rough jpg) into assets/tex/ for pbr().
Run: python tools/get_polyhaven_tex.py [--res 2k] name [name ...]"""
import json, sys, urllib.request
from pathlib import Path
OUT = Path(__file__).resolve().parent.parent / "assets" / "tex"
UA = {"User-Agent": "asset-fetch/1.0"}
def _open(u): return urllib.request.urlopen(urllib.request.Request(u, headers=UA))
args = sys.argv[1:]; res = "2k"
if args and args[0] == "--res": res = args[1]; args = args[2:]
for name in args:
    files = json.load(_open(f"https://api.polyhaven.com/files/{name}"))
    for key, mapname in [("Diffuse", "diff"), ("nor_gl", "nor_gl"), ("Rough", "rough")]:
        try:
            url = files[key][res]["jpg"]["url"]
        except KeyError:
            print(name, "missing", key); continue
        dst = OUT / f"{name}_{mapname}_{res}.jpg"
        if not dst.exists(): dst.write_bytes(_open(url).read())
    print(name, "ok")
