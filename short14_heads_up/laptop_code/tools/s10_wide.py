"""python s10_wide.py <motion.txt> : reads the output of s10_motion.py and makes the camera list for the calm clips.
Every take gets one number G: its camera path is stretched sideways around its own middle (x by G, height and depth by half as much), so the direction and the soft joins stay.
Writes source/film/CALM_CLIPS.md and src/Wide10.luau (take -> G). Film10.luau uses it only when Wide10 has on = true."""
import sys, re, json, statistics as st
R = r"SHORT14_FOLDER" + "\\"; GOAL = 17.0
C = json.load(open(R + "source/film/backwards_full_clips.json", encoding="utf-8")); raw = open(sys.argv[1], "rb").read(); txt = raw.decode("utf-16" if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig")
M = {int(a): float(b) for a, b in re.findall(r"(\d+):(\d+\.?\d*)", txt.split("per clip")[1].split("median")[0])}; assert len(M) == 184
T = {}
for c in C: T.setdefault(c["take"], []).append(c["n"])
G = {k: round(min(2.2, max(1.0, GOAL / max(st.median(M[n] for n in v), 1))), 2) for k, v in T.items()}
calm = [k for k in T if st.median(M[n] for n in T[k]) < 13]
fr = {c["n"]: c["endFrame"] - c["startFrame"] for c in C}; cl = [n for k in calm for n in T[k]]; fs = sum(fr[n] for n in cl)
open(R + "src/Wide10.luau", "w", encoding="utf-8").write("-- made by tools/s10_wide.py: how much wider the camera path of a take is\nreturn {on = false, G = {" + ", ".join(f"[{k}] = {G[k]}" for k in calm) + "}}\n")
with open(R + "source/film/CALM_CLIPS.md", "w", encoding="utf-8") as f:
    f.write(f"# Camera list for the calm clips\n\nFilm median now {st.median(M.values()):.1f} % of the picture height per second, goal 15 to 22, no clip under 6. {len(calm)} takes, {len(cl)} clips, {fs} pictures.\n\n| take | clips | movement now | path wider by |\n|---|---|---|---|\n")
    for k in calm: f.write(f"| {k} | {T[k][0]} to {T[k][-1]} | {', '.join(str(M[n]) for n in T[k])} | {G[k]} |\n")
print("takes", len(calm), "clips", len(cl), "pictures", fs, "median", st.median(M.values()), "under 6:", [n for n in M if M[n] < 6]); print("list", ",".join(map(str, cl)))
