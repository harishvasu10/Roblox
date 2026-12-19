"""Sheet: main character (#23 golden streaks) in 15 styles, front full body + side + back."""
from PIL import Image, ImageDraw, ImageFont
import os, sys
sys.path.insert(0, '/home/user/roblox/pipeline/blender')
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; f = lambda s: ImageFont.truetype(F, s)
W = '/root/work/s15'; out = '/mnt/project-files/main_character/styles_15'
os.makedirs(out, exist_ok=True)
P = [('s01', 'SensBlox Blue Jacket', 1), ('s02', 'Painted Teal Hoodie', 1), ('s03', 'Painted Coral Track', 1),
     ('s04', 'Painted Sky Vest', 1), ('s05', 'Teal Split Hoodie', 0), ('s06', 'Navy Chevron', 0), ('s07', 'Teal Varsity', 0),
     ('s08', 'Cobalt Rugby', 0), ('s09', 'Purple Track', 0), ('s10', 'Red Flannel', 0), ('s11', 'Mint Raglan', 0),
     ('s12', 'Sky Sport Band', 0), ('s13', 'Denim Over Hoodie', 0), ('s14', 'Charcoal Green Yoke', 0), ('s15', 'Teal Check Overshirt', 0)]
cw, ch = 330, 490; cols = 5
img = Image.new('RGB', (cw * cols + 20, 130 + 3 * ch + 20), (245, 245, 248)); d = ImageDraw.Draw(img)
d.text((20, 18), 'MAIN CHARACTER - 15 styles (hair #23 with golden streaks)', font=f(42), fill=(20, 20, 30))
d.text((20, 82), 'No gold on clothes  |  every style: different clothes, pants, shoes, design  |  blue tag = SensBlox painted-jacket texture',
       font=f(22), fill=(70, 70, 85))
for i, (t, lab, sens) in enumerate(P):
    x = 10 + (i % cols) * cw; y = 130 + (i // cols) * ch
    d.rounded_rectangle((x + 4, y, x + cw - 4, y + ch - 10), 14, fill=(255, 255, 255), outline=(205, 205, 215), width=2)
    d.text((x + 16, y + 12), f'{i + 1}  {lab}', font=f(23), fill=(20, 20, 30))
    if sens:
        d.rounded_rectangle((x + 16, y + 44, x + 196, y + 70), 8, fill=(40, 110, 220)); d.text((x + 24, y + 46), 'SensBlox texture', font=f(18), fill='white')
    fr = Image.open(f'{W}/{t}_f.png').convert('RGB')
    img.paste(fr.crop((10, 70, 630, 1000)).resize((222, 333)), (x + 6, y + 110))
    for k, v in enumerate('sb'):
        im = Image.open(f'{W}/{t}_{v}.png').convert('RGB').crop((150, 70, 490, 1000)).resize((95, 196))
        img.paste(im, (x + 228, y + 78 + k * 200))
img.save(f'{out}/00_fifteen_styles.jpg', quality=90); print(img.size)
for i, (t, lab, sens) in enumerate(P):
    ims = [Image.open(f'{W}/{t}_{v}.png').convert('RGB') for v in 'fsb']
    c = Image.new('RGB', (1920, 1120), (238, 239, 243)); dd = ImageDraw.Draw(c)
    for k, im in enumerate(ims): c.paste(im, (k * 640, 80))
    dd.text((24, 18), f'Style {i + 1}  {lab}{"  (SensBlox texture)" if sens else ""}  -  front / side / back', font=f(36), fill=(20, 20, 30))
    c.save(f'{out}/{i + 1:02d}_{lab.lower().replace(" ", "_")}.jpg', quality=90)
