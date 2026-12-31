import re, glob, os
R = "SHORT14_FOLDER/"; p = R + "src/"
l = open(p + "Places13.luau", encoding="utf-8").read().split("\n")
for i in range(3, 17): print(i + 1, l[i][:430])
print("== 87-88"); print(l[86][:2600]); print(l[87][:1500])
for f in ("Places13", "Places13b", "Places13c"):
    for m in re.finditer(r"lamp\([^)]*\)", open(p + f + ".luau", encoding="utf-8").read()): print(f, m.group(0), end=" ; ")
q = open(p + "S13a.luau", encoding="utf-8").read().split("\n")
for i in (8, 19, 27): print("\n==", q[i][:1300])
print("\n== 52", open(p + "S13f.luau", encoding="utf-8").read().split("\n")[22])
print([os.path.basename(x) for x in glob.glob(R + "assets/bubbleboy/*") if re.search("dawn|night|eve", x)])
