"""Short #4 zombie face atlas (SensBlox-style zombies: big white eyes, heavy grey lids, tiny pupils, open mouth with teeth).

Same cell layout as the other atlases (4 x 2 cells of 512 px) so Character.setFace(0..7) works after swapping
the atlas on a zombie (see web/short04 zombieFaces()).
  faces_zombie.png: 0 droopy  1 droopy_left  2 snarl  3 blank  4 mom_soft  5 mom_down  6 mom_tear  7 droopy_right
Run: python tools/make_faces_zombie.py
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_faces_googly as g   # noqa: E402

SS, C, s = g.SS, g.C, g.s
INK, WHITE, TEAR = g.INK, g.WHITE, g.TEAR
LID = (118, 130, 140, 255)       # a bit darker than the zombie skin
RING = (80, 86, 96, 120)         # dark under-eye rings
MOUTH = (40, 22, 26, 255)
TOOTH = (236, 232, 214, 255)
GUM = (150, 70, 80, 255)
EY, GAP, R = g.EY, g.GAP, g.R


class ZCell(g.Cell):
    def zeyes(self, look=(0, 0), pupil=12, lid=0.45, brow=None, ring=True, rx=R, ry=R):
        """Big white eyes; the top `lid` fraction is covered by a heavy grey lid with an ink line."""
        for sx in (-1, 1):
            cx = 256 + sx * GAP
            if ring:
                self.d.ellipse(self.box(cx - rx - 8, EY - ry + 30, cx + rx + 8, EY + ry + 22), fill=RING)
            self.d.ellipse(self.box(cx - rx, EY - ry, cx + rx, EY + ry), fill=WHITE, outline=INK, width=s(g.OUTL))
            if pupil:
                lx, ly = look
                px, py = cx + lx * (rx - pupil - 20), EY + 12 + ly * (ry - pupil - 30)
                self.d.ellipse(self.box(px - pupil, py - pupil, px + pupil, py + pupil), fill=INK)
            if lid > 0:
                ly = EY - ry + 2 * ry * lid
                self.d.chord(self.box(cx - rx + 4, EY - ry + 4, cx + rx - 4, EY + ry - 4), 180, 360, fill=LID) if lid >= 0.5 else None
                self.d.rectangle(self.box(cx - rx - 2, EY - ry - 4, cx + rx + 2, ly), fill=(0, 0, 0, 0))
                # redraw the covered part as lid: clip by drawing the eye outline region above ly in lid colour
                self.d.pieslice(self.box(cx - rx, EY - ry, cx + rx, EY + ry), 180, 360, fill=None)
                top = [(x, y) for x, y in self._ellipse_pts(cx, EY, rx, ry) if y <= ly]
                if len(top) > 2:
                    self.d.polygon([self.p(x, y) for x, y in top], fill=LID)
                    self.d.line([self.p(cx - rx * 0.98, ly), self.p(cx + rx * 0.98, ly)], fill=INK, width=s(11))
                    self.d.line([self.p(x, y) for x, y in top], fill=INK, width=s(g.OUTL))
            if brow:
                inner, outer = (EY - ry - 30, EY - ry - 8) if brow == "worried" else (EY - ry + 4, EY - ry - 26)
                self.d.line([self.p(cx - sx * 46, inner), self.p(cx + sx * 46, outer)], fill=INK, width=s(15))

    @staticmethod
    def _ellipse_pts(cx, cy, rx, ry, n=48):
        import math
        return [(cx + rx * math.cos(math.pi + k / n * math.pi), cy + ry * math.sin(math.pi + k / n * math.pi)) for k in range(n + 1)]

    def zmouth(self, w=74, h=70, y=318, teeth=True, lower=False):
        self.d.chord(self.box(256 - w, y - h * 0.35, 256 + w, y + h), 0, 180, fill=MOUTH, outline=INK, width=s(9))
        self.d.rectangle(self.box(256 - w + 4, y - h * 0.35, 256 + w - 4, y + 2), fill=MOUTH)
        self.d.line([self.p(256 - w, y), self.p(256 + w, y)], fill=INK, width=s(9))
        if teeth:
            n, tw = 6, (2 * w - 24) / 6
            for i in range(n):
                x0 = 256 - w + 12 + i * tw
                self.d.rectangle(self.box(x0 + 2, y + 3, x0 + tw - 2, y + 20 + (i % 2) * 4), fill=TOOTH)
        if lower:
            n, tw = 5, (2 * w - 50) / 5
            for i in range(n):
                x0 = 256 - w + 25 + i * tw
                self.d.rectangle(self.box(x0 + 2, y + h * 0.62 - 14, x0 + tw - 2, y + h * 0.62), fill=TOOTH)
        self.d.ellipse(self.box(256 - w * 0.4, y + h * 0.45, 256 + w * 0.4, y + h * 0.85), fill=GUM)

    def slack(self, y=330):
        self.d.ellipse(self.box(256 - 34, y - 22, 256 + 34, y + 30), fill=MOUTH, outline=INK, width=s(9))

    def stitch(self, y=336, w=60):
        self.d.line([self.p(256 - w, y + 6), self.p(256 - w / 3, y - 4), self.p(256 + w / 3, y + 6), self.p(256 + w, y - 2)], fill=INK, width=s(9))
        for k in range(-2, 3):
            x = 256 + k * w / 2.6
            self.d.line([self.p(x, y - 14), self.p(x + 3, y + 16)], fill=INK, width=s(6))


def atlas(d):
    c = ZCell(d, 0); c.zeyes(look=(0.2, 0.1)); c.zmouth()                                   # droopy
    c = ZCell(d, 1); c.zeyes(look=(-0.9, 0.1)); c.slack()                                   # droopy left
    c = ZCell(d, 2); c.zeyes(look=(0, 0.2), pupil=10, lid=0.38, brow="angry"); c.zmouth(w=86, h=92, lower=True)   # snarl
    c = ZCell(d, 3); c.zeyes(pupil=0, lid=0.4); c.slack(y=338)                              # blank
    c = ZCell(d, 4); c.zeyes(look=(0, 0.1), pupil=22, lid=0.42, brow="worried", ring=True); c.mouth_line(w=26, y=340)   # mom soft
    c = ZCell(d, 5); c.zeyes(look=(0, 0.9), pupil=22, lid=0.55, brow="worried"); c.mouth_line(w=22, y=342)            # mom looks down
    c = ZCell(d, 6); c.zeyes(look=(0, 0.2), pupil=22, lid=0.45, brow="worried"); c.mouth_line(w=24, y=342)
    for sx in (-1, 1):                                                                       # mom tear (one cheek drop each)
        cx = 256 + sx * GAP + sx * 30
        c.d.ellipse(c.box(cx - 12, EY + 80, cx + 12, EY + 118), fill=TEAR)
    c = ZCell(d, 7); c.zeyes(look=(0.9, 0.1)); c.stitch()                                   # droopy right, stitched mouth


def main():
    im = Image.new("RGBA", (4 * C, 2 * C), (0, 0, 0, 0))
    atlas(ImageDraw.Draw(im))
    im = im.resize((2048, 1024), Image.LANCZOS)
    im.save(g.ASSETS / "faces_zombie.png")
    print("wrote", g.ASSETS / "faces_zombie.png")


if __name__ == "__main__":
    main()
