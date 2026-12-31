import numpy as np,json
a=np.load('v2.npy');S=json.load(open('/mnt/project-files/short16/studio_brief/egg_hunt_camera_frames.json'))
V=np.c_[a[:,1],a[:,2],a[:,3]*.8,a[:,4]*1.5]
res=[]
for s in S:
    i,j=s['startFrame']+1,s['endFrame']
    v=V[i:j+1];q=a[i:j+1,5]
    if len(v)<6:continue
    v=np.where(q[:,None]<.25,np.nan,v)
    sp=np.sqrt(np.nansum(v**2,1));bad=np.isnan(v[:,0])
    # jump: change of motion vector picture to picture vs local
    dv=np.linalg.norm(np.diff(v,axis=0),axis=1);dv=np.nan_to_num(dv)
    # rough: energy of 2nd diff rel to speed
    k=int(np.argmax(dv));res.append((dv.max(),s['n'],s['clips'],s['move'],i+k,sp.max(),np.nanmedian(sp),int(bad.sum()),np.mean(dv)))
    
print('maxjump shot clips move frame t peak med lost meanjump')
for r in sorted(res,reverse=True)[:34]:print(f"{r[0]:5.2f} {r[1]:3d} {r[2]} {r[3]:18s} {r[4]:5d} {r[4]/30:6.2f} {r[5]:5.2f} {r[6]:5.2f} {r[7]:3d} {r[8]:.2f}")
print(np.percentile([r[0] for r in res],[25,50,75,90]))
print('lost',[(r[1],r[2],r[7]) for r in res if r[7]>2])
