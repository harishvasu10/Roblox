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

v5 (Harish 2026-12-14 13:07 IST, 7 more SensBlox frames: "exactly copy these zombies"): the lids are the SKIN (transparent
here, so the head colour shows) under a thick black lid line, no grey rings, tiny pupils, and much bigger mouths: black
inside, a close row of big white top teeth (a few bottom teeth on the screamers), almost no tongue.
"""
import math
from pathlib import Path

from PIL import Image, ImageDraw

SS = 3
C = 512 * SS
ASSETS = Path(__file__).resolve().parent.parent / "assets"
INK = (16, 14, 16, 255)
WHITE = (246, 246, 240, 255)
LID = (0, 0, 0, 0)                        # v5: the lid is the skin (transparent)
RING = (40, 44, 52, 70)
MOUTH = (14, 10, 12, 255)
GUM = (52, 20, 24, 255)
TOOTH = (244, 242, 232, 255)
TEAR = (120, 190, 235, 255)
K = 1.72                                   # v5: features fill the face like the refs (was 1.38)
OUT = 14                                  # outline width in cell px (Harish: thick outlines)


class Cell:
    def __init__(self, d, i):
        self.d, self.ox, self.oy = d, (i % 4) * C, (i // 4) * C

    def p(self, x, y):                               # K: features drawn bigger (reference eyes fill most of the face)
        x, y = 256 + (x - 256) * K, 292 + (y - 292) * K
        return (self.ox + x * SS, self.oy + y * SS)

    def box(self, x0, y0, x1, y1):
        return [self.p(x0, y0), self.p(x1, y1)]

    def eye(self, cx, cy, rx, ry, look=(0, 0), pupil=9, lid=0.3, lid_tilt=0.0, socket=False, ring=False):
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
                d.line([self.p(xa, edge(xa)), self.p(xb, edge(xb))], fill=INK, width=SS * 15)
        d.ellipse(self.box(cx - rx, cy - ry, cx + rx, cy + ry), outline=INK, width=SS * OUT)

    def shut(self, cx, cy, rx, up=False):          # v4.6: a closed eye (blink): one thick curved lid line
        n = 24; sgn = -1 if up else 1
        pts = [self.p(cx - rx + 2 * rx * k / n, cy + 10 + sgn * 16 * math.sin(math.pi * k / n)) for k in range(n + 1)]
        self.d.line(pts, fill=INK, width=SS * 13, joint="curve")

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


EY, GAP = 206, 70


def atlas(d):
    c = Cell(d, 0)                                   # droopy: one big round eye, one half-shut, a big open mouth, top teeth
    c.eye(256 - GAP - 4, EY, 48, 58, look=(-0.2, 0.1), pupil=7, lid=0.18, lid_tilt=0.08)
    c.eye(256 + GAP + 2, EY + 6, 42, 50, look=(0.4, 0.2), pupil=6, lid=0.44, lid_tilt=-0.10)
    c.mouth(cy=346, w=78, h=84, tilt=0.10, top_teeth=6, gap=-1, tongue=False, seed=3)
    c = Cell(d, 1)                                   # tired: both lids heavy, pupils aside, mouth hanging wide open
    c.eye(256 - GAP, EY + 4, 44, 54, look=(-0.8, 0.2), pupil=6, lid=0.42, lid_tilt=0.10)
    c.eye(256 + GAP + 6, EY, 46, 56, look=(-0.6, 0.1), pupil=7, lid=0.34, lid_tilt=-0.06)
    c.mouth(cy=350, w=70, h=88, tilt=-0.10, top_teeth=5, gap=3, tongue=False, seed=9)
    c = Cell(d, 2)                                   # screamer: angry slanted lids, huge mouth, top + bottom teeth
    for sx, rx, ry in ((-1, 48, 56), (1, 44, 52)):
        c.eye(256 + sx * GAP, EY + 6, rx, ry, look=(0, 0.2), pupil=6, lid=0.34, lid_tilt=sx * 0.16)
    c.mouth(cy=352, w=82, h=92, tilt=0.04, top_teeth=7, bottom_teeth=4, gap=-1, tongue=True, seed=5)
    c = Cell(d, 3)                                   # blank: white eyes, no pupils, slack open mouth
    c.eye(256 - GAP, EY, 46, 56, pupil=0, lid=0.36, lid_tilt=0.06)
    c.eye(256 + GAP, EY + 6, 42, 50, pupil=0, lid=0.42, lid_tilt=-0.06)
    c.mouth(cy=348, w=62, h=70, tilt=0.16, top_teeth=5, gap=2, tongue=False, seed=11)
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
    c = Cell(d, 7)                                   # socket: one black ringed socket with a pin pupil, one droopy eye, open mouth
    c.eye(256 - GAP, EY + 2, 46, 56, look=(0.2, 0.1), socket=True, ring=True)
    c.eye(256 + GAP, EY + 4, 40, 48, look=(0.6, 0.2), pupil=6, lid=0.40, lid_tilt=-0.12)
    c.mouth(cy=350, w=64, h=74, tilt=-0.16, top_teeth=5, gap=3, tongue=False, seed=13)


def reactions(d):
    """v4.6 (Harish 2026-12-14 16:27 IST: "face reactions ... even for zombies, different styles of eyes, mouths"): cells 8-15 of the
    4 x 4 atlas faces_zombie_ref16.png. 8 blink  9 snarl  10 jaw_drop  11 look_left  12 look_right  13 mom_blink  14 mom_smile  15 mom_up"""
    c = Cell(d, 8)                                   # blink: both eyes shut, mouth still hanging open
    c.shut(256 - GAP - 4, EY + 4, 46); c.shut(256 + GAP + 2, EY + 8, 42)
    c.mouth(cy=348, w=70, h=78, tilt=0.08, top_teeth=6, gap=-1, tongue=False, seed=3)
    c = Cell(d, 9)                                   # snarl: hard angry lids, teeth clenched top + bottom
    for sx in (-1, 1):
        c.eye(256 + sx * GAP, EY + 10, 44, 46, look=(0, 0.1), pupil=6, lid=0.42, lid_tilt=sx * 0.2)
    c.mouth(cy=350, w=84, h=62, tilt=-0.04, top_teeth=8, bottom_teeth=6, gap=-1, tongue=False, seed=17)
    c = Cell(d, 10)                                  # jaw drop: eyes wide, tiny pupils, a huge black mouth
    c.eye(256 - GAP - 4, EY - 4, 50, 60, look=(0, -0.1), pupil=5, lid=0.06)
    c.eye(256 + GAP + 4, EY, 46, 56, look=(0, -0.1), pupil=5, lid=0.12, lid_tilt=-0.04)
    c.mouth(cy=362, w=72, h=118, tilt=0.06, top_teeth=5, bottom_teeth=3, gap=2, tongue=True, seed=21)
    c = Cell(d, 11)                                  # looks left
    c.eye(256 - GAP, EY + 2, 46, 54, look=(-0.95, 0.1), pupil=7, lid=0.3, lid_tilt=0.06)
    c.eye(256 + GAP, EY + 6, 42, 50, look=(-0.95, 0.15), pupil=7, lid=0.38, lid_tilt=-0.06)
    c.mouth(cx=244, cy=348, w=66, h=70, tilt=0.18, top_teeth=5, gap=1, tongue=False, seed=23)
    c = Cell(d, 12)                                  # looks right
    c.eye(256 - GAP, EY + 6, 42, 50, look=(0.95, 0.15), pupil=7, lid=0.38, lid_tilt=0.06)
    c.eye(256 + GAP, EY + 2, 46, 54, look=(0.95, 0.1), pupil=7, lid=0.3, lid_tilt=-0.06)
    c.mouth(cx=268, cy=348, w=66, h=70, tilt=-0.18, top_teeth=5, gap=3, tongue=False, seed=29)
    c = Cell(d, 13)                                  # mom blink
    for sx in (-1, 1):
        c.shut(256 + sx * GAP, EY + 6, 46)
        c.brow(256 + sx * GAP, EY - 72, sx, "worried")
    c.small_mouth(w=22, h=18, tooth=False)
    c = Cell(d, 14)                                  # mom soft smile: gentle curved eyes, a small closed smile
    for sx in (-1, 1):
        c.eye(256 + sx * GAP, EY + 4, 46, 56, look=(0, 0.2), pupil=12, lid=0.4, lid_tilt=-sx * 0.05)
    n = 20; pts = [c.p(256 - 40 + 80 * k / n, 336 + 22 * math.sin(math.pi * k / n)) for k in range(n + 1)]
    d.line(pts, fill=INK, width=SS * 12, joint="curve")
    c = Cell(d, 15)                                  # mom looks up (at the family), worried brows
    for sx in (-1, 1):
        c.eye(256 + sx * GAP, EY, 46, 58, look=(0, -0.95), pupil=12, lid=0.2, lid_tilt=-sx * 0.05)
        c.brow(256 + sx * GAP, EY - 80, sx, "worried")
    c.small_mouth(w=24, h=22, tooth=True)


def main():
    im = Image.new("RGBA", (4 * C, 2 * C), (0, 0, 0, 0))
    atlas(ImageDraw.Draw(im))
    im.resize((2048, 1024), Image.LANCZOS).save(ASSETS / "faces_zombie_ref.png")
    im16 = Image.new("RGBA", (4 * C, 4 * C), (0, 0, 0, 0)); im16.paste(im, (0, 0))
    reactions(ImageDraw.Draw(im16))
    im16.resize((2048, 2048), Image.LANCZOS).save(ASSETS / "faces_zombie_ref16.png")
    print("wrote", ASSETS / "faces_zombie_ref.png", ASSETS / "faces_zombie_ref16.png")


if __name__ == "__main__":
    main()
