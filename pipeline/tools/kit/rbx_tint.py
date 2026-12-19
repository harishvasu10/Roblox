"""Recolour the light streaks of a Roblox hair texture (Harish 2026-12-20: #23 Dreamy Black with GOLDEN streaks
instead of white). Dark base stays as it is; pixels brighter than the base fade into the new colour.
  ~/.roblox-bvenv/bin/python tools/kit/rbx_tint.py <assetId> <name> <r> <g> <b>  -> ~/rbx_cache/<id>/tex_<name>.png
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image

aid, name = sys.argv[1], sys.argv[2]
col = np.array([float(v) for v in sys.argv[3:6]], np.float32)
d = Path.home() / "rbx_cache" / aid
im = np.asarray(Image.open(d / "tex.png").convert("RGBA")).astype(np.float32) / 255
rgb, L = im[..., :3], im[..., :3].max(-1, keepdims=True)
t = np.clip((L - 0.12) / (0.6 - 0.12), 0, 1); t = t * t * (3 - 2 * t)          # smoothstep: only the streaks
out = rgb * (1 - t) + col * (0.35 + 0.75 * L) * t
im[..., :3] = np.clip(out, 0, 1)
Image.fromarray((im * 255 + 0.5).astype(np.uint8)).save(d / f"tex_{name}.png")
print(d / f"tex_{name}.png")
