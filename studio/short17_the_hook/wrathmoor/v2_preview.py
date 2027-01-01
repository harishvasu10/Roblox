# python3 preview.py MESHDIR HEAD OUT.jpg  -> cloud preview (three.js), camera like the approved picture
import numpy as np,json,sys,subprocess,os,glob
M,HD,OUT=sys.argv[1:4]; CAM=sys.argv[4] if len(sys.argv)>4 else '0,.1,9.5,0,-.35,0,38,1280,720'; BG=sys.argv[5] if len(sys.argv)>5 else 'ffffff'
W='/tmp/wm/'; KIND=HD[:4]=='kind'
BODY=[(0,(150,140,176)),(.3,(196,188,214)),(.7,(236,232,244)),(1,(252,250,255))] if KIND else [(0,(38,20,48)),(.3,(74,48,84)),(.7,(112,82,122)),(1,(142,112,150))]
GLOW=[(0,(236,170,70)),(.5,(255,204,104)),(1,(255,236,180))] if KIND else [(0,(150,16,110)),(.45,(236,36,140)),(.66,(255,84,120)),(.85,(255,150,100)),(1,(255,205,140))]
def ramp(x,K): x=np.clip(x,0,1); k=np.array([a for a,_ in K]); c=np.array([b for _,b in K],float)/255; return np.stack([np.interp(x,k,c[:,i]) for i in range(3)],1)
def lin(c): return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
o=[];buf=b''
def put(name,p,n,t,col,em):
    global buf
    o.append(dict(name=name,nv=len(p),nt=len(t),o=len(buf),em=em)); buf+=p.astype('f4').tobytes()+n.astype('f4').tobytes()+lin(col).astype('f4').tobytes()+t.astype('u4').tobytes()
for f in sorted(glob.glob(M+'/*.npz')):
    k=os.path.basename(f)[:-4]
    if k[:4] in('head','kind') and k!=HD: continue
    z=np.load(f); h,c=z['h'],z['c'][:,None]
    col=ramp(h,BODY); hot=ramp(z['c'],GLOW); a=np.clip((c-.1)/.7,0,1); col=col*(1-a)+hot*a
    ic=ramp(.25+.35*z['ih']+.5*z['iv'],GLOW)
    if k[:4] in('head','kind'):
        q=z['ip']; w=np.clip((.70-q[:,2])*3,0,1)[:,None]*(np.abs(q[:,0])<.72)[:,None]*(z['i_n'][:,2:3]>-.2); deep=ramp(z['iv'],[(0,(58,4,30)),(.6,(120,12,56)),(1,(232,60,110))])*(.35+.65*np.clip((q[:,2]+.2)*1.6,0,1))[:,None]; ic=ic*(1-w)+deep*w
    side=(1,) if k[:4] in('head','kind') or k=='torso' else (1,-1)
    for s in side:
        q=np.array([s,1,1]); T=z['t'] if s>0 else z['t'][:,::-1]; TI=z['it'] if s>0 else z['it'][:,::-1]
        put(k,z['p']*q,z['n']*q,T,col,0); put(k+'i',z['ip']*q,z['i_n']*q,TI,ic,1)
import giantface
for nm,p,n,t,w in giantface.parts(int(HD[4:])/5,int(KIND)):
    if nm=='eye': c=ramp(w,[(0,(255,150,60)),(.6,(255,226,150)),(1,(255,250,225))])
    elif nm=='pupil': c=np.tile([.2,.13,.27],(len(p),1))
    else: c=ramp(w,[(0,(214,104,48)),(.35,(240,158,84)),(1,(255,226,170))])
    put(nm,p,n,t,c,1 if nm in('eye','pupil') else 0)
open(W+'g.bin','wb').write(buf); json.dump(dict(o=o,cam=[float(x) for x in CAM.split(',')],bg=BG),open(W+'g.json','w'))
subprocess.run(['node',os.path.dirname(os.path.abspath(__file__))+'/../shot.mjs',OUT],check=True,cwd=W)
