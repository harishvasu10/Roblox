import glob,os,subprocess
from PIL import Image, ImageDraw, ImageFont
D='/tmp/claude-tool-results/b636c5cc-5db8-52f8-8e82-d120400e7d27/'
def f(ts): return glob.glob(D+f'*blob-{ts}-*')[0]
C=[('01_radio_tower_horde_walk','Midnight Radio Tower 0:49 (11M views)','Backward tracking shot: hero walks INSIDE the horde, zombies wipe past the lens, low camera, towers above',['1797153988095','1797153997241','1797153999763']),
('02_radio_tower_push_to_tower','Midnight Radio Tower 0:59','Slow push-in over a sea of zombies, then a fly-through into the tower and a whip to a high drone wide',['1797154010334','1797154012051','1797154014119']),
('03_radio_tower_climb','Midnight Radio Tower 1:16','Low handheld chase: zombies grab, hero climbs the cage ladder, camera rises with him past the horde',['1797154023414','1797154025294','1797154027732']),
('04_radio_tower_payoff_wide','Midnight Radio Tower 1:36','Payoff: hero reaction under green light beams, then a locked-off sunset wide of the tower spraying mist',['1797154037208','1797154038936','1797154041985']),
('05_fire_water_opening_pullback','Water And Fire Don\'t Mix 0:00 (32M views)','Opening shot: fast rocket pull-back from the hero to a giant drone wide of the whole world in 1.5 s',['1797154060740','1797154062539','1797154064598']),
('06_blue_line_city_glide','Don\'t Cross The Blue Line 1:10 (27M views)','Crane down over coral, then a smooth glide forward down the avenue toward the palace (world reveal)',['1797153955947','1797153958356','1797153960863']),
('07_zombies_chase_sounds_bus','Zombies Chase Sounds 1:26 (8M views)','Shaky in-vehicle push on screaming kids, hard cut to a wide side angle of the bus jumping the bridge gap',['1797154085731','1797154087686','1797154089477'])]
B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; R='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
out='/mnt/project-files/short04/sensblox_refs/clips/'; os.makedirs(out,exist_ok=True)
tmp='/tmp/s4/clipframes'; 
import textwrap
for name,src,desc,shots in C:
    d=f'{tmp}/{name}'; os.makedirs(d,exist_ok=True); k=0
    for s in shots:
        im=Image.open(f(s)).convert('RGB')
        tw,th=200,266
        for r in range(2):
            for c in range(4):
                t=im.crop((c*tw,r*th+(1 if r else 0),c*tw+tw,r*th+th)).resize((540,720),Image.LANCZOS)
                canvas=Image.new('RGB',(540,900),'#111'); canvas.paste(t,(0,0))
                dr=ImageDraw.Draw(canvas)
                dr.text((14,730),'SensBlox: '+src,font=ImageFont.truetype(B,19),fill='#ffd23c')
                y=762
                for l in textwrap.wrap(desc,46): dr.text((14,y),l,font=ImageFont.truetype(R,19),fill='#eee'); y+=26
                canvas.save(f'{d}/{k:03d}.png'); k+=1
    subprocess.run(['ffmpeg','-v','error','-y','-framerate','8','-i',f'{d}/%03d.png','-vf','fps=24','-c:v','libx264','-pix_fmt','yuv420p','-crf','20',f'{out}{name}.mp4'],check=True)
    # loop twice for viewing
print(os.listdir(out))
