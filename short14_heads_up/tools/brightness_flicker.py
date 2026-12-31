# single pictures brighter/darker than both neighbours; python3 lum.py film.mp4 (432x768)
import sys,subprocess,numpy as np
r=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-vf','scale=54:96:flags=area','-f','rawvideo','-pix_fmt','gray','-'],stdout=subprocess.PIPE).stdout,np.uint8).reshape(-1,96,54).astype(float)
r=np.delete(r,slice(60,70),1)
m=r.reshape(len(r),-1)
d1=np.median(m[1:-1]-m[:-2],1);d2=np.median(m[1:-1]-m[2:],1)
e=np.where((np.sign(d1)==np.sign(d2)),np.minimum(abs(d1),abs(d2)),0)
b=[i+1 for i in np.where(e>=1.0)[0]]
g=[];
for i in b:
    if g and i-g[-1][1]<=6:g[-1][1]=i;g[-1][2]+=1
    else:g.append([i,i,1])
print("pictures:",b)
print(len(r),len(b));[print(f'{a}-{z} n={n} t={a/30:.2f} max={e[a-1:z].max():.1f}') for a,z,n in g]
