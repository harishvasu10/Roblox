import sys
from PIL import Image, ImageDraw, ImageFont
S='C:/Users/HP/Downloads/roblox_studio_short16'; ft=ImageFont.truetype('arialbd.ttf',18); L=[int(x) for x in sys.argv[2].split(',')]; n=9
I=Image.new('RGB',(n*222,((len(L)+n-1)//n)*414)); d=ImageDraw.Draw(I)
for k,j in enumerate(L):
    x,y=k%n*222,k//n*414; im=Image.open(f'{S}/{sys.argv[1]}/f{int(j):04d}.jpg').convert('RGB'); I.paste(im.resize((220,391)),(x,y+20)); d.text((x+4,y),str(j),fill=(255,255,0),font=ft)
I.save(S+'/pics/look21/'+sys.argv[3])
