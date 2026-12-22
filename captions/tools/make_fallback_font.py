"""Builds public/GneefFallback-Bold.ttf: a free stand-in for Tahoma Bold (which only ships with Windows).
Shapes: DejaVu Sans Condensed Bold. Letter spacing: Tahoma Bold's, read from Wine's free Tahoma.

  python tools/make_fallback_font.py DejaVuSansCondensed-Bold.ttf wine/tahomabd.ttf public/GneefFallback-Bold.ttf
"""
import sys
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._g_l_y_f import GlyphCoordinates
from fontTools.subset import Subsetter, Options

shapes, metrics, out = sys.argv[1:]
f, m = TTFont(shapes), TTFont(metrics)
opts = Options()
opts.layout_features = []
opts.hinting = False
opts.name_IDs = ["*"]
s = Subsetter(opts)
s.populate(unicodes=range(0x20, 0x17F))
s.subset(f)

scale = 91 / 90  # best match on Gneef's frames
size = f["head"].unitsPerEm
glyf, hmtx, cmap, mcmap = f["glyf"], f["hmtx"], f.getBestCmap(), m.getBestCmap()
for name in glyf.keys():  # flatten accents etc. first, so moving a letter cannot move it twice
    g = glyf[name]
    if g.isComposite():
        coords, ends, flags = g.getCoordinates(glyf)
        g.numberOfContours = len(ends)
        g.coordinates, g.endPtsOfContours, g.flags = coords, ends, flags
        g.program = __import__("fontTools.ttLib.tables.ttProgram", fromlist=["Program"]).Program()
        del g.components
done = set()
for code, name in cmap.items():
    if name in done:
        continue
    done.add(name)
    old = hmtx[name][0] * scale
    new = m["hmtx"][mcmap[code]][0] / m["head"].unitsPerEm * size if code in mcmap else old
    g = glyf[name]
    if g.numberOfContours:
        g.coordinates = GlyphCoordinates([(round(x * scale + (new - old) / 2), round(y * scale)) for x, y in g.coordinates])
        g.recalcBounds(glyf)
        hmtx[name] = (round(new), g.xMin)
    else:
        hmtx[name] = (round(new), 0)
for rec in f["name"].names:
    if rec.nameID in (1, 3, 4, 6, 16):
        rec.string = "GneefFallback" if rec.nameID != 6 else "GneefFallback-Bold"
f.save(out)
