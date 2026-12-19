import json,os
from PIL import Image,ImageDraw,ImageFont
R=json.load(open('items2.json'))
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
titles={'hair':'1_HAIR - all Roblox hairstyles','face':'2_FACES & EMOTIONS - eyes, mouths, moods','shirt':'3_SHIRTS, T-SHIRTS, HOODIES, JACKETS','pants':'4_PANTS, JEANS, SHORTS, SKIRTS','shoes':'5_SHOES','accessory':'6_ACCESSORIES - hats, glasses, backpacks, scarves'}
out='/mnt/project-files/main_character/catalog_sheets_v2'; os.makedirs(out,exist_ok=True)
def wrap(t,n):
    w=t.split();lines=['']
    for x in w:
        if len(lines[-1])+len(x)+1>n: lines.append(x)
        else: lines[-1]=(lines[-1]+' '+x).strip()
    return lines[:2]
for cat,items in R.items():
    items=[x for x in items if os.path.exists(f'th/{x["id"]}.png')]
    n=len(items); cols=12 if n>60 else (8 if n>24 else 6)
    cw=200; ch=260; ft=ImageFont.truetype(F,15); fn=ImageFont.truetype(F,12); fh=ImageFont.truetype(F,44)
    rows=(n+cols-1)//cols
    img=Image.new('RGB',(cols*cw,rows*ch+100),(245,245,248)); d=ImageDraw.Draw(img)
    t=titles[cat]; d.text((20,24),t.split('_',1)[1]+f'  ({n} items, # = number to pick)',font=fh,fill=(20,20,30))
    for k,x in enumerate(items):
        cx=(k%cols)*cw; cy=100+(k//cols)*ch
        d.rounded_rectangle((cx+5,cy+5,cx+cw-5,cy+ch-5),10,fill=(255,255,255),outline=(210,210,220))
        im=Image.open(f'th/{x["id"]}.png').convert('RGBA').resize((176,176))
        img.paste(im,(cx+12,cy+12),im)
        d.text((cx+12,cy+10),f'#{k+1}',font=ft,fill=(200,30,30))
        for j,l in enumerate(wrap(x['name'],22)): d.text((cx+12,cy+192+j*15),l,font=fn,fill=(20,20,30))
        pr='FREE' if x.get('price')==0 else (f'R$ {x["price"]}' if x.get('price') else 'off sale')
        d.text((cx+12,cy+228),pr,font=ft,fill=(20,140,60) if pr=='FREE' else (90,90,110))
    img.save(f'{out}/{t.split("_")[0]}_{cat}.jpg',quality=86)
    print(cat,n,img.size)
