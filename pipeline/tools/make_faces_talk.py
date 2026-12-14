"""Third face atlas: TALK and key-word expressions (Version Six lesson, Harish 2026-12-13).

Mouths follow the loudness of the voice (closed / half / open) and faces change on the important words.
  faces3_googly.png: 16 talk_neutral_half 17 talk_neutral_open 18 worried 19 worried_talk
                     20 angry 21 angry_talk 22 hypnotized 23 determined_talk
Same 4 x 2 cells of 512 px as make_faces_googly.py; used by setFace() names in web/lib/roblox.js.
Run: python tools/make_faces_talk.py
"""
from PIL import Image, ImageDraw
from make_faces_googly import Cell, C, SS, ASSETS, INK, WHITE, TONGUE, s


def talk(c, w=40, h=40, y=332):              # open talking mouth: dark oval with a tongue
    c.d.ellipse(c.box(256 - w, y - h * 0.5, 256 + w, y + h * 0.5), fill=INK)
    if h > 30:
        c.d.chord(c.box(256 - w * 0.6, y, 256 + w * 0.6, y + h * 0.5 - 2), 0, 180, fill=TONGUE)


def atlas_3(d):
    c = Cell(d, 0); c.eyes(look=(0.15, 0.2)); talk(c, w=30, h=22)                              # talk, half open
    c = Cell(d, 1); c.eyes(look=(0.15, 0.2)); talk(c, w=36, h=48)                              # talk, open
    c = Cell(d, 2); c.eyes(look=(0, -0.1), pupil=24, lids="worried")                           # worried
    c.d.arc(c.box(220, 335, 292, 365), 200, 340, fill=INK, width=s(9))
    c = Cell(d, 3); c.eyes(look=(0, -0.1), pupil=24, lids="worried"); talk(c, w=30, h=40)     # worried, talking
    c = Cell(d, 4); c.eyes(look=(0, 0.1), pupil=26, lids="angry")                              # angry
    c.d.arc(c.box(206, 340, 306, 380), 200, 340, fill=INK, width=s(11))
    c = Cell(d, 5); c.eyes(look=(0, 0.1), pupil=26, lids="angry"); talk(c, w=44, h=42)        # angry, talking
    c = Cell(d, 6)                                                                             # hypnotized: spiral eyes
    for sx in (-1, 1):
        cx, cy = 256 + sx * 84, 212
        c.d.ellipse(c.box(cx - 75, cy - 75, cx + 75, cy + 75), fill=WHITE, outline=INK, width=s(11))
        import math
        pts = [c.p(cx + math.cos(a / 8) * (4 + a * 0.9) * sx, cy + math.sin(a / 8) * (4 + a * 0.9)) for a in range(0, 66)]
        c.d.line(pts, fill=INK, width=s(9))
    c.o_mouth(w=14, h=12, y=345)
    c = Cell(d, 7); c.eyes(look=(0, 0.1), pupil=28, lids="angry"); talk(c, w=34, h=36)        # determined, talking


if __name__ == "__main__":
    img = Image.new("RGBA", (4 * C, 2 * C), (0, 0, 0, 0))
    atlas_3(ImageDraw.Draw(img))
    img.resize((4 * C // SS, 2 * C // SS), Image.LANCZOS).save(ASSETS / "faces3_googly.png")
    print("wrote", ASSETS / "faces3_googly.png")
