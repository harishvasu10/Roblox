"""python slide.py: after solve.py. Where he is taken out of the room in the middle of a camera take, he first leaps up out of the picture in 9 pictures (and comes down the same way),
so nothing vanishes at once. Writes hide and slide into ../src/Aim.luau and prints the pictures to record again."""
import re
from filmio import CUT
F0 = [round(c * 30) for c in CUT]; exec(open("takes_list.py").read()); P = "../src/Aim.luau"; T = open(P).read(); a_, h_ = T.split(",hide={"); H = sorted(map(int, re.findall(r"\[(\d+)\]=true", h_.split("}")[0])))
import json, os; slide_old = set()
START = {F0[a - 1] for a, b in TAKES}; END = {F0[b] for a, b in TAKES}; clip = lambda i: max(k for k in range(153) if F0[k] <= i) + 1; r = []
for i in H:
    if r and i == r[-1][1] + 1: r[-1][1] = i
    else: r.append([i, i])
hide, slide, new = set(H), {}, set()
for a, b in r:
    if a not in START and a - 1 not in slide_old:
        cs = a
        while cs - 1 not in range(0) and clip(cs - 1) not in HEAD and cs not in START: cs -= 1
        s0 = max(cs, a - 8)
        for k in range(9): slide[s0 + k] = 28 * ((k + 1) / 10) ** 2; hide.discard(s0 + k)
        hide |= set(range(s0 + 9, a)); new |= set(range(s0, max(a, s0 + 9)))
    if b + 1 not in END:
        re_ = b
        while clip(re_ + 1) not in HEAD and re_ + 1 not in END: re_ += 1
        e1 = min(re_, b + 8)
        for k in range(9): slide[e1 - k] = 28 * ((k + 1) / 10) ** 2; hide.discard(e1 - k)
        hide |= set(range(b + 1, e1 - 8)); new |= set(range(min(b + 1, e1 - 8), e1 + 1))
open(P, "w", newline="\n").write(a_ + ",hide={" + ",".join(f"[{i}]=true" for i in sorted(hide)) + "},slide={" + ",".join(f"[{i}]={v:.2f}" for i, v in sorted(slide.items())) + "}}\n")
print("he leaps in", len(slide), "pictures; record again:", ",".join(map(str, sorted(new))))
json.dump(sorted(new), open('../slide_list.json', 'w'))
