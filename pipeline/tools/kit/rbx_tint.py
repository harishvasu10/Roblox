"""Recolour the light streaks of a Roblox hair texture (Harish 2026-12-20: #23 Dreamy Black with GOLDEN streaks
instead of white). Dark base stays as it is; pixels brighter than the base fade into the new colour.
  ~/.roblox-bvenv/bin/python tools/kit/rbx_tint.py <assetId> <name> <r> <g> <b>  -> ~/rbx_cache/<id>/tex_<name>.png
  ~/.roblox-bvenv/bin/python tools/kit/rbx_tint.py <assetId> gold_rich|gold_honey|gold_antique  (streak ramps)
  ~/.roblox-bvenv/bin/python tools/kit/rbx_tint.py <assetId> blonde|black            (whole texture recolour)
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image

RAMPS = {   # "full" recolours: whole texture by its own shading (dark -> mid -> light), keeps every painted strand
    "blonde": [(0.66, 0.48, 0.20), (0.96, 0.80, 0.44), (1.00, 0.95, 0.76)],
    "black": [(0.025, 0.025, 0.03), (0.09, 0.09, 0.10), (0.30, 0.30, 0.33)],
    "brown": [(0.09, 0.05, 0.03), (0.28, 0.16, 0.08), (0.52, 0.35, 0.20)],
    "ginger": [(0.36, 0.13, 0.04), (0.72, 0.33, 0.12), (0.95, 0.62, 0.36)],
    "grey": [(0.30, 0.30, 0.31), (0.60, 0.60, 0.61), (0.90, 0.90, 0.91)],
}
STREAKS = {  # Harish 05:40 IST: "golden streaks, not yellow" -> streak-only ramps (shadow amber -> gold -> pale highlight)
    "gold_rich": [(0.48, 0.30, 0.06), (0.85, 0.63, 0.18), (1.00, 0.86, 0.50)],
    "gold_honey": [(0.55, 0.33, 0.08), (0.93, 0.66, 0.24), (1.00, 0.84, 0.56)],
    "gold_antique": [(0.40, 0.28, 0.08), (0.74, 0.57, 0.20), (0.92, 0.80, 0.48)],
    # Harish 2026-12-24: "not too much, a little glowing gold" -> warmer metallic gold; glow comes from the mask
    # (tex_<name>_mask.png) that rbx_hair turns into a soft emission (spec rbx_tex="gold_glow@<strength>")
    "gold_glow": [(0.58, 0.36, 0.07), (0.98, 0.72, 0.22), (1.00, 0.90, 0.60)],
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
rgb, L = im[..., :3], im[..., :3].max(-1, keepdims=True)
t = np.clip((L - 0.12) / (0.6 - 0.12), 0, 1); t = t * t * (3 - 2 * t)          # smoothstep: only the streaks
if name in STREAKS:                   # rbx_tint.py <id> gold_rich|gold_honey|gold_antique
    a, b, c = (np.array(x, np.float32) for x in STREAKS[name])
    u = np.clip((L - 0.12) / 0.83, 0, 1)
    col = np.where(u < 0.5, a + (b - a) * (u / 0.5), b + (c - b) * ((u - 0.5) / 0.5))
    out = rgb * (1 - t) + col * t
    Image.fromarray((np.clip(t[..., 0], 0, 1) * 255 + 0.5).astype(np.uint8)).save(d / f"tex_{name}_mask.png")
else:
    col = np.array([float(v) for v in sys.argv[3:6]], np.float32)
    out = rgb * (1 - t) + col * (0.35 + 0.75 * L) * t
im[..., :3] = np.clip(out, 0, 1)
Image.fromarray((im * 255 + 0.5).astype(np.uint8)).save(d / f"tex_{name}.png")
print(d / f"tex_{name}.png")
