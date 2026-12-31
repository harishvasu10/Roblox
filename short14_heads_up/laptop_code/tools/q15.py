from PIL import Image, ImageDraw, ImageChops, ImageStat
R="SHORT14_FOLDER/film/"
L=[215,100,300,690,1560,1790,2930,3620,3990,3345,4230,4310,4380,4700,4850]
S=Image.new("RGB",(8*232,4*412))
for i,f in enumerate(L):
    a,b=[Image.open(R+f"{d}/{f:05d}.jpg").convert("RGB").resize((540,960),Image.LANCZOS) for d in ("review","h4")]
    e=ImageStat.Stat(ImageChops.difference(a,b).convert("L")).mean[0]; print(f,round(e,2))
    r=(i//8)*2
    for k,im in enumerate((a,b)):
        q=im.resize((232,412)); ImageDraw.Draw(q).text((4,4),("film " if k==0 else "now ")+str(f),fill="yellow"); S.paste(q,((i%8)*232,(r+k)*412))
S.save(R+"../look/h18.jpg",quality=92)
