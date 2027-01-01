# the cloud field: places that never change; the player moves them: z = ((z0 - d + 1300) mod 2600) - 1000, d = travelled studs. Every cloud is a flat picture that looks to the camera.
import json,numpy as np; r=np.random.default_rng(31); L=[]
for k in range(210):   # sea far below
    L.append([round(r.uniform(-1500,1500)),round(-250+r.uniform(-45,45)),round((k*12.38+r.uniform(-40,40))%2600),round(r.uniform(380,640)),int(r.integers(6)),int(r.integers(2))])
for k in range(40):  # single clouds beside the ship, never on it
    s=1 if k%2 else -1; L.append([round(s*r.uniform(330,1000)),round(r.uniform(-120,150)),round((k*65+r.uniform(-60,60))%2600),round(r.uniform(150,330)),int(r.integers(6)),int(r.integers(2))])
json.dump(L,open('clouds.json','w')); print(len(L))
