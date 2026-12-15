"""SensBlox expression set, copied from "A Stairway Rises" (Harish 2026-12-15: "analyze his character's face
movements, facial expressions, and copy them too"). Study: refs/sensblox_stairway_breakdown.md.

Two more atlases in the same Sens style (make_faces_sens.py), loaded by useSensFaces() as atlas 4 and 5:
  faces4_sens.png: 24 surprised_o 25 laugh 26 cry_open 27 sad_tear 28 content 29 frown 30 squint 31 side_glance
  faces6_sens.png: 40 creepy_in (giant kid grin that stays inside the face)
  faces5_sens.png: 32 laugh_wink 33 smile_open 34 awe_up 35 sob 36 terrified_tear 37 gasp 38 smirk 39 hurt
Their faces change on key words about every 0.5 s inside one shot; no lip-sync.
Run: python tools/make_faces_sens2.py
"""
from PIL import Image, ImageDraw
import make_faces_sens  # noqa: F401  (sets the Sens eye sizes and the SensCell class on make_faces_googly)
import make_faces_googly as g

INK, WHITE, TEAR, TONGUE, BLUSH = g.INK, g.WHITE, g.TEAR, g.TONGUE, g.BLUSH
TEAR_EDGE = (60, 140, 210, 255)
EY, GAP = g.EY, g.GAP
RX, RY = g.R * 0.96, g.R * 0.92          # cast v3 (Harish 10:43): round eyes like SensBlox
LW = 9                                    # thin brow/mouth line like theirs


class C(g.Cell):
    def brow(self, sx, kind="flat", lift=0):
        cx, top = 256 + sx * GAP, EY - RY - 16 - lift
        if kind == "flat":
            self.d.arc(self.box(cx - 30, top - 6, cx + 30, top + 14), 200, 340, fill=INK, width=g.s(LW))
        elif kind == "angry":             # inner end down
            self.d.line([self.p(cx - sx * 32, top + 12), self.p(cx + sx * 30, top - 12)], fill=INK, width=g.s(LW + 1))
        elif kind == "sad":               # inner end up
            self.d.line([self.p(cx - sx * 32, top - 14), self.p(cx + sx * 30, top + 6)], fill=INK, width=g.s(LW))
        elif kind == "high":
            self.d.arc(self.box(cx - 30, top - 22, cx + 30, top - 2), 200, 340, fill=INK, width=g.s(LW))

    def eye(self, sx, look=(0, 0), pupil=15, ry=RY, rx=RX, lid=None):
        cx = 256 + sx * GAP
        pupil = pupil * 0.8                # small dot pupils
        self.d.ellipse(self.box(cx - rx, EY - ry, cx + rx, EY + ry), fill=WHITE, outline=INK, width=g.s(g.OUTL))
        room_x, room_y = rx - g.OUTL - pupil - 3, ry - g.OUTL - pupil - 3
        px, py = cx + look[0] * room_x, EY + look[1] * room_y
        if pupil:
            self.d.ellipse(self.box(px - pupil, py - pupil, px + pupil, py + pupil), fill=INK)
        if lid:                           # upper lid: erase the eye above the lid line, then draw the line
            import math
            yl = EY - ry + 2 * ry * lid
            a1 = math.degrees(math.asin((yl - EY) / ry)) % 360
            a0 = 540 - a1 if a1 > 180 else 180 - a1
            self.d.chord(self.box(cx - rx - 1, EY - ry - 1, cx + rx + 1, EY + ry + 1), a0, a1, fill=(0, 0, 0, 0))
            half = rx * math.cos(math.radians(a1))
            self.d.line([self.p(cx - half - 3, yl), self.p(cx + half + 3, yl)], fill=INK, width=g.s(g.OUTL))
            self.d.arc(self.box(cx - rx, EY - ry, cx + rx, EY + ry), a1 - 360 if a1 > 180 else a1, a0, fill=INK, width=g.s(g.OUTL))

    def eyes2(self, **kw):
        for sx in (-1, 1):
            self.eye(sx, **kw)

    def shut(self, sx, kind="calm"):      # calm = soft down curve (content), tight = > < squeeze, happy = ^ arc
        cx = 256 + sx * GAP
        if kind == "calm":
            self.d.arc(self.box(cx - 34, EY - 18, cx + 34, EY + 22), 20, 160, fill=INK, width=g.s(10))
        elif kind == "happy":
            self.d.arc(self.box(cx - 36, EY - 10, cx + 36, EY + 40), 200, 340, fill=INK, width=g.s(10))
        elif kind == "tight":
            self.d.line([self.p(cx - sx * 30, EY - 18), self.p(cx + sx * 26, EY + 2)], fill=INK, width=g.s(10))
            self.d.line([self.p(cx + sx * 26, EY + 2), self.p(cx - sx * 30, EY + 20)], fill=INK, width=g.s(10))

    def tear(self, sx, y=EY + RY + 18, big=1.0):
        cx = 256 + sx * (GAP + 18)
        w, h = 24 * big, 50 * big
        pts = [self.p(cx, y - h * 0.6), self.p(cx + w, y + h * 0.25), self.p(cx, y + h * 0.55), self.p(cx - w, y + h * 0.25)]
        self.d.polygon(pts, fill=TEAR)
        self.d.ellipse(self.box(cx - w, y - w * 0.2, cx + w, y + h * 0.55), fill=TEAR, outline=TEAR_EDGE, width=g.s(3))

    def streak(self, sx):
        cx = 256 + sx * (GAP + 10)
        self.d.line([self.p(cx, EY + RY - 4), self.p(cx + sx * 6, 372)], fill=TEAR, width=g.s(14))

    def o(self, w=22, h=30, y=338, tongue=False):
        self.d.ellipse(self.box(256 - w, y - h, 256 + w, y + h), fill=INK)
        if tongue:
            self.d.chord(self.box(256 - w * 0.75, y, 256 + w * 0.75, y + h * 0.95), 0, 180, fill=TONGUE)

    def laugh(self, w=62, h=74, y=312, teeth=True):  # open D mouth, flat top with a tooth row, tongue
        self.d.chord(self.box(256 - w, y - h * 0.5, 256 + w, y + h * 0.9), 0, 180, fill=INK)
        if teeth:
            self.d.rectangle(self.box(256 - w * 0.86, y + h * 0.2, 256 + w * 0.86, y + h * 0.32), fill=WHITE)
        self.d.chord(self.box(256 - w * 0.55, y + h * 0.45, 256 + w * 0.55, y + h * 0.9), 0, 180, fill=TONGUE)

    def wail(self, w=44, h=60, y=330):   # crying open mouth: wide, downturned top
        self.d.chord(self.box(256 - w, y - h * 0.35, 256 + w, y + h * 0.85), 180, 360, fill=INK)
        self.d.ellipse(self.box(256 - w, y - h * 0.25, 256 + w, y + h * 0.55), fill=INK)
        self.d.chord(self.box(256 - w * 0.6, y + h * 0.1, 256 + w * 0.6, y + h * 0.55), 0, 180, fill=TONGUE)

    def curve(self, w=40, y=330, up=True, h=26, dx=0):
        a, b = (20, 160) if up else (200, 340)
        yy = y - h if up else y
        self.d.arc(self.box(256 + dx - w, yy, 256 + dx + w, yy + h * 2), a, b, fill=INK, width=g.s(LW))

    def line(self, w=26, y=338, tilt=0, dx=0):
        self.d.line([self.p(256 + dx - w, y + tilt), self.p(256 + dx + w, y - tilt)], fill=INK, width=g.s(LW))


def atlas_4(d):
    c = C(d, 0)                                              # 24 surprised_o ("legend says")
    c.brow(-1, "high"); c.brow(1, "high"); c.eyes2(ry=RY * 1.08, pupil=13); c.o(w=24, h=32, tongue=True)
    c = C(d, 1)                                              # 25 laugh ("laughed")
    c.brow(-1, "high"); c.brow(1, "high"); c.shut(-1, "happy"); c.shut(1, "happy"); c.laugh()
    c = C(d, 2)                                              # 26 cry_open ("cried"): wail + tear
    c.brow(-1, "sad"); c.brow(1, "sad"); c.eyes2(pupil=14, look=(0, 0.25)); c.wail(); c.tear(1)
    c = C(d, 3)                                              # 27 sad_tear ("understood"): small frown, one tear
    c.brow(-1, "sad"); c.brow(1, "sad"); c.eyes2(pupil=14, look=(0, 0.35), lid=0.28); c.curve(w=30, y=340, up=False, h=18); c.tear(-1, big=0.9)
    c = C(d, 4)                                              # 28 content: eyes closed, soft smile
    c.brow(-1); c.brow(1); c.shut(-1, "calm"); c.shut(1, "calm"); c.curve(w=30, y=338, up=True, h=16)
    c = C(d, 5)                                              # 29 frown ("I wish"): angry brows, flat lids, small frown
    c.brow(-1, "angry"); c.brow(1, "angry"); c.eyes2(pupil=15, lid=0.2); c.curve(w=26, y=344, up=False, h=14, dx=8)
    c = C(d, 6)                                              # 30 squint ("something"): one lid low, sideways mouth
    c.brow(-1, "angry", lift=-4); c.brow(1, "high")
    c.eye(-1, pupil=14, look=(0.5, 0), lid=0.5); c.eye(1, pupil=14, look=(0.5, 0), lid=0.2)
    c.line(w=22, y=340, tilt=-6, dx=14)
    c = C(d, 7)                                              # 31 side_glance ("whistle")
    c.brow(-1); c.brow(1, "high"); c.eyes2(pupil=15, look=(0.85, -0.1), lid=0.15); c.line(w=18, y=338, dx=10)


def atlas_5(d):
    c = C(d, 0)                                              # 32 laugh_wink (Grandma laughing)
    c.brow(-1, "high"); c.brow(1, "high"); c.shut(-1, "happy"); c.eye(1, pupil=14); c.laugh(w=56, h=66); c.blush()
    c = C(d, 1)                                              # 33 smile_open (happy)
    c.brow(-1); c.brow(1); c.eyes2(pupil=15); c.laugh(w=44, h=48, y=318, teeth=False)
    c = C(d, 2)                                              # 34 awe_up (looking up at the sky)
    c.brow(-1, "high"); c.brow(1, "high"); c.eyes2(pupil=14, look=(0, -0.8), ry=RY * 1.05); c.o(w=12, h=14, y=342)
    c = C(d, 3)                                              # 35 sob: eyes squeezed, wail, two streaks
    c.brow(-1, "sad"); c.brow(1, "sad"); c.shut(-1, "tight"); c.shut(1, "tight"); c.streak(-1); c.streak(1); c.wail(w=50, h=66)
    c = C(d, 4)                                              # 36 terrified_tear: tiny pupils, open mouth, tear
    c.brow(-1, "sad", lift=8); c.brow(1, "sad", lift=8); c.eyes2(pupil=9, ry=RY * 1.1); c.o(w=26, h=36, y=344); c.tear(1)
    c = C(d, 5)                                              # 37 gasp: small pupils, small o
    c.brow(-1, "high"); c.brow(1, "high"); c.eyes2(pupil=10, ry=RY * 1.06); c.o(w=13, h=17, y=340)
    c = C(d, 6)                                              # 38 smirk (giant kid / sly)
    c.brow(-1, "angry"); c.brow(1, "flat"); c.eyes2(pupil=14, lid=0.32, look=(-0.3, 0.1))
    c.d.arc(c.box(256 - 44 + 18, 300, 256 + 44 + 18, 350), 10, 120, fill=INK, width=g.s(LW))
    c = C(d, 7)                                              # 39 hurt: eyes shut, sad brows, frown
    c.brow(-1, "sad"); c.brow(1, "sad"); c.shut(-1, "calm"); c.shut(1, "calm"); c.curve(w=30, y=342, up=False, h=16)


def atlas_6(d):
    c = C(d, 0)                                              # 40 creepy_in: the giant kid's creepy grin, kept INSIDE the face
    c.eyes2(pupil=7, ry=RY * 1.08)                           # (Harish 10:33 UTC: wide, but never past the sides of his head)
    c.brow(-1, "high", lift=6); c.brow(1, "high", lift=6)
    c.d.chord(c.box(150, 262, 362, 392), 5, 175, fill=INK)
    for k in range(6):
        x = 168 + k * 30
        c.d.rectangle(c.box(x, 330, x + 24, 350), fill=WHITE)


if __name__ == "__main__":
    for name, fn in (("faces4_sens.png", atlas_4), ("faces5_sens.png", atlas_5), ("faces6_sens.png", atlas_6)):
        img = Image.new("RGBA", (4 * g.C, 2 * g.C), (0, 0, 0, 0))
        fn(ImageDraw.Draw(img))
        img.resize((4 * g.C // g.SS, 2 * g.C // g.SS), Image.LANCZOS).save(g.ASSETS / name)
        print("wrote", g.ASSETS / name)
