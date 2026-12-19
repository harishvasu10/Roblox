from PIL import Image,ImageDraw,ImageFont
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; f=lambda s:ImageFont.truetype(F,s)
W='/root/work/exact'; out='/mnt/project-files/main_character/exact_roblox_hair'
import os; os.makedirs(out,exist_ok=True)
P=[('x56','#56 Crazy Game Dev',248286896),('x52','#52 Black Spiked',3814450142),('x62','#62 Blonde Popstar',835065199),
   ('x108','#108 Midnight Flash',15364595),('x104','#104 Great Hair Day',74174889),('x102','#102 Aqua Dream',168167496),('x23','#23 Dreamy Black',295456068)]
cw=360; H=130+812+276+30
img=Image.new('RGB',(cw*7+20,H),(245,245,248)); d=ImageDraw.Draw(img)
d.text((20,20),'MUSTARD HOODIE - white skin - the REAL Roblox hair models',font=f(50),fill=(20,20,30))
d.text((20,82),'Exact Roblox catalog meshes + textures (same files Roblox uses)  |  left: Roblox picture, right: ours  |  full body front, side + back',font=f(22),fill=(70,70,85))
for i,(t,lab,aid) in enumerate(P):
    x=10+i*cw; y=130
    d.rounded_rectangle((x+4,y,x+cw-4,H-10),14,fill=(255,255,255),outline=(205,205,215),width=2)
    d.text((x+16,y+12),lab,font=f(24),fill=(20,20,30))
    ref=Image.open(f'/tmp/cat/th/{aid}.png').convert('RGBA').resize((150,150)); img.paste(ref,(x+12,y+48),ref)
    d.text((x+16,y+200),'Roblox',font=f(16),fill=(120,120,130))
    head=Image.open(f'{W}/{t}_f.png').convert('RGB').crop((170,60,470,360)).resize((180,180)); img.paste(head,(x+170,y+46))
    d.text((x+176,y+228),'ours',font=f(16),fill=(120,120,130))
    fr=Image.open(f'{W}/{t}_f.png').convert('RGB').resize((340,552)); img.paste(fr,(x+10,y+258))
    for k,v in enumerate('sb'):
        im=Image.open(f'{W}/{t}_{v}.png').convert('RGB').resize((170,276)); img.paste(im,(x+10+k*170,y+812))
img.save(f'{out}/00_exact_roblox_hair_7.jpg',quality=90); print(img.size)
for t,lab,aid in P:
    ims=[Image.open(f'{W}/{t}_{v}.png').convert('RGB') for v in 'fsb']
    c=Image.new('RGB',(1920,1120),(238,239,243)); dd=ImageDraw.Draw(c)
    for i,im in enumerate(ims): c.paste(im,(i*640,80))
    dd.text((24,18),f'Mustard Hoodie, white skin  -  REAL Roblox hair {lab}  -  front / side / back',font=f(34),fill=(20,20,30))
    c.save(f'{out}/{lab.split()[0][1:]}_{"_".join(lab.split()[1:]).lower()}.jpg',quality=90)
