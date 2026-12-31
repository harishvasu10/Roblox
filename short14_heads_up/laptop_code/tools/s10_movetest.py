"""python s10_movetest.py 1-3,18-29 [folder] : movement check before the filming: two neighbour pairs of small pictures at 1/4 and 3/4 of every clip -> folder; then python s10_motion.py folder"""
import sys, shutil, os
A = sys.argv[:]
import s10_rec as r
R = r.R; o = A[2] if len(A) > 2 else "frames_test_move"; F = []
for n in r.rng(A[1]):
    a, z = r.cut[n - 1], r.cut[n] - 1
    for q in (.25, .75): k = min(int(a + (z - a) * q), z - 1); F += [k, k + 1]
F = sorted(set(F)); r.record(F, R + o, True, .25, .5, 3.0); print("free GB", round(shutil.disk_usage("C:/").free / 1e9, 2))
