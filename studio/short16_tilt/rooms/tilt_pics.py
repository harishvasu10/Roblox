# papers and pictures of the Tilt rooms (ti_*)
from piclib import *
def houses(d,m,n):       # kids' room: small houses and clouds, calm
    C=[(196,206,206),(206,196,176),(188,204,196)]
    for k in range(4):
        for j in range(4):
            X,Y=(k+.5*(j%2)+.25)*n/4,(j+.5)*n/4
            def f(X,Y,k=k,j=j):
                c=C[(k+j)%3]
                if (k+2*j)%3==0:
                    for dx,dy,r in ((-34,6,22),(0,-6,32),(34,6,24)): d.ellipse([X+dx-r,Y+dy-r*.8,X+dx+r,Y+dy+r*.8],fill=(236,236,230)); m.ellipse([X+dx-r,Y+dy-r*.8,X+dx+r,Y+dy+r*.8],fill=200)
                else:
                    d.rectangle([X-30,Y-26,X+30,Y+44],fill=c); m.rectangle([X-30,Y-26,X+30,Y+44],fill=220); d.polygon([(X-40,Y-26),(X,Y-66),(X+40,Y-26)],fill=tuple(int(v*.86) for v in c)); m.polygon([(X-40,Y-26),(X,Y-66),(X+40,Y-26)],fill=255); d.ellipse([X-11,Y-12,X+11,Y+10],fill=(228,222,204)); d.rectangle([X-9,Y+18,X+9,Y+44],fill=(228,222,204))
            wrap(f,X,Y,90,n)
paper('ti_houses',(224,217,198),houses)
def sprig(d,m,n):        # grandma: small sprigs, grey lilac
    for k in range(6):
        for j in range(6):
            X,Y=(k+.5*(j%2)+.25)*n/6,(j+.5)*n/6
            def f(X,Y):
                d.line([X,Y+40,X,Y-10],fill=(134,142,130),width=4)
                for s in (-1,1): d.ellipse([X+s*16-13,Y+14-6,X+s*16+13,Y+14+6],fill=(140,150,134)); m.ellipse([X+s*16-13,Y+14-6,X+s*16+13,Y+14+6],fill=200)
                for a in range(5): x,y=X+15*cos(a*1.257),Y-22+15*sin(a*1.257); d.ellipse([x-10,y-10,x+10,y+10],fill=(172,158,180)); m.ellipse([x-10,y-10,x+10,y+10],fill=255)
                d.ellipse([X-6,Y-28,X+6,Y-16],fill=(214,196,150))
            wrap(f,X,Y,60,n)
paper('ti_sprig',(204,199,202),sprig)
def tiles(name,a,b,joint,per):  # glazed square tiles
    def f(d,m,n):
        r=np.random.default_rng(8); s=n/per
        for i in range(per):
            for j in range(per):
                c=a if (i+j)%2 else b; k=1+(r.random()-.5)*.07; q=[i*s+4,j*s+4,(i+1)*s-4,(j+1)*s-4]; d.rounded_rectangle(q,6,fill=tuple(int(min(255,v*k)) for v in c)); m.rounded_rectangle(q,6,fill=255)
    paper(name,joint,f,150,2.2)
tiles('ti_tilek',(226,224,214),(214,216,208),(168,164,154),8)
tiles('ti_tileb',(188,206,210),(202,216,217),(150,160,162),8)
tiles('ti_floork',(206,198,180),(96,122,124),(110,106,98),4)
def candy(d,m,n):        # toy shop: broad quiet stripes
    for k in range(8):
        x=k*128; d.rectangle([x,0,x+64,n],fill=(212,196,162)); m.rectangle([x,0,x+64,n],fill=150)
paper('ti_candy',(226,214,186),candy)
# signs and labels
def sign(name,w,h,bg,fg,text,size,border=None,extra=None):
    im=Image.new('RGB',(w,h),bg); d=ImageDraw.Draw(im); 
    if border: d.rounded_rectangle([10,10,w-10,h-10],18,outline=border,width=8)
    ft=ImageFont.truetype(F,size)
    lines=text.split('\n'); y=h/2-size*.62*len(lines)
    for t in lines: l=d.textlength(t,font=ft); d.text(((w-l)/2,y),t,font=ft,fill=fg); y+=size*1.22
    if extra: extra(d)
    im.save(TEX+name+'.png')
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
sign('ti_jam',512,256,(236,226,200),(120,34,34),'JAM',150,(150,100,60))
sign('ti_marbles',768,256,(168,44,40),(248,238,214),'MARBLES',130,(248,238,214))
sign('ti_price',256,160,(242,232,200),(90,60,40),'5 c',84,(150,110,70))
sign('ti_menu',512,640,(46,60,56),(232,228,210),'HOLD ON\nTO YOUR\nTOAST',84,(180,140,90))
sign('ti_toys',1024,256,(224,206,170),(120,60,40),'TOY SHOP',150,(150,100,60))
def clockface(n=512):
    im=Image.new('RGBA',(n,n),(0,0,0,0)); d=ImageDraw.Draw(im); d.ellipse([4,4,n-4,n-4],fill=(238,230,208,255),outline=(90,60,40,255),width=14); ft=ImageFont.truetype(F,54)
    for k in range(1,13): a=k*pi/6; t=str(k); l=d.textlength(t,font=ft); d.text((n/2+sin(a)*n*.37-l/2,n/2-cos(a)*n*.37-32),t,font=ft,fill=(40,34,30,255))
    im.save(TEX+'ti_clock.png')
clockface()
# spider web (alpha)
im=Image.new('RGBA',(512,512),(0,0,0,0)); d=ImageDraw.Draw(im)
A=[k*pi/7+.05 for k in range(-1,9)]
for a in A: d.line([0,0,510*cos(a*.5),510*sin(a*.5)],fill=(240,240,240,200),width=3)
for r in range(60,500,52): d.line([(r*(1-.10*(k%2==1))*cos(a*.25),r*(1-.10*(k%2==1))*sin(a*.25)) for k,a in enumerate(np.linspace(-.1,2*pi+.1,19))],fill=(240,240,240,190),width=3)
im.save(TEX+'ti_web.png')
# child drawings for the kids' room: Lily + brother hand in hand, a strapped house
def kid(d,x,y,s,shirt,hair):
    d.ellipse([x-s*.35,y-s*1.7,x+s*.35,y-s],fill=(250,244,236),outline=(40,36,40),width=4); d.arc([x-s*.36,y-s*1.75,x+s*.36,y-s*1.05],170,370,fill=hair,width=int(s*.16)); d.rectangle([x-s*.34,y-s,x+s*.34,y-s*.2],fill=shirt); [d.line([x+q*s*.18,y-s*.2,x+q*s*.18,y+s*.35],fill=(40,40,50),width=9) for q in (-1,1)]; d.arc([x-s*.18,y-s*1.45,x+s*.18,y-s*1.15],20,160,fill=(40,36,40),width=4); [d.ellipse([x+q*s*.13-5,y-s*1.42,x+q*s*.13+5,y-s*1.33],fill=(40,36,40)) for q in (-1,1)]
im=Image.new('RGB',(512,400),(244,238,222)); d=ImageDraw.Draw(im); d.rectangle([0,340,512,400],fill=(150,182,130)); kid(d,180,300,90,(236,170,190),(226,190,90)); kid(d,330,300,120,(40,150,150),(40,36,40)); d.line([212,240,290,228],fill=(200,40,44),width=12); d.ellipse([420,24,486,90],fill=(244,206,96)); im=im.filter(ImageFilter.GaussianBlur(.6)); im.save(TEX+'ti_draw1.png')
im=Image.new('RGB',(400,512),(240,236,224)); d=ImageDraw.Draw(im); d.rectangle([110,170,290,440],fill=(196,120,92)); d.polygon([(90,170),(200,60),(310,170)],fill=(80,84,96)); [d.line([x,120,x-30 if x<200 else x+30,480],fill=(236,130,40),width=16) for x in (130,270)]; d.ellipse([165,210,235,280],fill=(250,226,140)); d.rectangle([170,340,230,440],fill=(90,60,44)); im.save(TEX+'ti_draw2.png')
