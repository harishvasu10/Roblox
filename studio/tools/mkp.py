"""make_pbr.py = make_tiles.py patterns, saved as colour + relief + roughness pictures for real materials"""
t = open("make_tiles.py", encoding="utf-8-sig").read()
i = t.index("def save(name, d):"); j = t.index("def sm(x, a, b)")
new = '''def save(name, d):
    d = np.clip(d, -.85, .6); c = np.clip(.80 + d * .62, .06, 1); rgb = (np.dstack([c, c, c]) * 255).astype(np.uint8)
    b = np.fft.ifft2(np.fft.fft2(d) * np.exp(-(np.hypot(np.fft.fftfreq(S)[:, None], np.fft.fftfreq(S)[None]) / .18) ** 2)).real
    k = dict(brick=9, cobble=11, siding=9, plank=8, wood=5, shingle=9, shingleR=9, asphalt=5, concrete=4, plaster=4, fabric=9).get(name, 6)
    gx = (np.roll(b, -1, 1) - np.roll(b, 1, 1)) * k; gy = (np.roll(b, -1, 0) - np.roll(b, 1, 0)) * k; n = np.dstack([-gx, gy, np.ones_like(gx)]); n /= np.linalg.norm(n, axis=2, keepdims=True)
    nn = ((n * .5 + .5) * 255).astype(np.uint8); r = np.clip(dict(plaster=.9, fabric=.95, wood=.6, plank=.62).get(name, .82) - d * .25, .3, 1); rr = (np.dstack([r, r, r]) * 255).astype(np.uint8)
    for q, x in (("c", rgb), ("n", nn), ("r", rr)): np.ascontiguousarray(np.dstack([x, np.full((S, S), 255, np.uint8)])).tofile(os.path.join(os.environ["TEMP"], f"pbr_{name}_{q}.raw"))
'''
open("make_pbr.py", "w", encoding="utf-8").write(t[:i] + new + t[j:])
