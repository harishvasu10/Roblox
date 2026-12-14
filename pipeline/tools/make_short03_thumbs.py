from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
import math
F='/home/user/roblox/pipeline/assets/fonts/LilitaOne-Regular.ttf'
O='/tmp/thr/final/'
def load(n):
    im=Image.open(f'/tmp/thr/out_{n}/83_0.5_f4569.png').convert('RGB')
    im=ImageEnhance.Brightness(im).enhance(1.12); im=ImageEnhance.Contrast(im).enhance(1.08); im=ImageEnhance.Color(im).enhance(1.15)
    return im
def fit(im,w,h,cx=0.5,cy=0.5):
    s=max(w/im.width,h/im.height); im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    x=int((im.width-w)*cx); y=int((im.height-h)*cy); return im.crop((x,y,x+w,y+h))
def text(base,s,cx,cy,size,fill=(255,212,0),angle=-3,maxw=None):
    f=ImageFont.truetype(F,size)
    while maxw and f.getlength(s)>maxw: size-=4; f=ImageFont.truetype(F,size)
    st=max(6,size//9)
    bb=f.getbbox(s,stroke_width=st); w=bb[2]-bb[0]+60; h=bb[3]-bb[1]+60
    L=Image.new('RGBA',(w,h+st)); d=ImageDraw.Draw(L)
    # hard drop shadow (no blur = no glow)
    d.text((30-bb[0]+st//2,30-bb[1]+st),s,font=f,fill=(0,0,0,200),stroke_width=st,stroke_fill=(0,0,0,200))
    d.text((30-bb[0],30-bb[1]),s,font=f,fill=fill,stroke_width=st,stroke_fill=(0,0,0))
    L=L.rotate(angle,resample=Image.BICUBIC,expand=True)
    base.paste(L,(int(cx-L.width/2),int(cy-L.height/2)),L)
def band(base,cy,angle=-3,th=14,col=(255,212,0)):
    d=ImageDraw.Draw(base); W=base.width; t=math.tan(math.radians(-angle))
    for off,c,w in [(0,(0,0,0),th+10),(0,col,th)]:
        d.line([(0,cy+W/2*t),(W,cy-W/2*t)],fill=c,width=w)
def arrow(base,tip,ang,ln,col=(235,30,30)):
    # red arrow pointing at tip, coming from direction ang (deg)
    d=ImageDraw.Draw(base); a=math.radians(ang); ux,uy=math.cos(a),math.sin(a)
    tail=(tip[0]+ux*ln,tip[1]+uy*ln); hw=ln*0.28; hl=ln*0.38
    base_pt=(tip[0]+ux*hl,tip[1]+uy*hl); px,py=-uy,ux
    head=[tip,(base_pt[0]+px*hw,base_pt[1]+py*hw),(base_pt[0]-px*hw,base_pt[1]-py*hw)]
    sw=ln*0.12
    for c,e in [((0,0,0),10),(col,0)]:
        d.line([base_pt,tail],fill=c,width=int(sw+e))
        hh=[(x+(0),y) for x,y in head]
        if e: 
            d.polygon(head,fill=c,outline=c,width=e)
        else: d.polygon(head,fill=c)
VA,VB,VCt,VCb,LA,LB=[load(n) for n in ['VA','VB','VCt','VCb','LA','LB']]
# ---- A: IT TURNED!
v=fit(VA,1080,1920); band(v,1330); text(v,"IT TURNED!",540,1320,190,maxw=980); v.save(O+'short03_thumb_A_it_turned_vertical.jpg',quality=95)
l=fit(LA,1280,720); text(l,"IT TURNED!",380,560,150,maxw=640); l.save(O+'short03_thumb_A_it_turned_landscape.jpg',quality=95)
# ---- B: BEHIND YOU...
v=fit(VB,1080,1920); text(v,"BEHIND",540,250,210,angle=-3); text(v,"YOU...",540,470,210,angle=-3); arrow(v,(830,700),-60,260)
v.save(O+'short03_thumb_B_behind_you_vertical.jpg',quality=95)
l=fit(LB,1280,720); text(l,"BEHIND YOU...",900,640,110,maxw=720); arrow(l,(860,285),-35,140); l.save(O+'short03_thumb_B_behind_you_landscape.jpg',quality=95)
# ---- C: DON'T SMASH IT! (split, Short #2 layout)
v=Image.new('RGB',(1080,1920)); v.paste(fit(VCt,1080,960,0.5,0.30),(0,0)); v.paste(fit(VCb,1080,960,0.5,0.28),(0,960))
band(v,960,th=18); text(v,"DON'T SMASH IT!",540,960,150,maxw=1000); v.save(O+'short03_thumb_C_dont_smash_vertical.jpg',quality=95)
l=Image.new('RGB',(1280,720)); l.paste(fit(VCt,640,720,0.5,0.25),(0,0)); l.paste(fit(VCb,640,720,0.5,0.28),(640,0))
ImageDraw.Draw(l).rectangle((632,0,648,720),fill=(255,212,0)); ImageDraw.Draw(l).rectangle((628,0,631,720),fill=0); ImageDraw.Draw(l).rectangle((649,0,652,720),fill=0)
text(l,"DON'T SMASH IT!",640,610,120,angle=-2,maxw=900); l.save(O+'short03_thumb_C_dont_smash_landscape.jpg',quality=95)
# preview sheet
import glob
vs=[Image.open(O+f'short03_thumb_{k}_vertical.jpg').resize((360,640)) for k in ['A_it_turned','B_behind_you','C_dont_smash']]
ls=[Image.open(O+f'short03_thumb_{k}_landscape.jpg').resize((480,270)) for k in ['A_it_turned','B_behind_you','C_dont_smash']]
S=Image.new('RGB',(3*480+40,640+270+30),(20,20,20))
for i,(a,b) in enumerate(zip(vs,ls)):
    S.paste(a,(i*(480+20)+60,0)); S.paste(b,(i*(480+20),660))
S.save(O+'short03_thumbs_preview.jpg',quality=90)
