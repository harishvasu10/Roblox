import json,os,sys
from PIL import Image,ImageDraw,ImageFont
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
T={'hair':'OUR HAIRSTYLES (original, made in Blender)','outfits':'OUR OUTFITS - shirts, hoodies, jackets, layers','pants':'OUR PANTS - jeans, cargo, joggers, shorts, skirts','shoes':'OUR SHOES - sneakers, high-tops, boots, runners','accessories':'OUR ACCESSORIES - caps, beanies, bags, glasses, more'}
out='/mnt/project-files/main_character/our_original_sheets'; os.makedirs(out,exist_ok=True)
for i,s in enumerate(['hair','outfits','pants','shoes','accessories'],1):
    d=f'/home/user/work/kit/{s}'
    if not os.path.exists(d+'/labels.json'): continue
    L=[x for x in json.load(open(d+'/labels.json')) if os.path.exists(f'{d}/{x[0]}.png')]
    t0=Image.open(f'{d}/{L[0][0]}.png'); tw,th=t0.size; sc=0.6 if th>=480 else 0.62
    tw,th=int(tw*sc),int(th*sc); cols=8 if len(L)>20 else (6 if len(L)>12 else 4)
    rows=(len(L)+cols-1)//cols; lab=46
    img=Image.new('RGB',(cols*(tw+12)+12,rows*(th+lab+12)+100),(245,245,248)); dr=ImageDraw.Draw(img)
    dr.text((18,26),T[s]+f'  ({len(L)})',font=ImageFont.truetype(F,40),fill=(20,20,30))
    fn=ImageFont.truetype(F,17); fr=ImageFont.truetype(F,18)
    for k,(tag,label) in enumerate(L):
        x=12+(k%cols)*(tw+12); y=100+(k//cols)*(th+lab+12)
        im=Image.open(f'{d}/{tag}.png').convert('RGB').resize((tw,th))
        dr.rounded_rectangle((x-2,y-2,x+tw+2,y+th+lab),10,fill=(255,255,255),outline=(210,210,220))
        img.paste(im,(x,y)); dr.text((x+8,y+6),f'#{k+1}',font=fr,fill=(200,30,30))
        dr.text((x+8,y+th+12),label,font=fn,fill=(20,20,30))
    img.save(f'{out}/{i}_{s}.jpg',quality=88); print(s,len(L),img.size)
