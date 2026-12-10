#!/usr/bin/env bash
# One-command setup for the Roblox-style animation pipeline:
#   Blender (as the Python module "bpy", headless) -> GLB characters/sets
#   three.js -> animation, rendered frame-by-frame in headless Chromium -> ffmpeg -> MP4
# Safe to re-run: every step skips what is already installed.
# Usage:  cd pipeline && bash setup.sh        (Linux or macOS; needs Python 3.13 and Node 18+)
set -euo pipefail
cd "$(dirname "$0")"
VENV="${BLENDER_VENV:-$HOME/.roblox-bvenv}"

echo "== 1/5 Python 3.13 venv with Blender's bpy module =="
PY="$(command -v python3.13 || command -v python3)"
"$PY" -c 'import sys; assert sys.version_info[:2]==(3,13), "bpy 5.x needs Python 3.13, found %s" % sys.version.split()[0]'
[ -x "$VENV/bin/python" ] || "$PY" -m venv "$VENV"
"$VENV/bin/pip" install -q --upgrade pip
"$VENV/bin/pip" install -q "bpy==5.3.*" pillow
"$VENV/bin/python" -c 'import bpy; print("   bpy", bpy.app.version_string)'

echo "== 2/5 ffmpeg =="
if ! command -v ffmpeg >/dev/null; then
  if command -v apt-get >/dev/null; then sudo apt-get update -qq && sudo apt-get install -y -qq ffmpeg
  elif command -v brew >/dev/null; then brew install ffmpeg
  else echo "   install ffmpeg yourself (https://ffmpeg.org/download.html)"; exit 1; fi
fi
ffmpeg -version | head -1

echo "== 3/5 three.js (npm) =="
npm install --no-audit --no-fund --silent
node -e 'console.log("   three", JSON.parse(require("fs").readFileSync("node_modules/three/package.json")).version)'

echo "== 4/5 headless Chromium via Playwright =="
if node -e 'require("playwright")' 2>/dev/null || NODE_PATH="$(npm root -g)" node -e 'require("playwright")' 2>/dev/null; then echo "   playwright already available"
else npm install --no-save --silent playwright && npx playwright install chromium; fi

echo "== 5/5 build assets (faces, prints, characters, bedroom, monster, props) =="
"$VENV/bin/python" tools/make_faces.py
"$VENV/bin/python" tools/make_prints.py
"$VENV/bin/python" blender/build_characters.py
"$VENV/bin/python" blender/build_bedroom.py
"$VENV/bin/python" blender/build_monster.py
"$VENV/bin/python" blender/build_props.py
ls -la assets

echo
echo "Done. Render the demo with:"
echo "  node render/render.mjs web/demo_character.html out/demo --scale 0.5   # fast preview"
echo "  node render/render.mjs web/demo_character.html out/demo               # full 1080x1920"
