"""Short #9 film review helpers.

  python3 tools/s9_review.py sheets FRAMES_DIR OUT_DIR      # one contact sheet per 12 clips: first / middle / last frame of each clip
  python3 tools/s9_review.py missing FRAMES_DIR             # list frames not rendered yet
  python3 tools/s9_review.py encode FRAMES_DIR VOICE.wav OUT.mp4   # 1080x1920 30 fps, voice only (no captions, SFX or music)
"""
import re
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw

FPS = 30
SRC = Path(__file__).resolve().parents[1] / "blender" / "s9_film.py"


def clips():
    s = SRC.read_text()
    body = re.search(r"CLIPS = \[(.*?)\]\n", s, re.S).group(1)
    cl = [(n, float(t)) for n, t in re.findall(r'\("([cs]\d+)", ([\d.]+)\)', body)]
    end = float(re.search(r"END_S = ([\d.]+)", s).group(1))
    out = []
    for i, (n, t) in enumerate(cl):
        e = cl[i + 1][1] if i + 1 < len(cl) else end
        out.append((n, int(round(t * FPS)), int(round(e * FPS)) - 1))
    return out, int(round(end * FPS))


def sheets(fd, od):
    fd, od = Path(fd), Path(od); od.mkdir(parents=True, exist_ok=True)
    cl, _ = clips()
    for g in range(0, len(cl), 12):
        grp = cl[g:g + 12]
        tiles = []
        for n, a, b in grp:
            row = []
            for f in (a + 2, (a + b) // 2, b - 1):
                p = fd / f"f{f:04d}.png"
                row.append(Image.open(p).convert("RGB") if p.exists() else None)
            tiles.append((n, a, b, row))
        w, h, per = 180, 320, 4
        nrow = (len(tiles) + per - 1) // per
        sheet = Image.new("RGB", (per * (3 * w + 12), nrow * (h + 24)), "white")
        d = ImageDraw.Draw(sheet)
        for i, (n, a, b, row) in enumerate(tiles):
            x0 = (i % per) * (3 * w + 12); y0 = (i // per) * (h + 24)
            d.text((x0 + 4, y0 + 4), f"{n}  {a / FPS:.1f}-{(b + 1) / FPS:.1f}s", fill="black")
            for j, im in enumerate(row):
                if im is not None:
                    sheet.paste(im.resize((w, h)), (x0 + j * w, y0 + 24))
        sheet.save(od / f"sheet_{grp[0][0]}_{grp[-1][0]}.jpg", quality=85)
        print(od / f"sheet_{grp[0][0]}_{grp[-1][0]}.jpg")


def missing(fd):
    _, end = clips()
    miss = [f for f in range(end) if not (Path(fd) / f"f{f:04d}.png").exists()]
    print(len(miss), "missing", miss[:20])
    return miss


def encode(fd, voice, out):
    _, end = clips()
    cmd = ["ffmpeg", "-y", "-framerate", str(FPS), "-i", str(Path(fd) / "f%04d.png"), "-i", voice,
           "-frames:v", str(end),
           "-vf", "scale=1080:1920:flags=lanczos,unsharp=5:5:0.6:5:5:0.0,format=yuv420p",
           "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-profile:v", "high",
           "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True)


if __name__ == "__main__":
    {"sheets": sheets, "missing": missing, "encode": encode}[sys.argv[1]](*sys.argv[2:])
