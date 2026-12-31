f = "SHORT14_FOLDER\\tools\\v5_fix.py"; L = open(f, encoding="utf-8-sig").read().split("\n")
L = [l for l in L if "o.roll" not in l]
L.append('    e("Act12", "if hold then local a = win * rad(80)", "if hold then local a = (o.roll and -1 or 1) * win * rad(80)")')
open(f, "w", encoding="utf-8", newline="").write("\n".join(L) + "\n")
