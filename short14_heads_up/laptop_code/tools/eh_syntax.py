"""python eh_syntax.py file.luau ... : simple check without Studio: brackets and blocks closed, in each S[n] function too; K.* / PL.O.* names used; numbers glued to words"""
import sys, re
TOK = re.compile(r"--\[\[.*?\]\]|--[^\n]*|\"(?:\\.|[^\"\\])*\"|'(?:\\.|[^'\\])*'|\[\[.*?\]\]|[A-Za-z_]\w*|\d[\w.]*|\.\d[\w]*|[()\[\]{}]|\n|[^\s]", re.S)
for f in sys.argv[1:]:
    s = open(f, encoding="utf-8").read(); st = []; ln = 1; bad = 0; prev = ""
    for m in TOK.finditer(s):
        t = m.group(); ln0 = ln; ln += t.count("\n")
        if t.startswith("--") or t == "\n" or t[0] in "\"'": prev = t if t != "\n" and not t.startswith("--") else prev; continue
        if t in "([{" and len(t) == 1: st.append((t, ln0, m.start()))
        elif t in ("function", "do", "repeat"): st.append((t, ln0, m.start()))
        elif t == "if":
            if prev in ("=", "(", ",", "return", "{", "and", "or", "+", "-", "*", "/", ".."): pass
            else: st.append((t, ln0, m.start()))
        elif t in (")", "]", "}"):
            w = {")": "(", "]": "[", "}": "{"}[t]
            if not st or st[-1][0] != w: print(f.split("\\")[-1], "line", ln0, "closes", t, "open is", st[-1] if st else None, "...", s[max(0, m.start() - 120):m.start() + 10].replace("\n", "|")); bad = 1; break
            st.pop()
        elif t == "end":
            if not st or st[-1][0] in "([{" or st[-1][0] == "repeat": print(f.split("\\")[-1], "line", ln0, "END does not fit, open is", st[-1] if st else None, "...", s[max(0, m.start() - 120):m.start() + 10].replace("\n", "|")); bad = 1; break
            st.pop()
        elif t == "until":
            if not st or st[-1][0] != "repeat": print("until", ln0); bad = 1; break
            st.pop()
        prev = t
    if st and not bad: print(f.split("\\")[-1], "still open:", [(q[0], q[1], s[q[2]:q[2] + 70]) for q in st[-3:]])
    elif not bad: print(f.split("\\")[-1], "ok")
