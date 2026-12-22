from PIL import Image, ImageDraw
import sys
R = r"C:\Users\Admin\Downloads\roblox_studio_sample" + "\\"; L = [int(x) for x in sys.argv[1].split(",")]; w, h = 180, 320; o = Image.new("RGB", (10 * w, (len(L) + 9) // 10 * h)); d = ImageDraw.Draw(o)
for j, f in enumerate(L):
    try: o.paste(Image.open(R + f"frames_full/{f:04d}.jpg").resize((w, h)), (j % 10 * w, j // 10 * h))
    except FileNotFoundError: pass
    d.text((j % 10 * w + 3, j // 10 * h + 2), str(f), fill="red")
o.save(R + "look.jpg", quality=87)
