"""python lm_sheet.py   pictures_test -> pictures/*.jpg (1080x1920, under 3 MB) and characters_sheet.jpg"""
import os, shutil
from PIL import Image, ImageStat
R = "C:/Users/Admin/Downloads/roblox_studio_locker_man/"; P = R + "pictures/"; os.makedirs(P, exist_ok=True)
N = ["hero_front_day", "hero_front_night", "hero_back_night", "lm_crawl_front", "lm_stand", "lm_face", "lm_chest", "lm_clap", "lm_side"]
g = 24; w, h = 720, 1280; S = Image.new("RGB", (3 * w + 4 * g, 3 * h + 4 * g), (14, 16, 22))
for i, n in enumerate(N):
    shutil.copy2(R + f"pictures_test/{n}.jpg", P + n + ".jpg"); im = Image.open(P + n + ".jpg"); kb = os.path.getsize(P + n + ".jpg") // 1024
    print(n, im.size, kb, "KB", "ok" if im.size == (1080, 1920) and kb < 3000 and max(ImageStat.Stat(im).mean) > 3 else "BAD")
    S.paste(im.resize((w, h), Image.LANCZOS), (g + i % 3 * (w + g), g + i // 3 * (h + g)))
S.save(P + "characters_sheet.jpg", quality=88); print("sheet", S.size, os.path.getsize(P + "characters_sheet.jpg") // 1024, "KB")
