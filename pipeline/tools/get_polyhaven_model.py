"""Download CC0 Poly Haven glTF models (with their textures) into assets/ph/<name>/ for the photoreal sets.
Run: python tools/get_polyhaven_model.py [--res 1k] name [name ...]
Short #5 (Harish 2026-12-15: "ultra pro", SensBlox-level detail: real props everywhere, every surface textured)."""
import json, sys, urllib.request
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

OUT = Path(__file__).resolve().parent.parent / "assets" / "ph"


UA = {"User-Agent": "asset-fetch/1.0"}


def _open(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA))


def get(url, dst):
    dst.parent.mkdir(parents=True, exist_ok=True)
    if not dst.exists():
        dst.write_bytes(_open(url).read())


def fetch(name, res):
    try:
        return _fetch(name, res)
    except Exception as e:
        return name, f"FAILED {e}"


def _fetch(name, res):
    files = json.load(_open(f"https://api.polyhaven.com/files/{name}"))
    g = files["gltf"].get(res) or files["gltf"]["1k"]
    g = g["gltf"]
    d = OUT / name
    get(g["url"], d / f"{name}.gltf")
    for rel, inc in g.get("include", {}).items():
        get(inc["url"], d / rel)
    return name, sum(f.stat().st_size for f in d.rglob("*") if f.is_file())


if __name__ == "__main__":
    a = sys.argv[1:]
    res = "1k"
    if a and a[0] == "--res":
        res, a = a[1], a[2:]
    with ThreadPoolExecutor(6) as ex:
        for n, sz in ex.map(lambda n: fetch(n, res), a):
            print(f"{n}: {sz / 1e6:.1f} MB" if isinstance(sz, int) else f"{n}: {sz}")
