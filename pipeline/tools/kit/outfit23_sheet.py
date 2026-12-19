"""Sheet: #23 Dreamy Black (golden streaks) main character in 6 outfit options (front/side/back + head close-up)."""
from PIL import Image, ImageDraw, ImageFont
import os
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; f = lambda s: ImageFont.truetype(F, s)
W = '/root/work/o23'; out = '/mnt/project-files/main_character/outfits_23_gold'
os.makedirs(out, exist_ok=True)
P = [('o1', '1  Gold Bolt'), ('o2', '2  Navy Chevron'), ('o3', '3  Split Teal'),
     ('o4', '4  Crimson Racer'), ('o5', '5  Forest Check'), ('o6', '6  Purple Raglan')]
cw = 400; H = 130 + 60 + 650 + 324 + 30
img = Image.new('RGB', (cw * 6 + 20, H), (245, 245, 248)); d = ImageDraw.Draw(img)
d.text((20, 18), 'MAIN CHARACTER - #23 Dreamy Black with golden streaks - 6 outfits', font=f(50), fill=(20, 20, 30))
d.text((20, 82), 'Real Roblox hair  |  no backpack  |  signature gold mark on every outfit  |  subtle knit + denim fabric  |  front, side, back',
       font=f(22), fill=(70, 70, 85))
for i, (t, lab) in enumerate(P):
    x = 10 + i * cw; y = 130
    d.rounded_rectangle((x + 4, y, x + cw - 4, H - 10), 14, fill=(255, 255, 255), outline=(205, 205, 215), width=2)
    d.text((x + 18, y + 14), lab, font=f(30), fill=(20, 20, 30))
    fr = Image.open(f'{W}/{t}_f.png').convert('RGB')
    img.paste(fr.crop((40, 60, 600, 1010)).resize((384, 651)), (x + 8, y + 60))
    for k, v in enumerate('sb'):
        im = Image.open(f'{W}/{t}_{v}.png').convert('RGB').crop((120, 60, 520, 1010)).resize((136, 323))
        img.paste(im, (x + 40 + k * 180, y + 716))
img.save(f'{out}/00_six_outfits.jpg', quality=90); print(img.size)
for t, lab in P:
    ims = [Image.open(f'{W}/{t}_{v}.png').convert('RGB') for v in 'fsb']
    c = Image.new('RGB', (1920, 1120), (238, 239, 243)); dd = ImageDraw.Draw(c)
    for i, im in enumerate(ims): c.paste(im, (i * 640, 80))
    dd.text((24, 18), f'Outfit {lab}  -  #23 golden streaks  -  front / side / back', font=f(36), fill=(20, 20, 30))
    c.save(f'{out}/{t[1]}_{"_".join(lab.split()[1:]).lower()}.jpg', quality=90)
