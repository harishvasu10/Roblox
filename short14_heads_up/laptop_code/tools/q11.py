from PIL import Image
R = "SHORT14_FOLDER/"
S = Image.new("RGB", (1880, 1000)); a = Image.open(R + "film/review/00700.jpg")
S.paste(a.crop((300, 1150, 1000, 1450)).resize((1100, 471)), (0, 0)); S.paste(a.crop((820, 1000, 1080, 1360)).resize((361, 500)), (1110, 0))
S.paste(Image.open(R + "film/review/00090.jpg").crop((0, 900, 1080, 1400)).resize((1080, 500)), (0, 500)); S.paste(Image.open(R + "film/review/00340.jpg").crop((700, 800, 1080, 1300)).resize((380, 500)), (1100, 500)); S.paste(Image.open(R + "film/review/00352.jpg").crop((700, 800, 1080, 1300)).resize((380, 500)), (1490, 500)); S.save(R + "look/q_s.jpg", quality=90)
import re, glob
for f in glob.glob(R + "tools/eh_*.py"):
    s = open(f, encoding="utf-8").read()
    for m in re.finditer(r"shell", s):
        l = s[s.rfind("\n", 0, m.start()) + 1:s.find("\n", m.start())]
        print(f[-16:], s.count("\n", 0, m.start()) + 1, l[:900]); break
p = open(R + "src/EHProps.luau", encoding="utf-8").read()
for m in re.finditer(r"\tE_shell[^\n]*", p): print(m.group(0))
for f in glob.glob(R + "src/*.luau"):
    s = open(f, encoding="utf-8").read()
    for m in re.finditer(r"shell", s): print(f[-13:], s.count("\n", 0, m.start()) + 1, s[max(0, m.start() - 200):m.start() + 160].replace("\n", " | "))
