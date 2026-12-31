import cv2,numpy as np
im=cv2.imread('/mnt/project-files/short17/thumbs/src/1.png'); H,W=im.shape[:2]; k=W/900
f=im.astype(np.float32)/255; hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV); h,s,v=hsv[...,0],hsv[...,1],hsv[...,2]
def poly(p):
    m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[(np.array(p)*k).astype(np.int32)],255); return m>0
# our boy (hair, face, jacket) stays untouched
boy=poly([(140,1100),(150,1040),(185,1005),(240,975),(300,945),(390,935),(450,970),(500,1025),(515,1050),(505,1095),(480,1095),(480,1125),(560,1130),(585,1143),(640,1143),(700,1165),(800,1210),(900,1260),(900,1594),(0,1594),(0,1250),(60,1205),(190,1205),(150,1160)])
lab=cv2.cvtColor(f,cv2.COLOR_BGR2LAB); L,a,b=lab[...,0],lab[...,1],lab[...,2]
wall=((h>36)&(h<56)&(s>.6)&(v>.6))|poly([(0,1020),(75,1020),(85,1400),(0,1400)])|poly([(805,1025),(900,1025),(900,1400),(805,1400)])
face=poly([(205,640),(330,615),(505,615),(535,720),(500,790),(400,830),(280,835),(215,780)])
desk=poly([(40,250),(545,250),(700,390),(715,520),(590,520),(625,640),(600,760),(560,800),(545,870),(520,920),(370,930),(200,910),(150,760),(130,650),(90,640),(40,560),(75,500),(40,350)])&~face
bb=cv2.GaussianBlur(b,(0,0),5*k/1.7); ab=cv2.GaussianBlur(a,(0,0),5*k/1.7)
near=poly([(560,470),(900,470),(900,720),(620,700),(600,580)])|poly([(215,850),(370,850),(370,960),(215,960)])|poly([(535,740),(640,680),(640,900),(530,900)])|poly([(40,630),(150,630),(165,790),(40,790)])
desk=desk&~(near&(bb<11)&(ab>5))
chair=poly([(480,1090),(535,1090),(560,1130),(480,1130)])|poly([(640,1112),(690,1112),(690,1170),(640,1150)])
chair=chair&(b>16)
arms=~desk&~face
teal=(h>140)&(h<200)&(s>.35)&poly([(0,1100),(900,1100),(900,1594),(0,1594)])
teal=cv2.dilate(teal.astype(np.uint8),np.ones((7,7)))>0
cre=~wall&~boy&~chair&~teal
cre=cre|(poly([(50,1060),(150,1060),(200,960),(290,930),(290,960),(150,1090),(170,1205),(50,1215)])&(ab>7)&(bb<9)&~teal&(L>12))
# skin: everything of the arms, and the purple parts of the face
eye=face&(h>50)&(h<100)&(s>.45)
teeth=face&(h>8)&(h<50)&(s>.35)&~((h<20)&(v<.35))
nail=poly([(541,1085),(548,1050),(560,1012),(580,993),(610,990),(640,996),(655,1012),(658,1040),(652,1090),(640,1118),(590,1108)])
skin=cre&(arms|(face&~eye&~teeth))&~nail
wood=cre&desk
g=lambda m,r=2.2:cv2.GaussianBlur(m.astype(np.float32),(0,0),r)[...,None]
def mk(L2,a2,b2): return np.clip(cv2.cvtColor(np.dstack([np.clip(L2,0,100),a2,b2]).astype(np.float32),cv2.COLOR_LAB2BGR),0,1)
# skin -> glowing violet, keep the relief
Ls=100*np.power(np.clip(L/100,0,1),.68)*1.04
t=np.clip(Ls/60,0,1.15)
sk=mk(Ls, 56*t+(a-15)*.8, -54*t+(b+3)*.75)
# desk -> bright red, wood parts a warm orange
hw=hsv.copy(); red=(h<14)|(h>345)
hw[...,1]=np.clip(s*1.22,0,1); hw[...,2]=np.clip(np.power(v,.68)*1.1,0,1); hw[...,0]=np.where(red,np.where(h>180,h,h*.6),h)
hw[...,1]=np.where(s<.25,s,hw[...,1]); wd=cv2.cvtColor(hw,cv2.COLOR_HSV2BGR)
he=hsv.copy(); he[...,0]=np.clip(h+12,0,100); he[...,1]=np.clip(s*1.15,0,1); he[...,2]=np.clip(v**.55*1.08,0,1); ey=cv2.cvtColor(he,cv2.COLOR_HSV2BGR)
ht=hsv.copy(); ht[...,1]=np.clip(s*1.1,0,1); ht[...,2]=np.clip(v**.7*1.1,0,1); te=cv2.cvtColor(ht,cv2.COLOR_HSV2BGR)
o=f
for m,c in((wood,wd),(skin,sk),(teeth,te),(eye,ey)): w=g(cv2.erode((m&cre).astype(np.uint8),np.ones((3,3)))>0,1.8); o=o*(1-w)+c*w
cv2.imwrite('/tmp/th/1v.png',(np.clip(o,0,1)*255+.5).astype(np.uint8))
