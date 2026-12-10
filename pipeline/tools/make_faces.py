"""Draw the face atlas used by every character.

4 columns x 2 rows of 512 px cells on a transparent background:
  0 neutral   1 happy     2 scared     3 shocked
  4 asleep    5 wide_smile (creepy, for reflections)  6 relieved  7 crying
Run:  python make_faces.py  ->  ../assets/faces.png
"""
from pathlib import Path
from PIL import Image, ImageDraw

C = 512
OUT = Path(__file__).resolve().parent.parent / "assets" / "faces.png"
INK = (20, 20, 24, 255)
WHITE = (255, 255, 255, 255)


def cell(i):
    return (i % 4) * C, (i // 4) * C


def eyes_oval(d, ox, oy, w=44, h=70, y=200, gap=95, fill=INK, pupil=None):
    for sx in (-1, 1):
        cx = ox + C // 2 + sx * gap
        d.ellipse([cx - w // 2, oy + y - h // 2, cx + w // 2, oy + y + h // 2], fill=fill)
        if pupil:
            pw, pc = pupil
            d.ellipse([cx - pw, oy + y - pw - 8, cx + pw, oy + y + pw - 8], fill=pc)


def mouth_arc(d, ox, oy, w=190, top=270, h=110, width=14, start=20, end=160):
    cx = ox + C // 2
    d.arc([cx - w // 2, oy + top, cx + w // 2, oy + top + h], start, end, fill=INK, width=width)


def draw(img):
    d = ImageDraw.Draw(img)
    # 0 neutral
    ox, oy = cell(0)
    eyes_oval(d, ox, oy)
    d.line([ox + 210, oy + 350, ox + 302, oy + 350], fill=INK, width=14)
    # 1 happy
    ox, oy = cell(1)
    eyes_oval(d, ox, oy, pupil=(10, WHITE))
    mouth_arc(d, ox, oy)
    # 2 scared: big eyes, raised brows, small wobbly mouth, sweat drop
    ox, oy = cell(2)
    eyes_oval(d, ox, oy, w=70, h=96, fill=WHITE)
    for sx in (-1, 1):
        cx = ox + C // 2 + sx * 95
        d.ellipse([cx - 35, oy + 152, cx + 35, oy + 248], outline=INK, width=10)
        d.ellipse([cx - 13, oy + 187, cx + 13, oy + 213], fill=INK)
        d.line([cx - 40 * sx, oy + 110, cx + 30 * sx, oy + 130], fill=INK, width=12)
    d.ellipse([ox + 226, oy + 330, ox + 286, oy + 380], outline=INK, width=12)
    d.polygon([(ox + 400, oy + 120), (ox + 380, oy + 175), (ox + 420, oy + 175)], fill=(120, 200, 255, 255))
    d.ellipse([ox + 378, oy + 160, ox + 422, oy + 200], fill=(120, 200, 255, 255))
    # 3 shocked: tiny pupils, big O mouth
    ox, oy = cell(3)
    for sx in (-1, 1):
        cx = ox + C // 2 + sx * 95
        d.ellipse([cx - 45, oy + 150, cx + 45, oy + 250], fill=WHITE, outline=INK, width=10)
        d.ellipse([cx - 8, oy + 192, cx + 8, oy + 208], fill=INK)
    d.ellipse([ox + 206, oy + 300, ox + 306, oy + 420], fill=INK)
    # 4 asleep: closed eyes, small mouth
    ox, oy = cell(4)
    for sx in (-1, 1):
        cx = ox + C // 2 + sx * 95
        d.arc([cx - 40, oy + 170, cx + 40, oy + 230], 20, 160, fill=INK, width=12)
    d.ellipse([ox + 240, oy + 330, ox + 272, oy + 356], fill=INK)
    # 5 wide smile (reflection): glowing white eyes, huge grin past the cheeks
    ox, oy = cell(5)
    for sx in (-1, 1):
        cx = ox + C // 2 + sx * 100
        d.ellipse([cx - 40, oy + 165, cx + 40, oy + 235], fill=WHITE)
    d.chord([ox + 40, oy + 210, ox + 472, oy + 440], 10, 170, fill=INK)
    for k in range(9):
        x = ox + 95 + k * 37
        d.polygon([(x, oy + 335), (x + 32, oy + 335), (x + 16, oy + 368)], fill=WHITE)
    # 6 relieved: ^ ^ eyes, soft smile
    ox, oy = cell(6)
    for sx in (-1, 1):
        cx = ox + C // 2 + sx * 95
        d.arc([cx - 40, oy + 180, cx + 40, oy + 250], 200, 340, fill=INK, width=12)
    mouth_arc(d, ox, oy, w=150, top=280, h=90)
    # 7 crying: worried eyes, tears, open frown
    ox, oy = cell(7)
    eyes_oval(d, ox, oy, w=50, h=70)
    for sx in (-1, 1):
        cx = ox + C // 2 + sx * 95
        d.line([cx + 40 * sx, oy + 140, cx - 30 * sx, oy + 115], fill=INK, width=12)
        d.rectangle([cx - 12, oy + 240, cx + 12, oy + 420], fill=(120, 200, 255, 230))
    d.arc([ox + 196, oy + 330, ox + 316, oy + 420], 200, 340, fill=INK, width=14)


if __name__ == "__main__":
    img = Image.new("RGBA", (4 * C, 2 * C), (0, 0, 0, 0))
    draw(img)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    img.save(OUT)
    print("wrote", OUT)
