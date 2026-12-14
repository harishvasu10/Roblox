"""Short #4 zombie faces in SensBlox style (Harish 2026-12-13: characters like SensBlox's).

His zombies: tall white OVAL eyes with a THIN outline, tiny pupils, a light grey lid over the top, thin brows,
open dark mouths with a row of teeth. Same 4 x 2 layout and meaning as faces_zombie.png, so the page only swaps
the file name:
  0 droopy  1 droopy_left  2 snarl  3 blank  4 mom_soft  5 mom_down  6 mom_tear  7 droopy_right
Run: python tools/make_faces_zombie_sens.py  -> assets/faces_zombie_sens.png
"""
import math

from PIL import Image, ImageDraw

import make_faces_googly as g

g.EY, g.GAP, g.R, g.OUTL = 206, 72, 60, 6        # set before importing the zombie module (it copies these)
import make_faces_zombie as z                    # noqa: E402

INK, WHITE, TEAR, s = g.INK, g.WHITE, g.TEAR, g.s
EY, GAP = g.EY, g.GAP
LID, RING, MOUTH, TOOTH, GUM = z.LID, (80, 86, 96, 90), z.MOUTH, z.TOOTH, z.GUM


class ZS(z.ZCell):
    def eyes_z(self, look=(0, 0), pupil=9, lid=0.28, brow=None, ring=True):
        rx, ry = g.R * 0.78, g.R * 1.05
        for sx in (-1, 1):
            cx = 256 + sx * GAP
            if ring:
                self.d.ellipse(self.box(cx - rx - 6, EY - ry + 34, cx + rx + 6, EY + ry + 18), fill=RING)
            self.d.ellipse(self.box(cx - rx, EY - ry, cx + rx, EY + ry), fill=WHITE)
            if pupil:
                px, py = cx + look[0] * (rx - pupil - 12), EY + 10 + look[1] * (ry - pupil - 24)
                self.d.ellipse(self.box(px - pupil, py - pupil, px + pupil, py + pupil), fill=INK)
            if lid > 0:                                  # light grey lid over the top part, thin ink edge
                ly = EY - ry + 2 * ry * lid
                pts = [(cx + rx * math.cos(math.pi + k / 40 * math.pi), EY + ry * math.sin(math.pi + k / 40 * math.pi)) for k in range(41)]
                top = [(x, y) for x, y in pts if y <= ly]
                if len(top) > 2:
                    xs = [x for x, _ in top]
                    self.d.polygon([self.p(x, y) for x, y in top] + [self.p(max(xs), ly), self.p(min(xs), ly)], fill=LID)
                    self.d.line([self.p(min(xs), ly), self.p(max(xs), ly)], fill=INK, width=s(6))
            self.d.ellipse(self.box(cx - rx, EY - ry, cx + rx, EY + ry), outline=INK, width=s(g.OUTL))
            top_y = EY - ry - 16
            if brow == "angry":
                self.d.line([self.p(cx - sx * 30, top_y + 12), self.p(cx + sx * 30, top_y - 8)], fill=INK, width=s(7))
            elif brow == "worried":
                self.d.line([self.p(cx - sx * 30, top_y - 10), self.p(cx + sx * 30, top_y + 6)], fill=INK, width=s(6))
            else:
                self.d.arc(self.box(cx - 30, top_y - 4, cx + 30, top_y + 14), 200, 340, fill=INK, width=s(5))

    def jaw(self, w=52, h=62, y=322, lower=False):
        """His open zombie mouth: dark D-shape, one row of teeth on top (and bottom when snarling)."""
        self.d.chord(self.box(256 - w, y - h * 0.4, 256 + w, y + h * 0.6), 0, 180, fill=MOUTH, outline=INK, width=s(5))
        self.d.rectangle(self.box(256 - w + 3, y - h * 0.4, 256 + w - 3, y + 1), fill=MOUTH)
        self.d.line([self.p(256 - w, y), self.p(256 + w, y)], fill=INK, width=s(5))
        n, tw = 5, (2 * w - 16) / 5
        for i in range(n):
            x0 = 256 - w + 8 + i * tw
            self.d.rectangle(self.box(x0 + 2, y + 2, x0 + tw - 2, y + 14 + (i % 2) * 3), fill=TOOTH)
        if lower:
            for i in range(4):
                x0 = 256 - w + 20 + i * (2 * w - 40) / 4
                self.d.rectangle(self.box(x0 + 2, y + h * 0.5 - 12, x0 + (2 * w - 40) / 4 - 2, y + h * 0.5), fill=TOOTH)
        else:
            self.d.ellipse(self.box(256 - w * 0.4, y + h * 0.28, 256 + w * 0.4, y + h * 0.55), fill=GUM)

    def slack_s(self, y=332):
        self.d.ellipse(self.box(256 - 24, y - 16, 256 + 24, y + 24), fill=MOUTH, outline=INK, width=s(5))

    def line_s(self, w=24, y=342):
        self.d.line([self.p(256 - w, y), self.p(256 + w, y)], fill=INK, width=s(6))


def atlas(d):
    c = ZS(d, 0); c.eyes_z(look=(0.2, 0.1)); c.jaw()                                              # droopy
    c = ZS(d, 1); c.eyes_z(look=(-0.9, 0.1)); c.slack_s()                                         # droopy left
    c = ZS(d, 2); c.eyes_z(look=(0, 0.2), pupil=8, lid=0.22, brow="angry"); c.jaw(w=62, h=80, lower=True)   # snarl
    c = ZS(d, 3); c.eyes_z(pupil=0, lid=0.3); c.slack_s(y=338)                                    # blank
    c = ZS(d, 4); c.eyes_z(look=(0, 0.1), pupil=14, lid=0.3, brow="worried"); c.line_s(w=22)      # mom soft
    c = ZS(d, 5); c.eyes_z(look=(0, 0.9), pupil=14, lid=0.42, brow="worried"); c.line_s(w=18)     # mom looks down
    c = ZS(d, 6); c.eyes_z(look=(0, 0.2), pupil=14, lid=0.32, brow="worried"); c.line_s(w=20)
    for sx in (-1, 1):                                                                            # mom tear
        cx = 256 + sx * GAP + sx * 26
        c.d.ellipse(c.box(cx - 10, EY + 84, cx + 10, EY + 116), fill=TEAR)
    c = ZS(d, 7); c.eyes_z(look=(0.9, 0.1)); c.stitch(w=50)                                       # droopy right, stitched


def main():
    im = Image.new("RGBA", (4 * g.C, 2 * g.C), (0, 0, 0, 0))
    atlas(ImageDraw.Draw(im))
    im = im.resize((2048, 1024), Image.LANCZOS)
    im.save(g.ASSETS / "faces_zombie_sens.png")
    print("wrote", g.ASSETS / "faces_zombie_sens.png")


if __name__ == "__main__":
    main()
