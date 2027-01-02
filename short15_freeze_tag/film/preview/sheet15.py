import sys,os
from PIL import Image,ImageDraw,ImageFont
d,o=sys.argv[1:3]; tags=sys.argv[3].split(','); n=int(sys.argv[4]) if len(sys.argv)>4 else 3; cols=int(sys.argv[5]) if len(sys.argv)>5 else 9
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18); L=[f'{t}_{i}' for t in tags for i in range(1,n+1)]; L=[l for l in L if os.path.exists(f'{d}/{l}.jpg')]
w,h=Image.open(f'{d}/{L[0]}.jpg').size; S=Image.new('RGB',(cols*(w+4),-(-len(L)//cols)*(h+4)))
for k,l in enumerate(L):
    im=Image.open(f'{d}/{l}.jpg'); g=ImageDraw.Draw(im)
    for y,c in((.25,'#f33'),(.64,'#ff0'),(.72,'#ff0'),(.75,'#f33'),(.5,'#0f0')): g.line([0,h*y,w,h*y],fill=c)
    g.line([w/2,0,w/2,h],fill='#0f0'); g.text((4,2),l,fill='white',font=F,stroke_width=2,stroke_fill='black'); S.paste(im,(k%cols*(w+4),k//cols*(h+4)))
S.save(o,quality=88)
