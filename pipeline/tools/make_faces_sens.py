"""SensBlox-style face atlases (Harish 2026-12-13: "characters style similar to SensBlox").

His faces: smaller, taller OVAL eyes with a THIN black outline, small pupils, thin eyebrows always drawn,
small thin mouths (big open D-mouth with teeth when shouting). Same cells/names as the googly atlases:
  faces_sens.png (0-7), faces2_sens.png (8-15), faces3_sens.png (16-23 talk + worried/angry/hypnotized)
Turn on with useSensFaces() in web/lib/roblox.js before loading characters.
Run: python tools/make_faces_sens.py
"""
from PIL import Image, ImageDraw
import make_faces_googly as g
import make_faces_talk as tk

g.EY, g.GAP, g.R, g.OUTL = 206, 70, 58, 11      # Harish v4: THICK outlines on eyes and mouth
INK, WHITE = g.INK, g.WHITE
s = g.s


class SensCell(g.Cell):
    def eyes(self, look=(0, 0), pupil=30, rx=None, ry=None, gap=None, y=None, lids=None, both_look=None):
        rx = (rx if rx is not None else g.R) * 0.96; ry = (ry if ry is not None else g.R) * 0.92   # cast v3: ROUND eyes like theirs
        gap = gap if gap is not None else g.GAP; y = y if y is not None else g.EY
        pupil = pupil * 0.42 if pupil else 0               # small dot pupils
        for sx in (-1, 1):
            cx = 256 + sx * gap
            self.d.ellipse(self.box(cx - rx, y - ry, cx + rx, y + ry), fill=WHITE, outline=INK, width=s(g.OUTL))
            room_x, room_y = rx - g.OUTL - pupil - 3, ry - g.OUTL - pupil - 3
            px, py = cx + look[0] * room_x, y + look[1] * room_y
            if pupil:
                self.d.ellipse(self.box(px - pupil, py - pupil, px + pupil, py + pupil), fill=INK)
            top = y - ry - 16
            if lids == "half":
                self.d.chord(self.box(cx - rx, y - ry, cx + rx, y + ry), 180, 360, fill=INK)
                self.d.line([self.p(cx - 30, top + 4), self.p(cx + 30, top + 4)], fill=INK, width=s(9))
            elif lids == "worried":
                self.d.line([self.p(cx - sx * 30, top - 12), self.p(cx + sx * 30, top + 6)], fill=INK, width=s(9))
            elif lids == "angry":
                self.d.line([self.p(cx - sx * 30, top + 10), self.p(cx + sx * 30, top - 10)], fill=INK, width=s(10))
            else:                                   # his neutral brows: thin, nearly flat
                self.d.arc(self.box(cx - 30, top - 6, cx + 30, top + 14), 200, 340, fill=INK, width=s(9))

    def mouth_line(self, w=36, y=345, tilt=0):
        self.d.line([self.p(256 - w * 0.8, y + tilt), self.p(256 + w * 0.8, y - tilt)], fill=INK, width=s(9))

    def smile(self, w=70, y=300, h=60, width=10):
        self.d.arc(self.box(256 - w * 0.7, y + 10, 256 + w * 0.7, y + h * 0.8 + 10), 20, 160, fill=INK, width=s(9))

    def frown(self, w=45, y=340, h=40):
        self.d.arc(self.box(256 - w * 0.8, y, 256 + w * 0.8, y + h), 200, 340, fill=INK, width=s(9))


g.Cell = SensCell
tk.Cell = SensCell


def shout(c, w=58, h=78, y=330):                 # his big open D-mouth with a row of teeth (Dad's "kiddo")
    c.d.chord(c.box(256 - w, y - h * 0.45, 256 + w, y + h * 0.55), 0, 180, fill=INK)
    c.d.rectangle(c.box(256 - w * 0.8, y - h * 0.02, 256 + w * 0.8, y + h * 0.1), fill=WHITE)
    c.d.chord(c.box(256 - w * 0.5, y + h * 0.15, 256 + w * 0.5, y + h * 0.55), 0, 180, fill=g.TONGUE)


def talk_sens(c, w=40, h=40, y=332):
    if h > 40:
        shout(c, w=w * 1.2, h=h * 1.3, y=y - 10)
    else:
        c.d.ellipse(c.box(256 - w * 0.8, y - h * 0.4, 256 + w * 0.8, y + h * 0.4), fill=INK)


tk.talk = talk_sens

if __name__ == "__main__":
    for name, fn in (("faces_sens.png", g.atlas_1), ("faces2_sens.png", g.atlas_2), ("faces3_sens.png", tk.atlas_3)):
        img = Image.new("RGBA", (4 * g.C, 2 * g.C), (0, 0, 0, 0))
        fn(ImageDraw.Draw(img))
        img.resize((4 * g.C // g.SS, 2 * g.C // g.SS), Image.LANCZOS).save(g.ASSETS / name)
        print("wrote", g.ASSETS / name)
