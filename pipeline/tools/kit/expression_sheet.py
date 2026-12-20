"""Special expression sheet (Harish 04:36 IST): 30 round-eye faces on the locked main character, each tagged with the
script moment it is for (learned from how a hit Short matches faces to lines)."""
from PIL import Image, ImageDraw, ImageFont
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from round_faces import SPECIAL
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; FR = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
f = lambda s: ImageFont.truetype(F, s); fr = lambda s: ImageFont.truetype(FR, s)
PLAIN = 'plain' in sys.argv[1:]          # Harish 05:34 IST: same faces on a plain Roblox head, for ALL characters
W = '/root/work/exprp' if PLAIN else '/root/work/expr'
out = '/mnt/project-files/expressions' if PLAIN else '/mnt/project-files/main_character/expression_sheet'
os.makedirs(out, exist_ok=True); PRE = 'p' if PLAIN else 'x'
GROUPS = [(0, "TALKING & HAPPY"), (4, "SNEAKY / ACTING"), (8, "TROUBLE"), (16, "FEELINGS"), (22, "SCRIPT EYE MOMENTS")]
cols, cw, rh = 6, 320, 420
rows = (len(SPECIAL) + cols - 1) // cols
img = Image.new('RGB', (cols * cw + 20, 210 + rows * rh + 10), (245, 245, 248)); d = ImageDraw.Draw(img)
d.text((20, 16), ('EXPRESSION SHEET - ALL CHARACTERS' if PLAIN else 'MAIN CHARACTER - SPECIAL EXPRESSION SHEET'), font=f(46), fill=(20, 20, 30))
d.text((20, 74), 'Round eyes with moving pupils on every face  |  grey line = the script moment each face is for', font=f(22), fill=(70, 70, 85))
for k, t in enumerate(['Rules: change the face on the line that causes it (on the key word, or at the cut)  |  act the words literally',
                       '("I closed my eyes" = eyes shut, "opened one eye" = one eye)  |  the other character shows the opposite reaction',
                       '|  sweat drop = nervous, tears = sad  |  his face reads at phone size: waist-up framing for every face change']):
    d.text((20, 110 + k * 28), t, font=fr(20), fill=(60, 60, 75))
for i, (key, lab, cue) in enumerate(SPECIAL):
    x = 10 + (i % cols) * cw; y = 210 + (i // cols) * rh
    d.rounded_rectangle((x + 4, y, x + cw - 4, y + rh - 12), 14, fill=(255, 255, 255), outline=(205, 205, 215), width=2)
    d.text((x + 16, y + 10), f'{i + 1}  {lab}', font=f(22), fill=(20, 20, 30))
    full = Image.open(f'{W}/{PRE}{i + 1:02d}.png').convert('RGB')
    img.paste(full.resize((300, 300), Image.LANCZOS), (x + 10, y + 46))
    d.text((x + 16, y + 356), cue, font=f(17 if len(cue) < 26 else 15), fill=(120, 120, 135))
    full.save(f'{out}/{i + 1:02d}_{key}.jpg', quality=90)
img.save(f'{out}/00_expression_sheet_all_characters.jpg' if PLAIN else f'{out}/00_special_expression_sheet.jpg', quality=90); print(img.size)
