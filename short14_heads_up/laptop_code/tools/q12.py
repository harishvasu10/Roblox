"""close look at the clips of the note of 07:32"""
from PIL import Image, ImageDraw
R = "SHORT14_FOLDER/"
L = [(2925, 0, 700, 600), (2930, 0, 700, 600), (2940, 0, 700, 600), (2944, 0, 700, 600), (2100, 480, 380, 600), (2215, 300, 0, 780), (2230, 100, 0, 800), (2238, 100, 0, 800), (1775, 0, 700, 1000), (1800, 0, 800, 900), (2873, 100, 350, 700), (2880, 100, 350, 700), (2885, 100, 350, 700), (2890, 100, 350, 700), (2896, 100, 350, 700)]
S = Image.new("RGB", (1900, 1140))
for i, (f, x, y, w) in enumerate(L):
    im = Image.open(R + f"film/review/{f:05d}.jpg").crop((x, y, x + w, y + w)).resize((378, 378)); ImageDraw.Draw(im).text((5, 5), str(f), fill="red"); S.paste(im, (i % 5 * 380, i // 5 * 380))
S.save(R + "look/q_s.jpg", quality=92)
