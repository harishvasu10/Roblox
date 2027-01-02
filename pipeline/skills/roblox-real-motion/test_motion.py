import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from motion import *; from check_motion import check
ok=lambda n,c,x='':print('OK  ' if c else 'FAIL',n,x)
# 1 compare to measured cliff jump (feet, picture units, H .0975)
y=np.array([.4984,.5188,.5375,.5594,.5797,np.nan,.6203,.6453,.6672,.6906,.7141,.7391,.7641,.7906,.8187,.8484,.8766,.9094,.9406,.9672]);H=.0975
t=np.arange(20)/30;m=~np.isnan(y);d=(y-y[0])/H
best=min(((np.nanmax(abs(v*t+.5*G*t*t-d)),v) for v in np.arange(4,8,.02)));ok('our gravity follows his cliff jump',best[0]<.05,'max gap %.3f H, start speed %.2f'%best)
p,a,h=throw((0,1,0),(1.5,.3,0),3);print(h);ok('first landing time',abs(h[0][0]/30-((.3+(.09+13)**.5)/6.5))<.05,h[0][0]/30)
ok('never under floor',p[:,1].min()>=0);ok('rests',np.allclose(p[-1],p[-2]));ok('bounces get lower',all(h[i][1]>h[i+1][1] for i in range(len(h)-1)))
c=[b for b in check(p[:,1]*5.6) ];print('throw faults',c)
bad=np.r_[np.linspace(5,2,20),np.full(10,2)];ok('checker finds straight-line fall and dead stop',any('dead' in x[1] for x in check(bad)) and any('pulled' in x[1] for x in check(bad)))
ok('checker finds floor fault',any('inside' in x[1] for x in check([1,.5,-.3])))
s,k=sink(1,6);ok('stone sinks',s[-1]<-2,s[-1]);ok('no speed jump',abs(np.diff(s,2)).max()*900<60);w,k2=sink(1,8,density=.5);ok('wood floats and calms',abs(w[-30:]).max()<.2,(w[-30:].min(),w[-30:].max()))
f=follow(np.r_[np.zeros(5),np.full(60,30.)]);ok('hair late and over',f[6]<15 and f.max()>33 and abs(f[-1]-30)<1,(f[6],f.max(),f[-1]))
tt=T(1.5);k=key(tt,0,1,.3,.3);ok('key ends right',abs(k[-1]-1)<.01 and k.max()<1.1,(k.min(),k.max()))
st=stomp(tt,.1);ok('stomp',st.min()>=0 and st[-1]==0,st.max());ok('blink',blink(.13,0)==0)
fl=flutter(20,4,1);ok('petals land, not under',fl[:,:,1].min()>=0,fl.shape)
