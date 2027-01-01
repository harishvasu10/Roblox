for k in (83,22,23): G.pop(k)
G[10]['pre']='all'; G[12]['pre']='all'; G[18]['pre']='all'; G[26]['pre']='all'; G[28]['pre']='all'; G[42]['pre']='all'; G[64]['pre']='all'; G[73]['pre']=['Hero']; G[82]['pre']='all'
G[4]['anchor']=['Captain']; G[5]['anchor']=['Captain']
G[4]['rise']=150
G[10]['shift']=[-22,0,0]
G[12].update(shift='Bride',walk=18)
rod={'rd':('Hero','R'),'rdl':('Hero','R'),'rdt':('Hero','R')}
G[18].update(shift='Hero',carry={'sk':('Hero','Head')}); G[19].update(shift='Hero',carry={'sk':('Hero','Head')})
G[27]['carry']=dict(rod,hk=('Dad','Torso')); G[28]['carry']=dict(rod); G[30]['carry']=dict(rod,hk=('Dad','Torso')); G[29]['skip']=['ln']
G[30]['skip']=['ln']; G[27]['bulge']={'Hero':3.6}; G[29]['bulge']={'Hero':4}
G[36]['shift']='Mayor'; G[64]['up']=9; G[65]['shift']='M21'; G[67]['up']=14; G[70].update(dir=1,free=True)
for k in (71,72,73,74): G[k]['free']=True
G[85].update(N=22,carry=rod)
G[74]['shift']=[0,0,30]
G[36]['shift']=[-12.8,0,4]; G[67]['up']=22
G[70].pop('dir'); G[70].update(free='swap',far=-.7); G[71].update(replace=True); G[72]['free']='swap'; G[73].update(free='swap',leave=['M%d'%i for i in range(1,14)])
G[85]['carry']={'rd':('Hero','RA'),'rdt':('Hero','RA')}; G[85]['skip']=['rdl']
G[73]['side']={'M1':1,'M2':1,'M3':1,'M4':-1,'M5':1,'M6':1,'M7':-1,'M8':1,'M9':1}; G[74]['free']='swap'; G[65]['only']=95; G[74]['only']=108
G[73].pop('side',None)
G[12]['to']={'Groom':[1.7,0,1.2]}; G[12]['enter']={'Dad':([8,0,-9],16),'nd':([8,0,-9],16),'th':([8,0,-9],16)}; G[12]['pre']=['M11','M12','M13','M14','M15','nothing']
G[15].setdefault('to',{}).update(K3=[0,0,.35],K5=[0,0,-.35])
G[1055]={'bulge':{'Hero':4.2,'Dad':-1},'pose':16,'precarry':{'rd':('Hero','R'),'rdt':('Hero','R'),'hk':('Dad','Torso')},'far':.15}
G[1055]['precarry']={'rd':('Hero','L'),'rdt':('Hero','L'),'hk':('Dad','Torso')}
G[1055]['tilt']=62; G[1055]['bulge']['Hero']=4.8
G[1055]['late']={'rdl':14}

for k,n in {26:35,42:42,49:39,50:23,51:41,54:32,67:48,70:36,74:40,85:44}.items(): G[k].update(ez=1,N=n)
G[60]=dict(ez=1)
# 1 Jan 03:20 IST: new acts (Acts5.luau) that already run on from the shot before
for k in (26,60): G.pop(k,None)
G[25]={'ez':1,'N':38}; G[52]={'ez':1,'N':10}; G[27]=dict(ez=1,N=36,carry=dict(rod,hk=('Dad','Torso')),bulge={'Hero':3.0}); G[29]=dict(ez=1,N=12); G[1055]=dict(ez=1,N=30); G[85]=dict(ez=1,N=20)
G.pop(25,None); G[9]=dict(ez=1,N=14,enter={"Hero":([-15,0,0],12)}); G[10]=dict(ez=1,N=20,up=30)
G[10]['late']={k:8 for k in('Painter','wa','wb','we','li','br','sl','M2')}
G.pop(54,None) # inside the mouth -> deck = other place: clean cut (the glide flew through the chin)
