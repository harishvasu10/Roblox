"""Recolour the light streaks of a Roblox hair texture (Harish 2026-12-20: #23 Dreamy Black with GOLDEN streaks
instead of white). Dark base stays as it is; pixels brighter than the base fade into the new colour.
  ~/.roblox-bvenv/bin/python tools/kit/rbx_tint.py <assetId> <name> <r> <g> <b>  -> ~/rbx_cache/<id>/tex_<name>.png
  ~/.roblox-bvenv/bin/python tools/kit/rbx_tint.py <assetId> blonde|black            (whole texture recolour)
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image

RAMPS = {   # "full" recolours: whole texture by its own shading (dark -> mid -> light), keeps every painted strand
    "blonde": [(0.66, 0.48, 0.20), (0.96, 0.80, 0.44), (1.00, 0.95, 0.76)],
    "black": [(0.025, 0.025, 0.03), (0.09, 0.09, 0.10), (0.30, 0.30, 0.33)],
}
aid, name = sys.argv[1], sys.argv[2]
d = Path.home() / "rbx_cache" / aid
im = np.asarray(Image.open(d / "tex.png").convert("RGBA")).astype(np.float32) / 255
if name in RAMPS:                     # rbx_tint.py <id> blonde|black
    L = im[..., :3] @ np.array([0.3, 0.59, 0.11], np.float32)
    lo, hi = np.percentile(L[im[..., 3] > 0.5], [3, 98])
    t = np.clip((L - lo) / max(hi - lo, 1e-3), 0, 1)[..., None]
    a, b, c = (np.array(x, np.float32) for x in RAMPS[name])
    im[..., :3] = np.where(t < 0.5, a + (b - a) * (t / 0.5), b + (c - b) * ((t - 0.5) / 0.5))
    Image.fromarray((np.clip(im, 0, 1) * 255 + 0.5).astype(np.uint8)).save(d / f"tex_{name}.png")
    print(d / f"tex_{name}.png"); sys.exit()
col = np.array([float(v) for v in sys.argv[3:6]], np.float32)
rgb, L = im[..., :3], im[..., :3].max(-1, keepdims=True)
t = np.clip((L - 0.12) / (0.6 - 0.12), 0, 1); t = t * t * (3 - 2 * t)          # smoothstep: only the streaks
out = rgb * (1 - t) + col * (0.35 + 0.75 * L) * t
im[..., :3] = np.clip(out, 0, 1)
Image.fromarray((im * 255 + 0.5).astype(np.uint8)).save(d / f"tex_{name}.png")
print(d / f"tex_{name}.png")
