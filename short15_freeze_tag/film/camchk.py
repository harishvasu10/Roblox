import json,math
o=[x for x in json.load(open('full.json')) if x['tag'].isdigit()]
import re
cl=[tuple(map(int,m)) for m in re.findall(r'\{(\d+), (\d+)\}',open('Data15.luau').read().split('clip = ')[1])]
def proj(c,p):
    q=c['cf'];d=[p[i]-q[i] for i in range(3)];R=q[3:12]
    x=sum(d[i]*R[i*3] for i in range(3));y=sum(d[i]*R[i*3+1] for i in range(3));z=-sum(d[i]*R[i*3+2] for i in range(3))
    h=2*z*math.tan(math.radians(c['fov']/2)); return x/h,y/h,z
rows=[]
for n,(a,b) in enumerate(cl[:143],1):
    s,e=o[a]['cam'],o[b-1]['cam'];P=s['P']
    # three static points round the target: total picture motion in % of height
    pts=[[P[0]+dx,P[1]+dy,P[2]+dz] for dx,dy,dz in((0,0,0),(4,0,0),(-4,0,0),(0,3,0),(0,0,8))]
    m=0
    for p in pts:
        u,v,z=proj(s,p);u2,v2,z2=proj(e,p); m+=math.hypot(u2-u,v2-v)
    m=100*m/5; sec=(b-a)/30
    rows.append((round(m/sec,1),n,o[a]['shot'],round(sec,2),round(m,1),round(proj(s,P)[2]/max(.1,proj(e,P)[2]),2)))
rows.sort(); v=[r[0] for r in rows]; print('median %/s',v[len(v)//2]); print('slowest (%/s, clip, shot, sec, total %, zoom)'); print(*rows[:45],sep='\n')
