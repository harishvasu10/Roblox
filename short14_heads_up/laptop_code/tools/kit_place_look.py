"""read only: what the saved place files hold (names of the first two levels, sizes, kinds of content links)"""
import sys, re, collections
import xml.etree.ElementTree as E
R = "SHORT14_FOLDER/"
def nm(i): p = i.find("Properties"); s = None if p is None else p.find("string[@name='Name']"); return i.get("class") + ":" + (s.text or "" if s is not None else "")
for f in sys.argv[1:]:
    t = E.parse(R + f).getroot(); print("==", f)
    for s in t.findall("Item"):
        if s.get("class") in ("Workspace", "ServerStorage", "ReplicatedStorage", "Lighting", "ServerScriptService"):
            print(s.get("class"))
            for i in s.findall("Item"):
                n = len(list(i.iter("Item"))); print("   ", nm(i), n, "items", len(E.tostring(i)) // 1024, "KB", [nm(k) for k in i.findall("Item")][:14])
    c = collections.Counter(); ex = {}
    for u in t.iter("url"):
        k = re.sub(r"[^/]*$", "", u.text or ""); c[k] += 1; ex.setdefault(k, u.text)
    print("links", c.most_common(8), list(ex.values())[:4]); ss = t.find("SharedStrings"); print("shared strings", 0 if ss is None else len(ss))
