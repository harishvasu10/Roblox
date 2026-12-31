import sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
# src out line1 line2 color2 [top] [shift]
src,out,l1,l2,col=sys.argv[1:6]; top=float(sys.argv[6]) if len(sys.argv)>6 else .045; shift=float(sys.argv[7]) if len(sys.argv)>7 else 0
W,H=2160,3840
im=Image.open(src).convert('RGB'); s=max(W/im.width,H/im.height)
im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS); x=(im.width-W)//2; y=(im.height-H)//2; im=im.crop((x,y,x+W,y+H))
if shift:
    d=int(H*shift); n=im.copy(); n.paste(im,(0,d)); n.paste(im.crop((0,0,W,d+8)).transpose(Image.FLIP_TOP_BOTTOM).resize((W,d+8)),(0,0)) if False else n.paste(im.crop((0,0,W,60)).resize((W,d+4)),(0,0)); im=n
def fit(t,w,mx):
    z=mx
    while ImageFont.truetype('/tmp/th/anton.ttf',z).getlength(t)>w: z-=6
    return z
if shift:
    top_=im.crop((0,0,W,d+260)).filter(ImageFilter.GaussianBlur(60)); mk=Image.new('L',(W,d+260),255); dm=ImageDraw.Draw(mk)
    for q in range(200): dm.line((0,d+60+q,W,d+60+q),fill=int(255*(1-q/200)))
    im.paste(top_,(0,0),mk)
lines=[]
if l1: lines.append((l1,fit(l1,W*.6,int(sys.argv[9]) if len(sys.argv)>9 else 330),(255,255,255)))
lines.append((l2,fit(l2,W*.86,int(sys.argv[8]) if len(sys.argv)>8 else 560),{'y':(255,220,20),'r':(255,20,20)}[col]))
sh=Image.new('L',(W,H),0); ds=ImageDraw.Draw(sh); d=ImageDraw.Draw(im); y=int(H*top); pos=[]
for t,z,c in lines:
    f=ImageFont.truetype('/tmp/th/anton.ttf',z); b=f.getbbox(t); pos.append((t,f,c,(W-(b[2]-b[0]))//2-b[0],y-b[1],max(8,int(z*.05)))); y+=b[3]-b[1]+int(z*.12)+20
for t,f,c,x,yy,k in pos: ds.text((x+8,yy+18),t,font=f,fill=190,stroke_width=k+8,stroke_fill=190)
sh=sh.resize((W//4,H//4)).filter(ImageFilter.GaussianBlur(6)).resize((W,H)); im.paste((0,0,0),(0,0),sh.point(lambda v:int(v*.75))); d=ImageDraw.Draw(im)
for t,f,c,x,yy,k in pos: d.text((x,yy),t,font=f,fill=c,stroke_width=k,stroke_fill=(0,0,0))
im.save(out,quality=93); print(out,'title bottom',round(y/H,3))
