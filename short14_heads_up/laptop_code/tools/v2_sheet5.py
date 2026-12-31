import glob,sys
from PIL import Image,ImageDraw
sys.path.append(r"C:\Python313\Lib\site-packages")
R=r"SHORT14_FOLDER\look"+"\\"
L=sorted(glob.glob(R+"fix5\\*.jpg"))
for k in range(0,len(L),20):
    S=Image.new("RGB",(10*216,2*384))
    for i,p in enumerate(L[k:k+20]):
        im=Image.open(p).resize((216,384)); ImageDraw.Draw(im).text((4,4),p[-8:-4],fill=(255,0,0)); S.paste(im,(i%10*216,i//10*384))
    S.save(R+f"fix5_{k//20}.jpg",quality=88)
print(len(L))

