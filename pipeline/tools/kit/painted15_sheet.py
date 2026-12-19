"""Sheet: main character (#23 golden streaks) in 15 styles, front full body + side + back."""
from PIL import Image, ImageDraw, ImageFont
import os, sys
sys.path.insert(0, '/home/user/roblox/pipeline/blender')
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; f = lambda s: ImageFont.truetype(F, s)
W = '/root/work/p15'; out = '/mnt/project-files/main_character/sensblox_texture_15'
os.makedirs(out, exist_ok=True)
sys.path.insert(0, '/home/user/roblox/pipeline/blender')
P = [(t, l, 1) for t, l in [('p01', 'Orange Jacket'), ('p02', 'Green Hoodie'), ('p03', 'Purple Jacket'), ('p04', 'Red Track'),
     ('p05', 'Navy Vest'), ('p06', 'Sky Hoodie Shorts'), ('p07', 'Maroon Varsity'), ('p08', 'Teal Jacket'), ('p09', 'Coral Hoodie'),
     ('p10', 'Cobalt Vest'), ('p11', 'Slate Jacket'), ('p12', 'Mint Track'), ('p13', 'Lavender Hoodie'), ('p14', 'Olive Jacket'),
     ('p15', 'Black Jacket')]]
cw, ch = 330, 490; cols = 5
img = Image.new('RGB', (cw * cols + 20, 130 + 3 * ch + 20), (245, 245, 248)); d = ImageDraw.Draw(img)
d.text((20, 18), 'MAIN CHARACTER - 15 more outfits, all with the SensBlox texture', font=f(42), fill=(20, 20, 30))
d.text((20, 82), 'Hair #23 golden streaks  |  classic Roblox Smile face  |  painted fold shading, dark front edges, stitched cuffs + hem',
       font=f(22), fill=(70, 70, 85))
for i, (t, lab, sens) in enumerate(P):
    x = 10 + (i % cols) * cw; y = 130 + (i // cols) * ch
    d.rounded_rectangle((x + 4, y, x + cw - 4, y + ch - 10), 14, fill=(255, 255, 255), outline=(205, 205, 215), width=2)
    d.text((x + 16, y + 12), f'{i + 1}  {lab}', font=f(23), fill=(20, 20, 30))
    fr = Image.open(f'{W}/{t}_f.png').convert('RGB')
    img.paste(fr.crop((10, 70, 630, 1000)).resize((222, 333)), (x + 6, y + 110))
    for k, v in enumerate('sb'):
        im = Image.open(f'{W}/{t}_{v}.png').convert('RGB').crop((150, 70, 490, 1000)).resize((95, 196))
        img.paste(im, (x + 228, y + 78 + k * 200))
img.save(f'{out}/00_all_15.jpg', quality=90); print(img.size)
for i, (t, lab, sens) in enumerate(P):
    ims = [Image.open(f'{W}/{t}_{v}.png').convert('RGB') for v in 'fsb']
    c = Image.new('RGB', (1920, 1120), (238, 239, 243)); dd = ImageDraw.Draw(c)
    for k, im in enumerate(ims): c.paste(im, (k * 640, 80))
    dd.text((24, 18), f'Outfit {i + 1}  {lab}  (SensBlox texture)  -  front / side / back', font=f(36), fill=(20, 20, 30))
    c.save(f'{out}/{i + 1:02d}_{lab.lower().replace(" ", "_")}.jpg', quality=90)
