from geo import *
import geo
from PIL import Image, ImageDraw, ImageFont, ImageFilter
PAL={}
for n,c in dict(brass=(168,124,58),brassd=(112,80,38),iron=(38,40,46),black=(24,24,28),cream=(226,216,194),white=(232,230,224),grey=(136,140,146),greyd=(84,88,96),navy=(36,48,88),blue=(58,98,158),bluel=(122,164,206),teal=(44,112,116),green=(76,124,74),greenl=(132,172,108),greend=(44,82,52),red=(176,48,44),redd=(120,34,34),orange=(214,122,50),yellow=(232,188,72),pink=(214,146,150),plum=(104,64,104),wood=(142,96,58),woodd=(94,62,40),woodl=(188,142,94),paper=(232,226,210),glass=(150,176,198),rope=(156,120,72),stone=(168,162,150),stoned=(126,120,110),bark=(92,70,52),bagA=(44,86,142),bagAl=(98,140,186),bagB=(86,126,70),bagBl=(150,180,116),lining=(214,184,132),pillow=(230,228,220),sheet=(196,206,220),blanket=(62,84,128),blanketl=(96,122,168),cake=(240,226,204),choc=(92,56,38),gift=(150,58,66),giftl=(196,96,92),ribbon=(232,196,104),ball1=(188,92,80),ball2=(206,168,90),ball3=(96,136,150),ball4=(150,166,120),sofa=(108,84,70),sofal=(134,108,90),rubber=(72,74,80),steel=(150,156,164),chainc=(120,124,130),mothb=(196,180,150),saturn=(220,176,112),ring=(180,140,96),mars=(192,92,62),earth=(74,124,160),moon=(206,204,196),rockr=(196,60,54),cloth=(212,204,188),flame=(255,206,110),brick=(150,84,66),leafd=(52,84,46)).items(): PAL[n]=(len(PAL),c)
S=16
def sw(n): k=PAL[n][0]; return ((k%S+.5)/S,1-(k//S+.5)/S)
TEX='/tmp/pv/tex/'
def save_pal():
    rng=np.random.default_rng(7); A=np.zeros((512,512,3))
    for n,(k,c) in PAL.items(): A[k//S*32:k//S*32+32,k%S*32:k%S*32+32]=c
    A*=1+.03*rng.standard_normal((512,512,1)); Image.fromarray(np.clip(A,0,255).astype('u1')).save(TEX+'sr_pal_c.png')
G={}
def g(n,tex='sr_pal'):
    if n not in G: G[n]=(Mesh(),tex)
    return G[n][0]
def b(M,x,y,z,w,h,d,c,bev=.04,m=None): box(M,(w,h,d),(m if m is not None else T())@T(x,y,z),sw=sw(c),bev=bev)
def wd(M,x,y,z,w,h,d,grain=0,bev=.05,m=None,off=(0,0)): box(M,(w,h,d),(m if m is not None else T())@T(x,y,z),1/6,bev,grain=grain,uvoff=(x*.17+off[0],y*.13+z*.11+off[1]))
def wh(M,x,y,z,w,h,d,grain=0,bev=.05,m=None): box(M,(w,h,d),(m if m is not None else T())@T(x,y,z),.125,bev,grain=grain,uvoff=(x*.17,y*.13+z*.11))
def pipe(M,a,c,r,s,seg=8,n=2): tube(M,[np.array(a,float)+(np.array(c,float)-np.array(a,float))*k/n for k in range(n+1)],r,seg,None,(1,1),sw(s))
def L_(M,pr,seg,m,c): lathe(M,pr,seg,m,sw=sw(c))
def ball(M,x,y,z,r,c,seg=16,sy=1,m=None): L_(M,[(r*sin(t),-r*sy*cos(t)) for t in np.linspace(0,pi,9)],seg,(m if m is not None else T())@T(x,y,z),c)
def quad(M,P,n,uv): 
    P=[np.array(p,float) for p in P]; n=np.array(n,float); I=[(0,1,2),(0,2,3)]
    if np.dot(np.cross(P[1]-P[0],P[2]-P[0]),n)<0: I=[t[::-1] for t in I]
    M.add(P,[n]*4,uv,I)
def torus(M,R,r,m,c,seg=28,s2=8): 
    pts=[(R*cos(t),R*sin(t),0) for t in np.linspace(0,2*pi,seg+1)]; tube(M,pts,r,s2,m,(1,1),sw(c))
def write(pref,js):
    save_pal(); tot=0
    for n,(M,tex) in list(G.items()): k=M.p and save(n,M,tex); tot+=k; (k>18000) and print('BIG',n,k)
    out=geo.OUT; json.dump({n:(v[0].tolist(),v[1].tolist(),v[2]) for n,v in out.items()},open(js,'w')); print(len(G),'meshes',tot,'tris')
def luau(jss,dst):
    L=['-- written by rooms.py / outside.py. {size, centre, surface, file}','local V = Vector3.new','return {']
    for j in jss:
        for n,(s,c,t) in json.load(open(j)).items(): L.append(f'\t{n} = {{V({s[0]:.4f},{s[1]:.4f},{s[2]:.4f}), V({c[0]:.4f},{c[1]:.4f},{c[2]:.4f}), "{t}", "{n}"}},')
    open(dst,'w').write('\n'.join(L+['}'])+'\n')
