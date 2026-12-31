"""look/road_all.jpg: rows = pictures 40, 345, 2820; columns = A, B, C (for my own look)"""
from PIL import Image
R = "SHORT14_FOLDER/"; F = (40, 345, 2820); W, H = 620, 1102
S = Image.new("RGB", (3 * W, 2 * H))
for r, i in enumerate(F[:2]):
    for c, k in enumerate("abc"): S.paste(Image.open(R + f"film/road_{k}/{i:05d}.jpg").resize((W, H), Image.LANCZOS), (c * W, r * H))
S.save(R + "look/road_all.jpg", quality=88)
S = Image.new("RGB", (3 * W, H))
for c, k in enumerate("abc"): S.paste(Image.open(R + f"film/road_{k}/02820.jpg").resize((W, H), Image.LANCZOS), (c * W, 0))
S.save(R + "look/road_84.jpg", quality=88)
