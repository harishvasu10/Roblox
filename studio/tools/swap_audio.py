"""python swap_audio.py film.mp4 audio.mp4 out.mp4: same picture data byte for byte, sound track taken from audio.mp4 (no new encoding)"""
import os, shutil, struct, sys
def boxes(b, i=0, e=None):
    e = len(b) if e is None else e
    while i < e:
        n, t = struct.unpack(">I4s", b[i:i + 8]); h = 8
        if n == 1: n = struct.unpack(">Q", b[i + 8:i + 16])[0]; h = 16
        yield t, i, i + h, i + n; i += n
def top(p):
    out = []; L = os.path.getsize(p); i = 0
    with open(p, "rb") as f:
        while i < L:
            f.seek(i); q = f.read(16); n, t = struct.unpack(">I4s", q[:8]); h = 8
            if n == 1: n = struct.unpack(">Q", q[8:16])[0]; h = 16
            if n == 0: n = L - i
            out.append((t, i, h, n)); i += n
    return out
def part(p, i, n):
    with open(p, "rb") as f: f.seek(i); return f.read(n)
def moov(p): t, i, h, n = [x for x in top(p) if x[0] == b"moov"][0]; return part(p, i, n)
def kind(m, a, e): # handler type of a trak
    for t, i, d, z in boxes(m, a, e):
        if t == b"mdia":
            for t2, i2, d2, z2 in boxes(m, d, z):
                if t2 == b"hdlr": return m[d2 + 8:d2 + 12]
def shift(b, o): # returns box content with every chunk offset table (as co64) mapped by o
    r = b""
    for t, i, d, z in boxes(b):
        c = b[d:z]
        if t in (b"mdia", b"minf", b"stbl"): c = shift(c, o)
        elif t in (b"stco", b"co64"):
            k = struct.unpack(">I", c[4:8])[0]; v = struct.unpack(">%d%s" % (k, "I" if t == b"stco" else "Q"), c[8:]); t = b"co64"; c = c[:8] + struct.pack(">%dQ" % k, *[x + o for x in v])
        r += struct.pack(">I4s", len(c) + 8, t) + c
    return r
film, aud, out = sys.argv[1:]; T = top(film); m = moov(film); am = moov(aud); old = [x for x in T if x[0] == b"moov"][0][1]; mi = os.path.getsize(film)   # the old index becomes unused space, the new index goes to the end
shutil.copyfile(film, out); f = open(out, "r+b"); f.seek(old + 4); f.write(b"free"); f.seek(mi); base = None; AT = [x for x in top(aud) if x[0] == b"mdat"]; assert len(AT) == 1
_, ai, ah, an = AT[0]; data = part(aud, ai + ah, an - ah); f.write(struct.pack(">I4s", len(data) + 8, b"mdat") + data); off = mi + 8 - (ai + ah)
atrak = [m2 for t, i, d, z in boxes(am, 8) if t == b"trak" and kind(am, d, z) == b"soun" for m2 in [am[d:z]]][0]; new = b""; done = 0
for t, i, d, z in boxes(m, 8):
    if t == b"trak" and kind(m, d, z) == b"soun":
        tk = struct.unpack(">I", [m[a + 12:a + 16] for q, _, a, _ in boxes(m, d, z) if q == b"tkhd"][0])[0]; c = shift(atrak, off); k = [a for q, _, a, _ in boxes(c) if q == b"tkhd"][0]; c = c[:k + 12] + struct.pack(">I", tk) + c[k + 16:]; new += struct.pack(">I4s", len(c) + 8, b"trak") + c; done += 1
    else: new += m[i:z]
assert done == 1; f.write(struct.pack(">I4s", len(new) + 8, b"moov") + new); f.close(); print("OK", out, os.path.getsize(out))
