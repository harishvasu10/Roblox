# after rodface.py, before linefix.py: things must not appear or vanish while the camera goes on without a cut; rope always in its ring; socks on the rope
import json,copy,numpy as np
P='/tmp/f17/all.txt'; Q=[json.loads(l) for l in open(P)]; V=lambda x:np.array(x,float); A={q['f']:q for q in Q}; R3=lambda v:[round(float(x),3) for x in v]
C={c['n']:c for c in json.load(open('/mnt/project-files/short20/studio_brief/hook_full_clips.json'))}; s=lambda n:C[n]['startFrame']; e=lambda n:C[n]['endFrame']
def fill(src,a,b,mesh=(),rope=()):
    for f in range(a,b):
        for kind,ks in(('mesh',mesh),('rope',rope)):
            for k in ks:
                if k in A[src][kind] and k not in A[f][kind]: A[f][kind][k]=copy.deepcopy(A[src][kind][k])
fill(s(9),s(6),s(9),['hw'])
for f in range(s(6),s(9)): print('an',f,A[f]['mesh'].get('an',[0,[0]])[1][:3]) if f%6==0 else 0
for f in range(s(9),s(9)+10): # the anchor comes up from behind the rail (it fell overboard in 7)
    m=A[f]['mesh'].get('an')
    if m: k=(f-s(9))/10; k=k*k*(3-2*k); m[1][1]=round(m[1][1]-14*(1-k),3)
# clip 72: the boy runs past the rope at a step's distance, not through it
for f in range(s(72),s(73)):
    b=A[f]['act']['Hero']; i=f-s(72); k=min(max((i-1)/11,0),1); k=k*k*(3-2*k); d=min(max((i-14)/6,0),1); d=d*d*(3-2*d); m=-1.7*k*(1-d)
    for p in b['F'].values(): p[0]=round(p[0]+m,3)
    for h in 'RL':
        for j in(0,1,2): b[h][j][0]=round(b[h][j][0]+m,3)
# clip 115: clouds cover the WHOLE wound before the skin changes, then they melt away
S0,E0=s(115),s(116); SW=S0+19; Cq=A[SW]['cam']; Mq=V(Cq['cf']); Rq=Mq[3:].reshape(3,3); tq=np.tan(np.radians(Cq['fov']/2)); D0=np.linalg.norm(V(Cq['C'])-V(Cq['P']))-14
ok=copy.deepcopy(A[E0-1]['mesh']['g_s'][0]); bad=A[S0]['mesh']['g_s'][0]; GR=[(x+(.07 if j%2 else -.03),y) for j,y in enumerate((.235,.32,.41,.48,.55,.62,.69)) for x in(.28,.66)]+[(.03,.35),(.03,.46),(.03,.56),(.5,.215),(.42,.43)]
for f in range(S0,E0):
    A[f]['mesh']['g_s'][0]=ok if f>=SW else bad; L=[]
    for i,(x,y) in enumerate(GR):
        o=(i*5)%14; w=min(max((f-S0-1-o*.55)/9,0),1); w=w*w*(3-2*w); m=min(max((f-SW-1-o*.35)/9,0),1); m=m*m*(3-2*m)
        d=D0-i*.7; ox=(x-.5)*2*tq*.5625*(1+.5*(1-w)+.25*m); oy=(.5-y)*2*tq; p=Mq[:3]+Rq@V([ox*d,oy*d,-d]); L.append([round(float(v),3) for v in p]+[round(8+42*w+6*m,3),i%6,round(w*(1-m),3)])
    A[f]['cloud'][1]['add']=L
# clips 92, 93: the pulling rope lies on the deck between the two rows, it is lifted while the camera shows the mayor
G=V([[-7,26,168],[-7,6,176],[-7,.45,181],[-7,.45,216.6],[-6.6,.45,221.6]])
for f in range(s(92),s(94)):
    r=A[f]['rope']['pl']; k=min(max((f-(s(94)-16))/16,0),1); k=k*k*(3-2*k); r[0]=[R3(p) for p in G*(1-k)+V(r[0])*k]
for f in range(s(9),s(9)+8): # the wind lifts the sandwiches out of the basket (they were in the air at once)
    k=(f-s(9))/8; k=k*k*(3-2*k)
    for i in range(1,6):
        m=A[f]['mesh'].get(f'sw{i}')
        if m: m[1][:3]=R3(V([-5.7,.7,21.6])*(1-k)+V(m[1][:3])*k); m[2]=round((m[2] if len(m)>2 else 1)*(.25+.75*k),3)
fill(s(33),s(30),s(33),['tk'])
fill(s(74),s(72),s(74),['hw'],['sock','sockb','tail'])
for f in range(s(80),e(80)): # clean cut: a ring at the picture's side without its rope looked wrong, a rope hid his face
    A[f]['mesh'].pop('hw',None); [A[f]['rope'].pop(k,None) for k in('sock','sockb','tail')]
fill(s(37),s(28),e(29),['hw'],['sock','sockb','tail'])
for f in range(s(28),e(29)): # seen from the front: the rope leaves the picture on the ring's side, not across the mayor
    for k in('sock','sockb'):
        for p in A[f]['rope'][k][0]: p[0]=round(-p[0],3)
fill(s(19)-1,s(19),s(19)+9,['ba','bb','dw','mhMayor']+['lf%d'%i for i in range(1,24)],['wl%d'%i for i in range(1,11)])
for f in range(s(19),s(19)+5): A[f]['act'].pop('Painter',None)
# clip 81: he already holds the rod; no old line
h0=V(A[s(82)]['act']['Hero']['L'][2])
for f in range(s(81),s(82)):
    d=V(A[f]['act']['Hero']['L'][2])-h0; A[f]['rope'].pop('ln',None); fill(s(82),f,f+1,['rd','tk'],['rdt','rdl'])
    m=A[f]['mesh']['rd'][1]; m[:3]=R3(V(m[:3])+d); t=A[f]['rope']['rdt'][0]; t[:]=[R3(V(p)+d) for p in t]; l=A[f]['rope']['rdl'][0]; l[0]=list(t[-1])
# socks sit on the rope at the same place of the rope (glides had moved the rope, not the socks)
def pins(ref,a,b,ks):
    o={}; p=V(A[ref]['rope']['sock'][0])
    for k in ks:
        if k not in A[ref]['mesh']: continue
        x=V(A[ref]['mesh'][k][1][:3]); best=min((np.linalg.norm(p[i]*(1-t)+p[i+1]*t-V([0,.5,0])-x),i,t) for i in range(len(p)-1) for t in np.linspace(0,1,41)); o[k]=(best[1]+best[2])/(len(p)-1)
    for f in range(a,b):
        q=A[f]
        if 'sock' not in q['rope']: continue
        p=V(q['rope']['sock'][0]); n=len(p)-1
        for k,u in o.items():
            i=min(int(u*n),n-1); t=u*n-i; x=p[i]*(1-t)+p[i+1]*t-V([0,.5,0])
            z=q['mesh'].setdefault(k,copy.deepcopy(A[ref]['mesh'][k])); z[1][:3]=R3(x)
K=['sk%d'%i for i in range(1,10)]
pins(s(75)+20,s(72),s(75)+20,K); pins(s(105)+20,s(103),e(108),K)
open(P,'w').write('\n'.join(json.dumps(q,separators=(',',':')) for q in Q)+'\n'); print('popfix ok')
