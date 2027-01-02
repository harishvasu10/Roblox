import json,sys,numpy as np; sys.path.insert(0,'/tmp/rm'); import rooms15 as R,base64
for n in R.ROOMS:
    out=[]
    for (tag,mat,col),(P,N,F) in R.make(n).items():
        F=np.asarray(F)[:,::1]; out.append(dict(tag=tag,mat=mat,col=[int(c) for c in col],P=base64.b64encode(np.asarray(P,'<f4').tobytes()).decode(),N=base64.b64encode(np.asarray(N,'<f4').tobytes()).decode(),F=base64.b64encode(np.asarray(F,'<u4').tobytes()).decode()))
    json.dump(dict(g=out,L=R.LIGHTS.get(n,[])),open(f'/tmp/pv/room_{n}.json','w'))
ALL={}

import props15 as Q
for n in Q.P_:
    out=[]
    for (tag,mat,col),(P,N,F) in Q.make(n).items(): out.append(dict(tag=tag,mat=mat,col=[int(c) for c in col],P=base64.b64encode(np.asarray(P,'<f4').tobytes()).decode(),N=base64.b64encode(np.asarray(N,'<f4').tobytes()).decode(),F=base64.b64encode(np.asarray(F,'<u4').tobytes()).decode()))
    ALL[n]=dict(g=out,L=[])
json.dump(ALL,open('/tmp/pv/room_props.json','w'))
