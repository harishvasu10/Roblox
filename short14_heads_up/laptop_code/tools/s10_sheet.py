"""python s10_sheet.py folder tag 437,440,... or 437-480/3   pictures of a folder on one sheet look\\tag_1.jpg"""
import sys; A = sys.argv[:]; sys.argv = [A[0], "x"]
from s10_rec import sheets, rng, R
r, *st = A[3].split("/"); sheets(A[2], [(f, str(f)) for f in rng(r)[::int(st[0]) if st else 1]], R + A[1])
