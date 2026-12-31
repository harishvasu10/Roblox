from PIL import Image
import os
D="SHORT14_FOLDER/lullaby_pictures/"
N="front face side lean_down back_wind reach box".split()
s=Image.new("RGB",(540*4,1920),(18,20,28))
for i,n in enumerate(N): s.paste(Image.open(D+n+".jpg").resize((540,960)),(i%4*540,i//4*960))
s.save(D+"lullaby_sheet.jpg",quality=88)
for n in N+["lullaby_sheet"]: print(n,os.path.getsize(D+n+".jpg"))
