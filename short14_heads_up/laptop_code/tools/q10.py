import re, glob
R = "SHORT14_FOLDER/src/"
s = open(R + "Film13.luau", encoding="utf-8").read(); i = s.index("function K.fore("); print(s[i:i + 3300]); i = s.find("K.con");
for m in re.finditer(r"K\.con\b", s): print("\n@", s.count("\n", 0, m.start()) + 1, s[max(0, m.start() - 90):m.start() + 170].replace("\n", " | "))
C = {}
for f in glob.glob(R + "S13*.luau"):
    for m in re.finditer(r'\{"(\w+)", -?[\d.]+, -?[\d.]+, -?\d+', open(f, encoding="utf-8").read()): C[m.group(1)] = C.get(m.group(1), 0) + 1
print(C)
p = open(R + "EHProps.luau", encoding="utf-8").read()
for n in ("bag", "tub", "stand", "crate", "can", "sign"):
    for m in re.finditer(r"\tE_%s\w* = \{V\([^)]*\), V\([^)]*\)" % n, p): print(m.group(0))
