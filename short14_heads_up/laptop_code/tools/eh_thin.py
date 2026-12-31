from PIL import Image, ImageDraw
R="SHORT14_FOLDER/"
L=[("hero",130,(300,420,860,1220)),("hero2",172,(300,380,900,1180)),("miss",300,(0,520,560,1260)),("girl",490,(250,480,850,1220)),("ruby",800,(300,340,980,1240)),("twins",850,(0,440,1080,1130)),("ruby3",935,(300,560,860,1180)),("eyes",340,(80,360,1040,640)),("teeth",1006,(300,480,1000,1120))]
for k in range(0,9,3):
    S=Image.new("RGB",(5*380,3*520)); d=ImageDraw.Draw(S)
    for r,(n,f,b) in enumerate(L[k:k+3]):
        for j in range(5):
            im=Image.open(R+f"film/sample/{f+j:05d}.jpg").crop(b); im.thumbnail((376,516),Image.LANCZOS); S.paste(im,(j*380,r*520)); d.text((j*380+4,r*520+4),f"{n} {f+j}",fill=(255,255,0))
    S.save(R+f"look/thin_{k//3+1}.jpg",quality=92)