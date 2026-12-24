"""python ffpick3.py <tag> <outdir> [first last]: as ffpick2.py, and also keeps every picture in the full recorded size (about 1798x3197) in <outdir>_big, for the 4K file."""
SRC = open("ffpick2.py", encoding="utf-8").read()
a = "im = im.resize((1920, 1080), Image.LANCZOS, box=((W - w2) / 2, max(0, (H - h2) / 2), (W + w2) / 2, min(H, (H + h2) / 2)));"
assert SRC.count(a) == 1 and SRC.count("ThreadPoolExecutor(5)") == 1
SRC = SRC.replace(a, "bx = ((W - w2) / 2, max(0, (H - h2) / 2), (W + w2) / 2, min(H, (H + h2) / 2)); im.crop(tuple(round(q) for q in bx)).transpose(Image.ROTATE_90).save(O[:-1] + f'_big\\\\{c:04d}.jpg', quality=95, subsampling=0); " + a).replace("ThreadPoolExecutor(5)", "ThreadPoolExecutor(3)").replace("os.makedirs(O, exist_ok=True)", "os.makedirs(O, exist_ok=True); os.makedirs(O[:-1] + '_big', exist_ok=True)")
exec(SRC)
