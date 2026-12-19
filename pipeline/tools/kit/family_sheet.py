"""Family sheets: sister / mom / dad, 5 styles each: one overview per person + one image per style (front/side/back)."""
from PIL import Image, ImageDraw, ImageFont
import os, sys
sys.path.insert(0, '/home/user/roblox/pipeline/blender')
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; f = lambda s: ImageFont.truetype(F, s)
V3 = 'v3' in sys.argv[1:]     # Harish 04:15 IST: mom + dad with ten different fabric patterns, no painted print
W = '/root/work/fam3' if V3 else '/root/work/fam'
out = '/mnt/project-files/main_character/family' + ('_v3_mom_dad' if V3 else '')
os.makedirs(out, exist_ok=True)
import bpy  # noqa: F401  (kit_variants pulls in kit_hair, which needs mathutils)
import importlib.util
spec = importlib.util.spec_from_file_location("kv", "/home/user/roblox/pipeline/blender/kit_variants.py")
# kit_variants imports nothing from bpy, so it can be read here for the labels
kv = importlib.util.module_from_spec(spec); spec.loader.exec_module(kv)
GROUPS = [("mom", "MOM - blonde hair", kv.MOM5_V3), ("dad", "DAD - black hair", kv.DAD5_V3)] if V3 else [("sister", "HIS SISTER - full blonde hair", kv.SISTER5), ("mom", "MOM - blonde hair", kv.MOM5), ("dad", "DAD - black hair", kv.DAD5)]
for key, title, items in GROUPS:
    cw = 380
    img = Image.new('RGB', (cw * 5 + 20, 130 + 700), (245, 245, 248)); d = ImageDraw.Draw(img)
    d.text((20, 18), f'{title} - 5 styles', font=f(46), fill=(20, 20, 30))
    d.text((20, 78), ('Real Roblox catalog hair  |  every outfit a different fabric pattern  |  no painted print  |  front + side + back' if V3 else 'Real Roblox catalog hair  |  classic Smile face  |  SensBlox painted texture  |  front + side + back'),
           font=f(22), fill=(70, 70, 85))
    for i, (t, lab, _) in enumerate(items):
        x = 10 + i * cw; y = 130
        d.rounded_rectangle((x + 4, y, x + cw - 4, y + 690), 14, fill=(255, 255, 255), outline=(205, 205, 215), width=2)
        d.text((x + 16, y + 12), f'{i + 1}  {lab.split(" - ", 1)[1]}', font=f(21), fill=(20, 20, 30))
        fr = Image.open(f'{W}/{t}_f.png').convert('RGB')
        img.paste(fr.crop((40, 40, 600, 1020)).resize((250, 437)), (x + 6, y + 50))
        for k, v in enumerate('sb'):
            im = Image.open(f'{W}/{t}_{v}.png').convert('RGB').crop((150, 40, 490, 1020)).resize((105, 302))
            img.paste(im, (x + 262 if k == 0 else x + 262, y + 50 + k * 310) if False else (x + 262, y + 50 + k * 315))
    img.save(f'{out}/00_{key}_5_styles.jpg', quality=90)
    for i, (t, lab, _) in enumerate(items):
        ims = [Image.open(f'{W}/{t}_{v}.png').convert('RGB') for v in 'fsb']
        c = Image.new('RGB', (1920, 1120), (238, 239, 243)); dd = ImageDraw.Draw(c)
        for k, im in enumerate(ims): c.paste(im, (k * 640, 80))
        dd.text((24, 18), f'{lab}  (style {i + 1})  -  front / side / back', font=f(36), fill=(20, 20, 30))
        c.save(f'{out}/{key}_{i + 1}_{lab.split(" - ", 1)[1].lower().replace(" + ", "_").replace(" ", "_")}.jpg', quality=90)
print('ok')
