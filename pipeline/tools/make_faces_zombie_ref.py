"""Short #4 zombie faces from Harish's SensBlox reference frames (2026-12-13 22:49 IST: "zombies exactly like the reference").

What the reference faces have that ours did not:
  * THICK black outlines on eyes and mouth
  * lopsided eyes: one bigger and rounder, the other smaller and half-shut under a heavy grey lid; tiny pupils that
    look in different directions; a grey shadow ring under the eyes
  * big slanted open mouths (black inside, dark gum/tongue) with a jagged row of uneven top teeth, some gaps
  * a few: angry brows + bottom teeth (screamer), a dark sunken eye socket, stitches
Same 4 x 2 layout and meaning as before, so the page only swaps the file:
  0 droopy  1 droopy_left  2 snarl  3 blank  4 mom_soft  5 mom_down  6 mom_tear  7 socket
Run: python tools/make_faces_zombie_ref.py  -> assets/faces_zombie_ref.png
"""
import math
from pathlib import Path

from PIL import Image, ImageDraw

SS = 3
C = 512 * SS
ASSETS = Path(__file__).resolve().parent.parent / "assets"
INK = (16, 14, 16, 255)
WHITE = (246, 246, 240, 255)
LID = (104, 116, 124, 255)
RING = (60, 66, 74, 120)
MOUTH = (30, 14, 16, 255)
GUM = (92, 34, 38, 255)
TOOTH = (238, 232, 206, 255)
TEAR = (120, 190, 235, 255)
K = 1.38
OUT = 11                                  # outline width in cell px (Harish: thick outlines)


class Cell:
    def __init__(self, d, i):
        self.d, self.ox, self.oy = d, (i % 4) * C, (i // 4) * C

    def p(self, x, y):                               # K: features drawn bigger (reference eyes fill most of the face)
        x, y = 256 + (x - 256) * K, 292 + (y - 292) * K
        return (self.ox + x * SS, self.oy + y * SS)

    def box(self, x0, y0, x1, y1):
        return [self.p(x0, y0), self.p(x1, y1)]

    def eye(self, cx, cy, rx, ry, look=(0, 0), pupil=9, lid=0.3, lid_tilt=0.0, socket=False, ring=True):
        d = self.d
        if ring:
            d.ellipse(self.box(cx - rx - 10, cy - ry + 30, cx + rx + 10, cy + ry + 22), fill=RING)
        if socket:                                       # dark sunken socket with a pin-point white pupil
            d.ellipse(self.box(cx - rx, cy - ry, cx + rx, cy + ry), fill=INK)
            px, py = cx + look[0] * rx * 0.35, cy + look[1] * ry * 0.3
            d.ellipse(self.box(px - 7, py - 7, px + 7, py + 7), fill=WHITE)
            return
        d.ellipse(self.box(cx - rx, cy - ry, cx + rx, cy + ry), fill=WHITE)
        if pupil:
            px, py = cx + look[0] * (rx - pupil - 10), cy + 6 + look[1] * (ry - pupil - 14)
            d.ellipse(self.box(px - pupil, py - pupil, px + pupil, py + pupil), fill=INK)
        if lid > 0:                                      # heavy grey lid, its edge tilted (droopy / angry)
            n = 60
            pts = [(cx + rx * math.cos(math.pi + k / n * math.pi), cy + ry * math.sin(math.pi + k / n * math.pi)) for k in range(n + 1)]
            ly0, ly1 = cy - ry + 2 * ry * (lid + lid_tilt), cy - ry + 2 * ry * (lid - lid_tilt)
            edge = lambda x: ly0 + (ly1 - ly0) * (x - (cx - rx)) / (2 * rx)
            top = [(x, y) for x, y in pts if y <= edge(x)]
            if len(top) > 2:
                xa, xb = min(x for x, _ in top), max(x for x, _ in top)
                d.polygon([self.p(x, y) for x, y in top] + [self.p(xb, edge(xb)), self.p(xa, edge(xa))], fill=LID)
                d.line([self.p(xa, edge(xa)), self.p(xb, edge(xb))], fill=INK, width=SS * 8)
        d.ellipse(self.box(cx - rx, cy - ry, cx + rx, cy + ry), outline=INK, width=SS * OUT)

    def brow(self, cx, y, sx, kind):
        a = {"angry": (14, -10), "worried": (-12, 8), "flat": (0, 0)}[kind]
        self.d.line([self.p(cx - sx * 34, y + a[0]), self.p(cx + sx * 34, y + a[1])], fill=INK, width=SS * 10)

    def mouth(self, cx=256, cy=340, w=62, h=58, tilt=0.12, top_teeth=5, bottom_teeth=0, gap=2, tongue=True, seed=1):
        """Slanted open mouth: rounded irregular quad, black inside, jagged uneven top teeth, thick outline."""
        d = self.d
        ca, sa = math.cos(tilt), math.sin(tilt)
        rot = lambda x, y: (cx + (x * ca - y * sa), cy + (x * sa + y * ca))
        # outline shape: flatter top, deeper rounded bottom, slightly wider on one side
        shape = [(-w, -h * 0.30), (-w * 0.55, -h * 0.42), (w * 0.4, -h * 0.40), (w * 1.05, -h * 0.26), (w * 0.98, h * 0.12),
                 (w * 0.7, h * 0.46), (0, h * 0.62), (-w * 0.72, h * 0.44), (-w * 1.02, h * 0.10)]
        poly = [self.p(*rot(x, y)) for x, y in shape]
        d.polygon(poly, fill=MOUTH)
        if tongue:
            tx, ty = rot(w * 0.12, h * 0.34)
            d.ellipse(self.box(tx - w * 0.42, ty - h * 0.16, tx + w * 0.42, ty + h * 0.22), fill=GUM)
        s = seed
        def rr():
            nonlocal s
            s = (s * 16807) % 2147483647
            return s / 2147483647
        if top_teeth:
            span = 1.76 * w / top_teeth
            for i in range(top_teeth):
                if i == gap:
                    continue                             # a missing tooth
                x0 = -w * 0.86 + i * span + 2
                th = h * (0.34 + rr() * 0.16)
                y0 = -h * 0.40 + (0.04 * h if i in (0, top_teeth - 1) else 0)
                q = [rot(x0, y0), rot(x0 + span - 3, y0), rot(x0 + span - 4 - rr() * 4, y0 + th), rot(x0 + 1 + rr() * 3, y0 + th * (0.8 + rr() * 0.2))]
                d.polygon([self.p(*v) for v in q], fill=TOOTH, outline=INK, width=SS * 2)
        if bottom_teeth:
            span = 1.3 * w / bottom_teeth
            for i in range(bottom_teeth):
                x0 = -w * 0.62 + i * span + 3
                th = h * (0.26 + rr() * 0.12)
                y0 = h * 0.48 - (0.10 * h if i in (0, bottom_teeth - 1) else 0)
                q = [rot(x0, y0), rot(x0 + span - 3, y0), rot(x0 + span - 8, y0 - th), rot(x0 + 2, y0 - th)]
                d.polygon([self.p(*v) for v in q], fill=TOOTH, outline=INK, width=SS * 2)
        d.line(poly + [poly[0]], fill=INK, width=SS * OUT, joint="curve")

    def small_mouth(self, cx=256, cy=344, w=26, h=22, tilt=-0.08, tooth=True):
        self.mouth(cx, cy, w, h, tilt, top_teeth=2 if tooth else 0, gap=-1, tongue=False, seed=7)

    def stitches(self, cx=256, cy=346, w=54):
        self.d.line([self.p(cx - w, cy), self.p(cx + w, cy + 4)], fill=INK, width=SS * 8)
        for k in range(6):
            x = cx - w + 10 + k * (2 * w - 20) / 5
            self.d.line([self.p(x - 3, cy - 12), self.p(x + 3, cy + 14)], fill=INK, width=SS * 6)


EY, GAP = 214, 74


def atlas(d):
    c = Cell(d, 0)                                   # droopy: big left eye, small half-shut right eye, slanted open mouth
    c.eye(256 - GAP - 4, EY, 50, 64, look=(-0.3, 0.2), pupil=9, lid=0.22, lid_tilt=0.06)
    c.eye(256 + GAP + 2, EY + 8, 40, 50, look=(0.5, 0.3), pupil=8, lid=0.46, lid_tilt=-0.08)
    c.mouth(cy=338, w=64, h=60, tilt=0.16, top_teeth=4, gap=2, seed=3)
    c = Cell(d, 1)                                   # droopy left: both lids heavy, pupils off to the side, mouth hanging
    c.eye(256 - GAP, EY + 4, 44, 56, look=(-0.9, 0.2), pupil=8, lid=0.42, lid_tilt=0.08)
    c.eye(256 + GAP + 6, EY, 48, 62, look=(-0.6, 0.1), pupil=9, lid=0.30, lid_tilt=-0.04)
    c.mouth(cy=342, w=56, h=56, tilt=-0.14, top_teeth=4, gap=1, seed=9)
    c = Cell(d, 2)                                   # snarl / screamer: angry brows, wide eyes, huge mouth with top + bottom teeth
    for sx, rx, ry in ((-1, 50, 60), (1, 46, 56)):
        c.eye(256 + sx * GAP, EY + 6, rx, ry, look=(0, 0.25), pupil=8, lid=0.26, lid_tilt=sx * 0.12)
        c.brow(256 + sx * GAP, EY - 72, sx, "angry")
    c.mouth(cy=350, w=74, h=86, tilt=0.06, top_teeth=6, bottom_teeth=4, gap=4, seed=5)
    c = Cell(d, 3)                                   # blank: white eyes, no pupils, lids, slack open mouth
    c.eye(256 - GAP, EY, 48, 60, pupil=0, lid=0.34, lid_tilt=0.05)
    c.eye(256 + GAP, EY + 6, 42, 52, pupil=0, lid=0.40, lid_tilt=-0.05)
    c.mouth(cy=344, w=44, h=48, tilt=0.2, top_teeth=3, gap=1, seed=11)
    c = Cell(d, 4)                                   # mom soft: sad worried lids, gentle closed-ish mouth with one tooth
    for sx in (-1, 1):
        c.eye(256 + sx * GAP, EY, 46, 58, look=(0, 0.15), pupil=12, lid=0.32, lid_tilt=-sx * 0.07)
        c.brow(256 + sx * GAP, EY - 72, sx, "worried")
    c.small_mouth()
    c = Cell(d, 5)                                   # mom looks down
    for sx in (-1, 1):
        c.eye(256 + sx * GAP, EY + 4, 46, 58, look=(0, 0.95), pupil=12, lid=0.46, lid_tilt=-sx * 0.07)
        c.brow(256 + sx * GAP, EY - 70, sx, "worried")
    c.small_mouth(w=22, h=18, tooth=False)
    c = Cell(d, 6)                                   # mom tear
    for sx in (-1, 1):
        c.eye(256 + sx * GAP, EY, 46, 58, look=(0, 0.25), pupil=12, lid=0.34, lid_tilt=-sx * 0.07)
        c.brow(256 + sx * GAP, EY - 72, sx, "worried")
        cx = 256 + sx * (GAP + 28)
        c.d.ellipse(c.box(cx - 10, EY + 70, cx + 10, EY + 104), fill=TEAR, outline=INK, width=SS * 3)
    c.small_mouth(w=24, h=20, tooth=False)
    c = Cell(d, 7)                                   # sunken socket: one dark socket, one small white eye, stitched mouth
    c.eye(256 - GAP, EY + 2, 48, 58, look=(0.2, 0.1), socket=True)
    c.eye(256 + GAP, EY + 4, 40, 50, look=(0.7, 0.2), pupil=7, lid=0.36, lid_tilt=-0.1)
    c.mouth(cy=344, w=58, h=50, tilt=-0.18, top_teeth=5, gap=3, seed=13)


def main():
    im = Image.new("RGBA", (4 * C, 2 * C), (0, 0, 0, 0))
    atlas(ImageDraw.Draw(im))
    im = im.resize((2048, 1024), Image.LANCZOS)
    im.save(ASSETS / "faces_zombie_ref.png")
    print("wrote", ASSETS / "faces_zombie_ref.png")


if __name__ == "__main__":
    main()
