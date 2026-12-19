"""Fetch the real Roblox catalog accessory (hair) files: the accessory model, its mesh and its texture.
assetdelivery.roblox.com/v2/assetId/<id> answers without login and points at the public rbxcdn copy.
Files go to a cache OUTSIDE git (Roblox-owned assets):  ~/rbx_cache/<assetId>/{model.rbxm,mesh.bin,tex.png,meta.json}
  python3 tools/kit/rbx_fetch.py 248286896 3814450142 ...
"""
import json, re, sys, urllib.request, gzip
from pathlib import Path

CACHE = Path.home() / "rbx_cache"

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "kit-fetch/1.0", "Accept-Encoding": "gzip"})
    with urllib.request.urlopen(req, timeout=60) as r:
        data = r.read()
        if r.headers.get("Content-Encoding") == "gzip" or data[:2] == b"\x1f\x8b":
            data = gzip.decompress(data)
    return data

def asset(aid):
    loc = json.loads(get(f"https://assetdelivery.roblox.com/v2/assetId/{aid}"))
    return get(loc["locations"][0]["location"])

def vec(block):
    return [float(v) for _, v in re.findall(r"<(X|Y|Z)>([-\d.eE+]+)</\1>", block)][:3]

def parse(xml):
    """MeshId, TextureId, mesh Scale/Offset, handle size and the HairAttachment position (handle space, studs)."""
    ids = lambda name: re.search(rf'name="{name}"><url>[^<]*?(\d+)\s*</url>', xml).group(1)
    mesh = re.search(r'class="SpecialMesh".*?</Item>', xml, re.S).group(0)
    att = re.search(r'class="Attachment".*?<CoordinateFrame name="CFrame">(.*?)</CoordinateFrame>', xml, re.S)
    hnd = re.search(r'class="Part".*?<Vector3 name="size">(.*?)</Vector3>', xml, re.S)
    return dict(mesh_id=ids("MeshId"), tex_id=ids("TextureId"),
                scale=vec(re.search(r'name="Scale">(.*?)</Vector3>', mesh, re.S).group(1)),
                offset=vec(re.search(r'name="Offset">(.*?)</Vector3>', mesh, re.S).group(1)),
                handle_size=vec(hnd.group(1)),
                att_pos=vec(att.group(1)) if att else [0, 0, 0],
                att_name=re.search(r'class="Attachment".*?<string name="Name">([^<]+)', xml, re.S).group(1) if att else "")

def fetch(aid):
    d = CACHE / str(aid); d.mkdir(parents=True, exist_ok=True)
    xml = asset(aid).decode("utf-8", "replace"); (d / "model.rbxm").write_text(xml)
    meta = parse(xml); meta["asset_id"] = str(aid)
    (d / "mesh.bin").write_bytes(asset(meta["mesh_id"]))
    (d / "tex.png").write_bytes(asset(meta["tex_id"]))
    meta["mesh_header"] = (d / "mesh.bin").read_bytes()[:12].decode("ascii", "replace").strip()
    (d / "meta.json").write_text(json.dumps(meta, indent=1))
    return meta

def fetch_face(aid):
    """Classic catalog face (a Decal): its texture, upscaled 4x for close-ups -> ~/rbx_cache/faces/<id>.png"""
    xml = asset(aid).decode("utf-8", "replace")
    tex = re.search(r'name="Texture"><url>[^<]*?(\d+)\s*</url>', xml).group(1)
    d = CACHE / "faces"; d.mkdir(parents=True, exist_ok=True)
    raw = d / f"{aid}_raw.png"; raw.write_bytes(asset(tex))
    try:
        from PIL import Image
        im = Image.open(raw).convert("RGBA"); im.resize((im.width * 4, im.height * 4), Image.LANCZOS).save(d / f"{aid}.png")
    except ImportError:
        (d / f"{aid}.png").write_bytes(raw.read_bytes())
    return str(d / f"{aid}.png")

if __name__ == "__main__":
    args = sys.argv[1:]
    if args and args[0] == "face":           # python3 tools/kit/rbx_fetch.py face 144075659   (Roblox "Smile")
        for a in args[1:]:
            print(fetch_face(a))
    else:
        for a in args:
            try:
                print(json.dumps(fetch(a)))
            except Exception as e:          # e.g. newer MeshPart accessories (binary model) are not handled yet
                print(json.dumps({"asset_id": a, "error": repr(e)[:120]}))
