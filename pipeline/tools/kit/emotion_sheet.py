"""Emotion sheet: locked main character (Teal Jacket) with real classic Roblox face decals."""
from PIL import Image, ImageDraw, ImageFont
import bpy  # noqa: F401  (kit_variants needs mathutils)
import importlib.util, os, sys
sys.path.insert(0, "/home/user/roblox/pipeline/blender")
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; f = lambda s: ImageFont.truetype(F, s)
spec = importlib.util.spec_from_file_location("kv", "/home/user/roblox/pipeline/blender/kit_variants.py")
kv = importlib.util.module_from_spec(spec); spec.loader.exec_module(kv)
ROUND = 'round' in sys.argv[1:]          # Harish 04:31 IST: our own faces, all with the Smile's round eyes
W = '/root/work/emor' if ROUND else '/root/work/emo'
out = '/mnt/project-files/main_character/emotions' + ('_round_eyes' if ROUND else ''); os.makedirs(out, exist_ok=True)
LIST = kv.EMOTIONS_ROUND if ROUND else kv.EMOTIONS
PRE = 'r' if ROUND else 'e'
cols, cw = 6, 320
RBX = {144075659: 'Smile', 209995366: 'Joyful Smile', 7075434: 'Toothy Grin', 7074729: 'Glee', 7074864: 'Winky', 7074786: 'Check It',
       7074991: 'Fearless', 7074764: 'Chill', 7076076: 'Hmmm...', 7075469: ':-/', 7074944: 'Uh Oh', 7075089: 'Whatchoo Talkin Bout',
       7074814: 'Existential Angst', 7076224: 'RAWR!', 7076159: 'Shhh...', 7075502: 'Lazy Eye', 12145366: 'Freckles', 7074893: 'Drool'}
rows = (len(LIST) + cols - 1) // cols
RH = 380 if ROUND else 410
img = Image.new('RGB', (cols * cw + 20, 120 + rows * RH + 10), (245, 245, 248)); d = ImageDraw.Draw(img)
d.text((20, 16), 'MAIN CHARACTER - EMOTION SHEET', font=f(48), fill=(20, 20, 30))
d.text((20, 78), ('Every emotion keeps the round eyes of the Roblox Smile face  |  locked Teal Jacket character' if ROUND else 'Real classic Roblox face decals on our locked Teal Jacket character  |  Roblox face name in grey'), font=f(22), fill=(70, 70, 85))
for i, (fid, lab) in enumerate(LIST):
    x = 10 + (i % cols) * cw; y = 120 + (i // cols) * RH
    d.rounded_rectangle((x + 4, y, x + cw - 4, y + (370 if ROUND else 400)), 14, fill=(255, 255, 255), outline=(205, 205, 215), width=2)
    d.text((x + 16, y + 10), f'{i + 1}  {lab}', font=f(24), fill=(20, 20, 30))
    full = Image.open(f'{W}/{PRE}{i + 1:02d}.png').convert('RGB')
    img.paste(full.resize((300, 300), Image.LANCZOS), (x + 10, y + 48))
    if not ROUND:
        d.text((x + 16, y + 356), f'Roblox: {RBX[fid]}', font=f(18 if len(RBX[fid]) < 18 else 15), fill=(130, 130, 140))
    full.save(f'{out}/{i + 1:02d}_{lab.split(" (")[0].lower().replace(" / ", "_").replace(" ", "_")}.jpg', quality=90)
img.save(f'{out}/00_emotion_sheet.jpg', quality=90); print(img.size)
