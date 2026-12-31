"""python hu_mont.py out.jpg a.jpg b.jpg ... : up to four sheets side by side in one picture"""
import sys; from PIL import Image
L = [Image.open(p) for p in sys.argv[2:]]; w, h = 1000, 728; S = Image.new("RGB", (min(2, len(L)) * w, -(-len(L) // 2) * h))
for i, m in enumerate(L): S.paste(m.resize((w, h), Image.LANCZOS), (i % 2 * w, i // 2 * h))
S.save(sys.argv[1], quality=90)
