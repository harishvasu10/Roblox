# flow.py: how fast the picture moves (% of picture width per second) for a camera path v[f]=(x,y,z,yaw,pitch,fov,roll)
import numpy as np
def axes(v):
    y,p=np.radians(v[3]),np.radians(v[4]); F=np.array([np.sin(y)*np.cos(p),np.sin(p),np.cos(y)*np.cos(p)]); R=np.cross(F,[0,1,0]); R/=np.linalg.norm(R); return F,R,np.cross(R,F)
def flow(a,b,dep):
    F,R,U=axes(a); F2,R2,U2=axes(b); t=np.tan(np.radians(a[5])/2); t2=np.tan(np.radians(b[5])/2); m=[]
    for sx in(-.5,0,.5):
        for sy in(-.5,0,.5):
            P=a[:3]+dep*(F+R*sx*t*9/16+U*sy*t)
            d=P-b[:3]; z=d@F2
            if z<=.5: m.append(9.);continue
            m.append(np.hypot(d@R2/z/(t2*9/16)-sx,(d@U2/z/t2-sy)*16/9)/2)
    return float(np.median(m))*3000
