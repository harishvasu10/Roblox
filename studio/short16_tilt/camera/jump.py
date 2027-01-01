import cv2,numpy as np,sys
# joint test: optical-flow shift per picture; prints places where the shift jumps against both neighbours
import subprocess
W,H=108,192
raw=subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-vf',f'scale={W}:{H}','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
a=np.frombuffer(raw,np.uint8).reshape(-1,H,W).astype(np.float32)
d=np.abs(a[1:]-a[:-1]).mean((1,2)); 
for i in range(3,len(d)-3):
    m=max(np.median(d[i-3:i]),np.median(d[i+1:i+4]),1.5)
    if d[i]>2.2*m and d[i]>6: print(i+1,round(d[i],1),round(m,1))
