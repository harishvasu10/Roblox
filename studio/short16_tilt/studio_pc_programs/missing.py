# missing.py <dir> <from> <to> <street|room> : pictures of this pass that are not on disk, as "29-67,80-91"
import sys, re, os
S = r'C:\Users\HP\Downloads\roblox_studio_short16'; F = [int(x) for x in re.search(r'E\.F = \{([\d,]+)\}', open(S + r'\tools\film\TiltStage.luau', encoding='utf8').read())[1].split(',')]
PL = dict((int(a), b) for a, b in (l.split() for l in open(S + r'\tools\places.txt'))); d, a, b, m = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; R = []
if a >= 5000 and os.path.exists(S + r'\rec\hold_hooks'): sys.exit()  # the openings wait for a new module
for n in range(a, b + 1):
    c = next(i for i in range(134, 0, -1) if n >= F[i - 1]) if n < 5000 else 0; st = n >= 5000 or PL[c] == 'street'
    if n >= 5000 and (n - 5000) % 200 > 104: continue
    if st == (m == 'street') and not os.path.exists(S + rf'\rec\{d}\{n:04d}.jpg'):
        if R and R[-1][1] == n - 1: R[-1][1] = n
        else: R.append([n, n])
if d == 'film4k':  # short later takes get a run-up of 12 pictures inside the same clip, so that the light has settled; pictures that are there are kept by work4k.py
    Q = []
    for x, y in R:
        if y - x < 12:
            for _ in range(12):
                c = next(i for i in range(134, 0, -1) if x - 1 >= F[i - 1]) if x > 0 else 0
                if not c or (PL[c] == 'street') != (m == 'street'): break
                x -= 1
        if Q and x <= Q[-1][1] + 1: Q[-1][1] = max(y, Q[-1][1])
        else: Q.append([x, y])
    R = Q
print(','.join(f'{x}-{y}' for x, y in R))
