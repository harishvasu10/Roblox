from PIL import Image
B="HOME_FOLDER/AppData/Local/Roblox/Versions/version-f5b76192db064e09/content/bubbleboy/"
S=Image.new("RGB",(1500,330),(150,100,70)); x=0
for n in ("aw_face_angry","aw_face_ms_furious","aw_face_ms_yell","aw_face_strain","face_yell"):
    im=Image.open(B+n+".png").convert("RGBA"); print(n,im.size); im=im.resize((290,290)); S.paste(im,(x,20),im); x+=300
S.save("SHORT14_FOLDER/look/w5.jpg")
