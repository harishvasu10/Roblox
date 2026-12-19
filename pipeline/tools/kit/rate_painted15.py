"""Ranked sheet of the 15 SensBlox-texture main-character outfits (Harish 04:08 IST: "rate our main character's costume")."""
from PIL import Image, ImageDraw, ImageFont
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; f = lambda s: ImageFont.truetype(F, s)
W = '/root/work/p15'
R = [("p08", "Teal Jacket", 9.3), ("p01", "Orange Jacket", 8.9), ("p04", "Red Track", 8.5), ("p03", "Purple Jacket", 8.4),
     ("p10", "Cobalt Vest", 8.1), ("p02", "Green Hoodie", 8.0), ("p07", "Maroon Varsity", 7.9), ("p09", "Coral Hoodie", 7.8),
     ("p12", "Mint Track", 7.6), ("p05", "Navy Vest", 7.4), ("p14", "Olive Jacket", 7.3), ("p15", "Black Jacket", 7.2),
     ("p11", "Slate Jacket", 7.0), ("p13", "Lavender Hoodie", 7.0), ("p06", "Sky Hoodie Shorts", 6.8)]
cw, ch, cols = 330, 470, 5
img = Image.new('RGB', (cw * cols + 20, 120 + 3 * ch + 10), (245, 245, 248)); d = ImageDraw.Draw(img)
d.text((20, 16), 'MAIN CHARACTER COSTUMES - RANKED (score /10)', font=f(46), fill=(20, 20, 30))
d.text((20, 76), 'Readable on phone + TV  |  stands out in dark horror scenes  |  works with the gold streaks  |  unique (not a competitor copy)',
       font=f(20), fill=(70, 70, 85))
for i, (t, lab, sc) in enumerate(R):
    x = 10 + (i % cols) * cw; y = 120 + (i // cols) * ch
    top = i < 3
    d.rounded_rectangle((x + 4, y, x + cw - 4, y + ch - 10), 14, fill=(255, 255, 255),
                        outline=(40, 150, 90) if top else (205, 205, 215), width=4 if top else 2)
    d.text((x + 16, y + 12), f'#{i + 1}  {lab}', font=f(23), fill=(20, 20, 30))
    d.text((x + cw - 92, y + 40), f'{sc:.1f}', font=f(34), fill=(40, 150, 90) if top else (90, 90, 100))
    fr = Image.open(f'{W}/{t}_f.png').convert('RGB')
    img.paste(fr.crop((10, 70, 630, 1000)).resize((250, 375)), (x + 40, y + 78))
img.save('/mnt/project-files/main_character/sensblox_texture_15/00_ranked.jpg', quality=90); print(img.size)
