from PIL import Image,ImageDraw,ImageFont
import os
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; FR='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
f=lambda s,b=True:ImageFont.truetype(F if b else FR,s)
M='/home/user/work/main'; out='/mnt/project-files/main_character/ten_styles'; os.makedirs(out,exist_ok=True)
R=[('c04','Mustard Hoodie',(9,9,9,9,9),'Brightest silhouette in dark horror scenes; curly hair + mustard reads at phone size.'),
   ('c01','Varsity Wolf',(9,10,8,8,9),'Most iconic outfit; nobody in our lane wears a varsity jacket.'),
   ('c10','Classic Jake',(8,8,8,9,9),'Our current hero, polished; keeps continuity with Shorts #4-#6.'),
   ('c03','Track Jacket',(7,7,9,8,9),'Clean sporty look, very unique teal; less bold from far away.'),
   ('c02','Rugby Stripes',(9,9,5,8,8),'Strong read, but stripes are Baseplate\'s signature.'),
   ('c07','Flannel Layer',(7,7,8,9,8),'Real everyday kid, great for stories; less memorable.'),
   ('c05','Night Explorer',(7,6,8,10,7),'Perfect for horror (flashlight, boots); green blends into night.'),
   ('c06','Puffer Street',(8,7,7,7,8),'Platinum hair pops, but dark outfit gets lost at night.'),
   ('c09','Maroon Emo',(8,8,6,7,8),'Cool and moody, but close to HaroTalks\' dark-hoodie kid.'),
   ('c08','Surf Vest',(8,7,8,6,8),'Fun and bright, but shorts feel summer-only, odd in winter stories.')]
crit='Score /50 = Readable silhouette + Signature look + Unique vs competitors + Horror-story fit + Professional polish (each /10)'
# competitor strip
comp=[('itsbaseplate',1,'Baseplate: blonde spiky hair, yellow/black stripes'),('SensBloxx',3,'SensBlox: bald white head, blue jacket'),
      ('Gneef',1,'Gneef: orange/blonde anime hair'),('volzewho',1,'Volze: classic blocky, plain colours'),('HaroTalks',4,'HaroTalks: dark hoodie kid')]
fw,fh=300,488; sw,sh=150,244; cw,ch=fw+sw+30,fh+180; cols=5
W=cols*cw+30; top=520
img=Image.new('RGB',(W,top+2*ch+40),(245,245,248)); d=ImageDraw.Draw(img)
d.text((24,18),'OUR MAIN CHARACTER - 10 STYLES, RANKED',font=f(54),fill=(20,20,30))
d.text((24,86),crit,font=f(22,False),fill=(60,60,75))
d.text((24,128),'Competitor main characters we ranked against:',font=f(26),fill=(20,20,30))
for k,(c,idx,lab) in enumerate(comp):
    ids=[l.strip() for l in open(f'/tmp/yt/{c}/ids')]
    im=Image.open(f'/tmp/yt/{c}/{ids[idx]}.jpg').convert('RGB'); w,h=im.size
    t=im.crop((w//2-100,0,w//2+100,h)).resize((180,324))
    x=24+k*470; img.paste(t,(x,170))
    words=lab.split(': '); d.text((x+192,190),words[0],font=f(22),fill=(20,20,30))
    yy=222
    ls=['']
    for wd in words[1].split():
        if len(ls[-1])+len(wd)+1>22: ls.append(wd)
        else: ls[-1]=(ls[-1]+' '+wd).strip()
    for chunk in ls:
        d.text((x+192,yy),chunk,font=f(18,False),fill=(60,60,75)); yy+=24
for r,(tag,name,sc,why) in enumerate(R):
    x=15+(r%cols)*cw; y=top+(r//cols)*ch
    d.rounded_rectangle((x,y,x+cw-15,y+ch-15),16,fill=(255,255,255),outline=(205,205,215),width=2)
    img.paste(Image.open(f'{M}/{tag}_f.png').convert('RGB').resize((fw,fh)),(x+8,y+50))
    img.paste(Image.open(f'{M}/{tag}_s.png').convert('RGB').resize((sw,sh)),(x+fw+12,y+50))
    img.paste(Image.open(f'{M}/{tag}_b.png').convert('RGB').resize((sw,sh)),(x+fw+12,y+50+sh))
    col=(200,150,20) if r==0 else ((150,150,160) if r==1 else ((180,110,60) if r==2 else (60,60,75)))
    d.ellipse((x+12,y+10,x+58,y+56),fill=col); d.text((x+35-(8 if r<9 else 15),y+15),str(r+1),font=f(28),fill='white')
    d.text((x+70,y+14),name,font=f(28),fill=(20,20,30))
    d.text((x+12,y+fh+58),f'Score {sum(sc)}/50   ('+' '.join(map(str,sc))+')',font=f(22),fill=(20,120,60))
    words=why.split(); lines=['']
    for wd in words:
        if len(lines[-1])+len(wd)+1>40: lines.append(wd)
        else: lines[-1]=(lines[-1]+' '+wd).strip()
    for j,l in enumerate(lines[:3]): d.text((x+12,y+fh+90+j*24),l,font=f(19,False),fill=(50,50,60))
img.save(f'{out}/00_ranked_10_styles.jpg',quality=90); print(img.size)
for r,(tag,name,sc,why) in enumerate(R):
    ims=[Image.open(f'{M}/{tag}_{v}.png').convert('RGB') for v in 'fsb']
    c=Image.new('RGB',(640*3,1040+80),(238,239,243)); dd=ImageDraw.Draw(c)
    for i,im in enumerate(ims): c.paste(im,(i*640,80))
    dd.text((24,18),f'#{r+1}  {name}   -   front / side / back   -   score {sum(sc)}/50',font=f(40),fill=(20,20,30))
    c.save(f'{out}/{r+1:02d}_{name.lower().replace(" ","_")}.jpg',quality=90)
