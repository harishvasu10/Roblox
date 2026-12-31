import json, re, glob
R = "SHORT14_FOLDER/"
c = json.load(open(R + "source/eh_captions.json", encoding="utf-8")); o = {}
for w in c: o.setdefault(w["clip"], []).append(w["text"])
for k in list(range(1, 9)) + list(range(18, 41)) + list(range(57, 72)) + list(range(90, 101)) + list(range(125, 130)): print(k, " ".join(o.get(k, [])))
for f in sorted(glob.glob(R + "src/*.luau")):
    s = open(f, encoding="utf-8").read()
    for m in re.finditer(r'"(sunset|snight|night|alleyeve|dusk|gold)"', s):
        ln = s.count("\n", 0, m.start()) + 1; print(f[-13:], ln, s[max(0, m.start() - 75):m.end() + 45].replace("\n", " | ").replace("\t", " "))
