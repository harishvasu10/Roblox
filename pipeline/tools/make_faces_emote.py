"""Strong-emotion face atlases for the main cast (Harish 2026-12-14, Short #4 v4.6: "the character's face doesn't have any
different reactions as in the script feeling").

The SensBlox atlases (make_faces_sens.py) drew almost every mood with the same eyes and a tiny dash mouth, so scared,
worried, lost, angry and neutral looked identical at Short size. These keep the SensBlox look (oval white eyes, thick
outline, small pupils) but push every mood the way cartoon faces do:
  * THICK, long eyebrows whose angle carries the feeling (sad = inner ends up, angry = sharp V, shocked = high arches)
  * eyelids that cut the eyes (sad droop, angry slant, determined squint, relieved half-close)
  * BIG mouths: open frowns, O mouths, toothy grins, wails, gritted teeth, with a dark throat and tongue
  * extras: tear streams, sweat drop, blush
Same 24 cells/names as the other atlases, so setFace() names stay the same:
  faces_emote.png  0 neutral 1 happy 2 scared 3 shocked 4 asleep 5 creepy 6 relieved 7 crying
  faces2_emote.png 8 grin 9 stare 10 giggle 11 determined 12 lost 13 shivering 14 scream 15 hollow
  faces3_emote.png 16 talk_half 17 talk_open 18 worried 19 worried_talk 20 angry 21 angry_talk 22 hypnotized 23 determined_talk
Turn on with useEmoteFaces() in web/lib/roblox.js before loading characters.
Run: python tools/make_faces_emote.py ; sheet: python tools/make_faces_emote.py --sheet /tmp/emote.jpg
"""
import math
import sys
from pathlib import Path
from PIL import Image, ImageDraw

SS = 2
C = 512 * SS
ASSETS = Path(__file__).resolve().parent.parent / "assets"
INK = (18, 18, 22, 255)
WHITE = (255, 255, 255, 255)
THROAT = (70, 14, 22, 255)
TONGUE = (232, 92, 112, 255)
BLUSH = (255, 112, 135, 160)
TEAR = (110, 195, 255, 240)
EY, GAP, RX, RY, OUT = 210, 74, 46, 58, 11
BROW = 17


def s(v):
    return int(round(v * SS))


class Cell:
    def __init__(self, d, i):
        self.d, self.ox, self.oy = d, (i % 4) * C, (i // 4) * C

    def p(self, x, y):
        return self.ox + s(x), self.oy + s(y)

    def box(self, x0, y0, x1, y1):
        a, b = self.p(x0, y0), self.p(x1, y1)
        return [a[0], a[1], min(a[0], b[0]) if False else b[0], b[1]]

    def line(self, pts, w):
        self.d.line([self.p(*q) for q in pts], fill=INK, width=s(w), joint="curve")
        for q in (pts[0], pts[-1]):   # round caps
            x, y = q; r = w / 2
            self.d.ellipse(self.box(x - r, y - r, x + r, y + r), fill=INK)

    # ---- eyes ----
    def eyes(self, look=(0, 0), pupil=15, rx=RX, ry=RY, y=EY, lid=None, lid_k=0.0):
        """lid: None | 'sad' (droop to the outside) | 'angry' (slant down to the inside) | 'half' (flat) | 'squint'."""
        for sx in (-1, 1):
            cx = 256 + sx * GAP
            bb = self.box(cx - rx, y - ry, cx + rx, y + ry)
            self.d.ellipse(bb, fill=WHITE, outline=INK, width=s(OUT))
            if pupil:
                px = cx + look[0] * (rx - OUT - pupil - 4); py = y + look[1] * (ry - OUT - pupil - 4)
                self.d.ellipse(self.box(px - pupil, py - pupil, px + pupil, py + pupil), fill=INK)
                self.d.ellipse(self.box(px - pupil * 0.35 - 3, py - pupil * 0.55 - 3, px - pupil * 0.35 + 3, py - pupil * 0.55 + 3), fill=WHITE)
            if lid:
                top = y - ry - 4
                if lid == "half":
                    yy = y - ry + 2 * ry * lid_k; a, b = (cx - rx - 2, top), (cx + rx + 2, yy)
                    poly = [self.p(cx - rx - 4, top - 4), self.p(cx + rx + 4, top - 4), self.p(cx + rx + 4, yy), self.p(cx - rx - 4, yy)]
                    edge = [(cx - rx, yy), (cx + rx, yy)]
                else:
                    k = lid_k
                    lo, hi = y - ry + 2 * ry * k, y - ry + 2 * ry * k * 0.25
                    if lid == "sad":          # inner end high, outer end low
                        yi, yo = hi, lo
                    elif lid == "angry":      # inner end low, outer end high
                        yi, yo = lo, hi
                    else:                     # squint: both mid
                        yi = yo = (lo + hi) / 2
                    xi, xo = cx - sx * (rx + 4), cx + sx * (rx + 4)
                    poly = [self.p(xi, top - 6), self.p(xo, top - 6), self.p(xo, yo), self.p(xi, yi)]
                    edge = [(xi + sx * 6, yi), (xo - sx * 6, yo)]
                # skin-coloured lid = clear area (transparent), then the lid line in ink; the eye outline outside stays
                self.d.polygon(poly, fill=(0, 0, 0, 0))
                self.d.arc(bb, 0, 360, fill=INK, width=s(OUT))
                self._clip_outline(cx, y, rx, ry, poly)
                self.line(edge, 12)

    def _clip_outline(self, cx, y, rx, ry, poly):
        # re-draw only the white+outline part below the lid: simplest is to erase above the lid line inside the eye box
        pass

    def closed(self, kind="down", y=EY):
        """kind: 'down' = sleeping arcs (blink), 'up' = ^ ^ happy, 'squeeze' = > < crying."""
        for sx in (-1, 1):
            cx = 256 + sx * GAP
            if kind == "down":
                self.d.arc(self.box(cx - 44, y - 30, cx + 44, y + 24), 15, 165, fill=INK, width=s(13))
            elif kind == "up":
                self.d.arc(self.box(cx - 46, y - 22, cx + 46, y + 46), 195, 345, fill=INK, width=s(17))
            else:
                self.line([(cx - sx * 36, y - 24), (cx + sx * 26, y + 2), (cx - sx * 36, y + 26)], 14)

    # ---- brows ----
    def brows(self, kind="flat", y=None):
        y = y if y is not None else EY - RY - 26
        for sx in (-1, 1):
            cx = 256 + sx * GAP
            i, o = cx - sx * 38, cx + sx * 40       # inner / outer end x
            if kind == "flat":
                self.line([(i, y + 2), (o, y)], BROW)
            elif kind == "sad":
                self.line([(i, y - 22), (o, y + 10)], BROW)
            elif kind == "worried":
                self.line([(i, y - 30), ((i + o) / 2, y - 18), (o, y + 2)], BROW)
            elif kind == "angry":
                self.line([(i + sx * 4, y + 24), (o, y - 14)], BROW + 2)
            elif kind == "determined":
                self.line([(i, y + 14), (o, y - 4)], BROW)
            elif kind == "high":
                self.d.arc(self.box(cx - 42, y - 44, cx + 42, y + 6), 200, 340, fill=INK, width=s(BROW))
            elif kind == "soft":
                self.d.arc(self.box(cx - 40, y - 24, cx + 40, y + 18), 205, 335, fill=INK, width=s(BROW - 3))

    # ---- mouths ----
    def m_line(self, w=40, y=346, tilt=0):
        self.line([(256 - w, y + tilt), (256 + w, y - tilt)], 13)

    def m_smile(self, w=58, y=318, h=50):
        self.d.arc(self.box(256 - w, y - h, 256 + w, y + h * 0.6), 25, 155, fill=INK, width=s(12))

    def m_frown(self, w=64, y=348, h=56):
        self.d.arc(self.box(256 - w, y, 256 + w, y + h * 1.6), 205, 335, fill=INK, width=s(15))

    def m_open_smile(self, w=82, y=322, h=92, teeth=True):
        bb = self.box(256 - w, y - h * 0.45, 256 + w, y + h * 0.75)
        self.d.chord(bb, 0, 180, fill=THROAT, outline=INK, width=s(10))
        if teeth:
            self.d.rectangle(self.box(256 - w * 0.78, y - 2, 256 + w * 0.78, y + h * 0.13), fill=WHITE)
        self.d.chord(self.box(256 - w * 0.5, y + h * 0.22, 256 + w * 0.5, y + h * 0.72), 0, 180, fill=TONGUE)
        self.d.chord(bb, 0, 180, outline=INK, width=s(10))

    def m_open_frown(self, w=70, y=392, h=90, teeth=False):
        bb = self.box(256 - w, y - h * 0.55, 256 + w, y + h * 0.75)
        self.d.chord(bb, 180, 360, fill=THROAT, outline=INK, width=s(10))
        if teeth:
            self.d.chord(self.box(256 - w * 0.75, y - h * 0.48, 256 + w * 0.75, y - h * 0.1), 180, 360, fill=WHITE)
        self.d.chord(self.box(256 - w * 0.45, y - h * 0.2, 256 + w * 0.45, y + h * 0.2), 180, 360, fill=TONGUE)
        self.d.chord(bb, 180, 360, outline=INK, width=s(10))

    def m_o(self, w=30, h=46, y=350, tongue=True):
        bb = self.box(256 - w, y - h, 256 + w, y + h)
        self.d.ellipse(bb, fill=THROAT, outline=INK, width=s(10))
        if tongue:
            self.d.chord(self.box(256 - w * 0.6, y + h * 0.15, 256 + w * 0.6, y + h * 0.85), 180, 360, fill=TONGUE)
            self.d.ellipse(bb, outline=INK, width=s(10))

    def m_scream(self, w=64, h=96, y=376):
        bb = self.box(256 - w, y - h * 0.6, 256 + w, y + h * 0.75)
        self.d.ellipse(bb, fill=THROAT, outline=INK, width=s(11))
        self.d.chord(self.box(256 - w * 0.78, y - h * 0.6 + 6, 256 + w * 0.78, y - h * 0.2), 180, 360, fill=WHITE)
        self.d.chord(self.box(256 - w * 0.55, y + h * 0.15, 256 + w * 0.55, y + h * 0.7), 180, 360, fill=TONGUE)
        self.d.ellipse(bb, outline=INK, width=s(11))

    def m_teeth(self, w=64, h=44, y=350):           # gritted teeth (angry / determined)
        bb = self.box(256 - w, y - h / 2, 256 + w, y + h / 2)
        self.d.rounded_rectangle(bb, radius=s(10), fill=WHITE, outline=INK, width=s(9))
        self.d.line([self.p(256 - w + 6, y), self.p(256 + w - 6, y)], fill=INK, width=s(5))
        for k in (-0.5, 0, 0.5):
            self.d.line([self.p(256 + w * k, y - h / 2 + 4), self.p(256 + w * k, y + h / 2 - 4)], fill=INK, width=s(5))

    def m_wavy(self, w=62, y=352, a=12):
        pts = [(256 - w + i * (2 * w / 8), y + (a if i % 2 else -a)) for i in range(9)]
        self.line(pts, 13)

    def m_wail(self, w=76, y=404, h=104):             # crying: wide downturned open mouth
        self.m_open_frown(w=w, y=y, h=h, teeth=True)

    # ---- extras ----
    def tears(self, streams=True, y=EY):
        for sx in (-1, 1):
            cx = 256 + sx * GAP
            if streams:
                self.d.rounded_rectangle(self.box(cx - 13, y + 22, cx + 13, 480), radius=s(12), fill=TEAR)
            else:
                self.d.ellipse(self.box(cx + sx * 30 - 10, y + 50, cx + sx * 30 + 10, y + 80), fill=TEAR)

    def tear_one(self):
        cx = 256 - GAP + 30
        self.d.polygon([self.p(cx, EY + 40), self.p(cx - 11, EY + 70), self.p(cx + 11, EY + 70)], fill=TEAR)
        self.d.ellipse(self.box(cx - 12, EY + 60, cx + 12, EY + 84), fill=TEAR)

    def sweat(self):
        self.d.polygon([self.p(410, 96), self.p(392, 150), self.p(428, 150)], fill=TEAR)
        self.d.ellipse(self.box(390, 132, 430, 172), fill=TEAR)

    def blush(self, a=160):
        for sx in (-1, 1):
            cx = 256 + sx * (GAP + 18)
            self.d.ellipse(self.box(cx - 32, 290, cx + 32, 318), fill=(BLUSH[0], BLUSH[1], BLUSH[2], a))


def lidded(c, lid, k, look=(0, 0), pupil=15, ry=RY):
    """eyes cut by a lid: draw the full eye, then paint the lid region clear and redraw its edge."""
    c.eyes(look=look, pupil=pupil, ry=ry)
    img = c.d._image
    for sx in (-1, 1):
        cx = 256 + sx * GAP
        top = EY - ry - 8
        lo, hi = EY - ry + 2 * ry * k, EY - ry + 2 * ry * k * 0.3
        if lid == "sad":
            yi, yo = hi, lo
        elif lid == "angry":
            yi, yo = lo, hi
        else:
            yi = yo = (lo + hi) / 2 if lid == "squint" else EY - ry + 2 * ry * k
        xi, xo = cx - sx * (RX + OUT), cx + sx * (RX + OUT)
        mask = Image.new("L", img.size, 0); md = ImageDraw.Draw(mask)
        md.polygon([c.p(xi, top - 10), c.p(xo, top - 10), c.p(xo, yo), c.p(xi, yi)], fill=255)
        img.paste((0, 0, 0, 0), (0, 0), mask)
        # lid edge, clipped to the eye width
        c.line([(xi + sx * 2, yi), (xo - sx * 2, yo)], 13)


def atlas(d, which):
    cells = []
    for i in range(8):
        cells.append(Cell(d, i))
    return cells


def draw_1(d):
    c = atlas(d, 1)
    # 0 neutral
    c[0].brows("flat"); c[0].eyes(); c[0].m_line()
    # 1 happy: ^ ^ eyes, big open smile, blush
    c[1].closed("up"); c[1].m_open_smile(); c[1].blush()
    # 2 scared: worried brows, wide eyes tiny pupils, open trembling frown, sweat drop
    c[2].brows("worried"); c[2].eyes(pupil=10, ry=RY + 4); c[2].m_open_frown(w=62, h=84, teeth=True); c[2].sweat()
    # 3 shocked: high brows, huge eyes, pin pupils, tall O mouth
    c[3].brows("high", y=EY - RY - 40); c[3].eyes(pupil=8, rx=RX + 6, ry=RY + 8); c[3].m_o(w=40, h=62, y=372)
    # 4 asleep / blink: closed lids, small neutral mouth
    c[4].brows("flat"); c[4].closed("down"); c[4].m_line(w=26)
    # 5 creepy: wide toothy grin
    c[5].brows("angry"); c[5].eyes(pupil=7); c[5].m_open_smile(w=88, h=60)
    # 6 relieved: soft brows, half-closed eyes, gentle open smile, light blush
    lidded(c[6], "half", 0.42, look=(0, 0.3)); c[6].brows("soft"); c[6].m_open_smile(w=62, h=68, teeth=False); c[6].blush(110)
    # 7 crying: worried brows, squeezed eyes, tear streams, wailing mouth
    c[7].brows("worried"); c[7].closed("squeeze"); c[7].tears(); c[7].m_wail()


def draw_2(d):
    c = atlas(d, 2)
    # 8 grin
    c[0].brows("high"); c[0].eyes(look=(0, -0.1)); c[0].m_open_smile(w=92, h=84)
    # 9 stare: flat heavy lids, flat mouth
    lidded(c[1], "half", 0.38, pupil=14); c[1].brows("flat", y=EY - RY - 14); c[1].m_line(w=40)
    # 10 giggle
    c[2].closed("up"); c[2].m_open_smile(w=60, h=62, teeth=False); c[2].blush()
    # 11 determined: brows down to the inside, squint, gritted teeth
    lidded(c[3], "angry", 0.32); c[3].brows("determined"); c[3].m_teeth(w=56, h=38)
    # 12 lost (sad): sad brows, droopy lids, eyes down, big frown, one tear
    lidded(c[4], "sad", 0.42, look=(0, 0.75)); c[4].brows("sad"); c[4].m_frown(w=62); c[4].tear_one()
    # 13 shivering: worried brows, small pupils, wavy mouth
    c[5].brows("worried"); c[5].eyes(pupil=10); c[5].m_wavy()
    # 14 scream: very high brows, huge eyes, huge open mouth
    c[6].brows("worried", y=EY - RY - 34); c[6].eyes(pupil=7, rx=RX + 6, ry=RY + 8); c[6].m_scream()
    # 15 hollow: black eyes
    for sx in (-1, 1):
        cx = 256 + sx * GAP; c[7].d.ellipse(c[7].box(cx - RX, EY - RY, cx + RX, EY + RY), fill=(10, 10, 12, 255))
    c[7].m_o(w=20, h=30, tongue=False)


def draw_3(d):
    c = atlas(d, 3)
    # 16 talk_half / 17 talk_open (neutral)
    c[0].brows("flat"); c[0].eyes(); c[0].m_o(w=36, h=24, y=348, tongue=False)
    c[1].brows("flat"); c[1].eyes(); c[1].m_open_smile(w=60, h=72, teeth=True)
    # 18 worried / 19 worried_talk
    c[2].brows("worried"); c[2].eyes(look=(0, -0.2), pupil=12); c[2].m_frown(w=58, y=350)
    c[3].brows("worried"); c[3].eyes(look=(0, -0.2), pupil=12); c[3].m_o(w=38, h=44, y=360)
    # 20 angry / 21 angry_talk
    lidded(c[4], "angry", 0.4); c[4].brows("angry"); c[4].m_teeth()
    lidded(c[5], "angry", 0.4); c[5].brows("angry"); c[5].m_open_frown(w=72, y=396, h=92, teeth=True)
    # 22 hypnotized: spiral eyes
    for sx in (-1, 1):
        cx = 256 + sx * GAP
        c[6].d.ellipse(c[6].box(cx - RX, EY - RY, cx + RX, EY + RY), fill=WHITE, outline=INK, width=s(OUT))
        pts = [(cx + math.cos(a) * a * 3.2, EY + math.sin(a) * a * 3.6) for a in [i * 0.25 for i in range(56)]]
        c[6].line(pts, 7)
    c[6].m_o(w=16, h=16, tongue=False)
    # 23 determined_talk
    lidded(c[7], "angry", 0.32); c[7].brows("determined"); c[7].m_open_frown(w=64, y=388, h=80, teeth=True)


def build():
    for name, fn in (("faces_emote.png", draw_1), ("faces2_emote.png", draw_2), ("faces3_emote.png", draw_3)):
        img = Image.new("RGBA", (4 * C, 2 * C), (0, 0, 0, 0))
        fn(ImageDraw.Draw(img))
        img.resize((4 * C // SS, 2 * C // SS), Image.LANCZOS).save(ASSETS / name)
        print("wrote", ASSETS / name)


if __name__ == "__main__":
    build()
    if "--sheet" in sys.argv:
        out = sys.argv[sys.argv.index("--sheet") + 1]
        names = ["neutral", "happy", "scared", "shocked", "asleep", "creepy", "relieved", "crying", "grin", "stare", "giggle", "determined",
                 "lost", "shivering", "scream", "hollow", "talk_half", "talk_open", "worried", "worried_talk", "angry", "angry_talk", "hypnotized", "determined_talk"]
        S = Image.new("RGB", (6 * 256, 4 * 290), (214, 178, 140)); dd = ImageDraw.Draw(S)
        for a, f in enumerate(("faces_emote.png", "faces2_emote.png", "faces3_emote.png")):
            im = Image.open(ASSETS / f)
            for k in range(8):
                i = a * 8 + k; cell = im.crop(((k % 4) * 512, (k // 4) * 512, (k % 4 + 1) * 512, (k // 4 + 1) * 512)).resize((256, 256))
                x, y = (i % 6) * 256, (i // 6) * 290
                S.paste(cell, (x, y), cell); dd.text((x + 8, y + 262), f"{i} {names[i]}", fill=(0, 0, 0))
        S.save(out, quality=88); print(out)
