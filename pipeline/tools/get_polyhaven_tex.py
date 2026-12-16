"""Download CC0 Poly Haven PBR texture sets (diff, nor_gl, rough as JPG) into assets/tex/ for web/lib/look.js pbr().
Run: python tools/get_polyhaven_tex.py [--res 2k] name [name ...]"""
import json, sys, urllib.request
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets" / "tex"
UA = {"User-Agent": "asset-fetch/1.0"}


def _open(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA))


def fetch(name, res):
    files = json.load(_open(f"https://api.polyhaven.com/files/{name}"))
    for key, suf in (("Diffuse", "diff"), ("nor_gl", "nor_gl"), ("Rough", "rough")):
        entry = files.get(key) or {}
        e = (entry.get(res) or entry.get("1k") or {}).get("jpg")
        if not e:
            print(name, "no", key); continue
        dst = OUT / f"{name}_{suf}_{res}.jpg"
        if not dst.exists():
            dst.write_bytes(_open(e["url"]).read())
    print(name, "ok")


if __name__ == "__main__":
    a = sys.argv[1:]; res = "2k"
    if a and a[0] == "--res":
        res = a[1]; a = a[2:]
    for n in a:
        fetch(n, res)
