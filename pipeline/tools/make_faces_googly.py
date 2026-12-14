"""Competitor-style face atlases (Harish 2026-12-12: "maintain eyes like the reference images").

Gneef/Volze faces: two BIG round white eyes with a thick black outline and a solid black pupil that moves
to show where the character looks, small simple mouth; happy = closed ^ ^ eyes + blush + open smile.
Same cell layout as make_faces.py (4 x 2 cells of 512 px), so setFace() names stay the same:
  faces_googly.png : 0 neutral 1 happy 2 scared 3 shocked 4 asleep 5 creepy 6 relieved 7 crying
  faces2_googly.png: 8 grin 9 stare 10 giggle 11 determined 12 lost 13 shivering 14 scream 15 hollow
Run: python tools/make_faces_googly.py   (drawn at 2x, then downsampled for clean edges)
"""
from pathlib import Path
from PIL import Image, ImageDraw

SS = 2
C = 512 * SS
ASSETS = Path(__file__).resolve().parent.parent / "assets"
INK = (18, 18, 22, 255)
WHITE = (255, 255, 255, 255)
BLUSH = (255, 120, 140, 150)
TEAR = (120, 200, 255, 235)
TONGUE = (235, 90, 110, 255)

EY, GAP, R, OUTL = 212, 84, 75, 11      # eye centre y, half distance between eyes, radius, outline (1x px)


def s(v):
    return int(round(v * SS))


class Cell:
    def __init__(self, d, i):
        self.d, self.ox, self.oy = d, (i % 4) * C, (i // 4) * C

    def p(self, x, y):
        return self.ox + s(x), self.oy + s(y)

    def box(self, x0, y0, x1, y1):
        a, b = self.p(x0, y0), self.p(x1, y1)
        return [a[0], a[1], b[0], b[1]]

    def eyes(self, look=(0, 0), pupil=30, rx=R, ry=R, gap=GAP, y=EY, lids=None, both_look=None):
        """look: pupil offset as a fraction of the free room (-1..1, +x right, +y down)."""
        for sx in (-1, 1):
            cx = 256 + sx * gap
            self.d.ellipse(self.box(cx - rx, y - ry, cx + rx, y + ry), fill=WHITE, outline=INK, width=s(OUTL))
            lx, ly = look
            room_x, room_y = rx - OUTL - pupil - 2, ry - OUTL - pupil - 2
            px, py = cx + lx * room_x, y + ly * room_y
            if pupil:
                self.d.ellipse(self.box(px - pupil, py - pupil, px + pupil, py + pupil), fill=INK)
            if lids == "half":         # flat upper lid: bored / determined
                self.d.chord(self.box(cx - rx, y - ry, cx + rx, y + ry), 180, 360, fill=INK)
            elif lids in ("worried", "angry"):   # eyebrow bar: worried = inner end up, angry = inner end down
                inner, outer = (y - ry - 34, y - ry - 12) if lids == "worried" else (y - ry - 4, y - ry - 30)
                self.d.line([self.p(cx - sx * 44, inner), self.p(cx + sx * 44, outer)], fill=INK, width=s(15))

    def closed_happy(self, y=EY + 10, w=58):
        for sx in (-1, 1):
            cx = 256 + sx * GAP
            self.d.arc(self.box(cx - w, y - w * 0.6, cx + w, y + w * 0.9), 200, 340, fill=INK, width=s(13))

    def closed_line(self, y=EY + 10, w=50):
        for sx in (-1, 1):
            cx = 256 + sx * GAP
            self.d.arc(self.box(cx - w, y - 40, cx + w, y + 20), 20, 160, fill=INK, width=s(12))

    def blush(self):
        for sx in (-1, 1):
            cx = 256 + sx * 150
            self.d.ellipse(self.box(cx - 34, 300, cx + 34, 330), fill=BLUSH)
            for k in (-14, 0, 14):
                self.d.line([self.p(cx + k + 6, 304), self.p(cx + k - 4, 326)], fill=(230, 80, 110, 200), width=s(4))

    def mouth_line(self, w=36, y=345, tilt=0):
        self.d.line([self.p(256 - w, y + tilt), self.p(256 + w, y - tilt)], fill=INK, width=s(9))

    def smile(self, w=70, y=300, h=60, width=10):
        self.d.arc(self.box(256 - w, y, 256 + w, y + h), 20, 160, fill=INK, width=s(width))

    def frown(self, w=45, y=340, h=40):
        self.d.arc(self.box(256 - w, y, 256 + w, y + h), 200, 340, fill=INK, width=s(10))

    def open_smile(self, w=62, y=290, h=95, tongue=True):
        self.d.chord(self.box(256 - w, y - h * 0.5, 256 + w, y + h * 0.5 + 10), 0, 180, fill=INK)
        if tongue:
            self.d.chord(self.box(256 - w * 0.55, y + h * 0.05, 256 + w * 0.55, y + h * 0.5 + 6), 0, 180, fill=TONGUE)

    def o_mouth(self, w=16, h=20, y=340):
        self.d.ellipse(self.box(256 - w, y - h, 256 + w, y + h), fill=INK)

    def tears(self):
        for sx in (-1, 1):
            cx = 256 + sx * GAP
            self.d.rounded_rectangle(self.box(cx - 13, EY + R - 4, cx + 13, 470), radius=s(12), fill=TEAR)

    def sweat(self):
        self.d.polygon([self.p(420, 100), self.p(400, 160), self.p(440, 160)], fill=TEAR)
        self.d.ellipse(self.box(398, 140, 442, 184), fill=TEAR)


def atlas_1(d):
    c = Cell(d, 0); c.eyes(look=(0.15, 0.2)); c.mouth_line(w=26, y=342)                       # neutral
    c = Cell(d, 1); c.eyes(look=(0, 0.1)); c.smile()                                         # happy
    c = Cell(d, 2); c.eyes(look=(0, -0.2), pupil=20, rx=R + 4, ry=R + 10, lids="worried")    # scared
    c.d.arc(c.box(226, 335, 286, 360), 200, 340, fill=INK, width=s(9)); c.sweat()
    c = Cell(d, 3); c.eyes(look=(0, -0.6), pupil=22, rx=R + 6, ry=R + 6); c.o_mouth()        # shocked (ref 3)
    c = Cell(d, 4); c.closed_line(); c.o_mouth(w=10, h=8, y=345)                             # asleep
    c = Cell(d, 5); c.eyes(look=(0, 0), pupil=9)                                              # creepy grin
    c.d.chord(c.box(70, 230, 442, 430), 5, 175, fill=INK)
    for k in range(9):
        x = 105 + k * 34
        c.d.rectangle(c.box(x, 333, x + 28, 360), fill=WHITE)
    c = Cell(d, 6); c.closed_happy(); c.blush(); c.open_smile()                               # relieved / laughing (ref 4)
    c = Cell(d, 7); c.eyes(look=(0, 0.35), pupil=26, lids="worried"); c.tears(); c.frown()   # crying


def atlas_2(d):
    c = Cell(d, 0); c.eyes(look=(0.5, 0.35), pupil=28, lids="half")                          # grin (sly)
    c.d.chord(c.box(150, 255, 362, 375), 0, 180, fill=INK)
    c.d.rectangle(c.box(170, 315, 342, 333), fill=WHITE)
    c = Cell(d, 1); c.eyes(look=(0, 0), pupil=34); c.mouth_line(w=18, y=345)                  # stare
    c = Cell(d, 2); c.closed_happy(); c.blush(); c.smile(w=50, y=300, h=50)                  # giggle
    c = Cell(d, 3); c.eyes(look=(0, 0.1), pupil=28, lids="angry"); c.mouth_line(w=34, y=345) # determined
    c = Cell(d, 4); c.eyes(look=(-0.85, 0.25), pupil=28); c.mouth_line(w=18, y=345, tilt=3) # lost / side look (ref 1)
    c = Cell(d, 5); c.eyes(look=(0, 0), pupil=18, rx=R + 2, ry=R + 8, lids="worried")         # shivering
    for k in range(5):
        c.d.line([c.p(196 + k * 24, 345 + (6 if k % 2 else -6)), c.p(220 + k * 24, 345 + (-6 if k % 2 else 6))],
                 fill=INK, width=s(8))
    c = Cell(d, 6); c.eyes(look=(0, -0.2), pupil=14, rx=R + 8, ry=R + 12, lids="worried")     # scream
    c.d.ellipse(c.box(206, 300, 306, 440), fill=INK)
    c.d.ellipse(c.box(226, 380, 286, 432), fill=TONGUE)
    c = Cell(d, 7)                                                                            # hollow (no pupils)
    for sx in (-1, 1):
        cx = 256 + sx * GAP
        c.d.ellipse(c.box(cx - R, EY - R, cx + R, EY + R), fill=INK)
    c.o_mouth(w=22, h=34, y=350)


if __name__ == "__main__":
    for name, fn in (("faces_googly.png", atlas_1), ("faces2_googly.png", atlas_2)):
        img = Image.new("RGBA", (4 * C, 2 * C), (0, 0, 0, 0))
        fn(ImageDraw.Draw(img))
        img = img.resize((4 * C // SS, 2 * C // SS), Image.LANCZOS)
        img.save(ASSETS / name)
        print("wrote", ASSETS / name)
