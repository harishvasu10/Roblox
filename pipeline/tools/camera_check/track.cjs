// Camera tracker. camTrack(A, B, W, H): two grey frames (Uint8Array, about 120 px wide) -> how the picture moved between them.
//   z = ln(zoom), r = roll in degrees, x,y = slide in frame widths/heights, q = share of patches that agree (low = cut, whip or chaos),
//   d = mean brightness change. Tested on synthetic warps: errors under 0.001 (zoom, slide) and 0.06 degrees (roll).
// Works in node and in a browser page, so SensBlox and our own renders are measured by the same code.
(function(G){
function half(a,W,H){const w=W>>1,h=H>>1,o=new Uint8Array(w*h);for(let y=0;y<h;y++)for(let x=0;x<w;x++){const i=2*y*W+2*x;o[y*w+x]=(a[i]+a[i+1]+a[i+W]+a[i+W+1])>>2}return o}
function zssd(a,b,W,H,ax,ay,bx,by,r){let sa=0,sb=0,n=0;for(let y=-r;y<=r;y++)for(let x=-r;x<=r;x++){sa+=a[(ay+y)*W+ax+x];sb+=b[(by+y)*W+bx+x];n++}
 const d=(sb-sa)/n;let s=0;for(let y=-r;y<=r;y++)for(let x=-r;x<=r;x++){const e=b[(by+y)*W+bx+x]-a[(ay+y)*W+ax+x]-d;s+=e*e}return s/n}
function vari(a,W,x0,y0,r){let gx=0,gy=0;for(let y=-r;y<=r;y++)for(let x=-r;x<=r;x++){const i=(y0+y)*W+x0+x;const p=a[i+1]-a[i-1],q=a[i+W]-a[i-W];gx+=p*p;gy+=q*q}const n=(2*r+1)**2;return Math.min(gx,gy)/n}
function track(A,B,W,H){const a2=half(A,W,H),b2=half(B,W,H),w=W>>1,h=H>>1,P=[];const R=3,S=12;
 for(let y=R+2;y<h-R-2;y+=5)for(let x=R+2;x<w-R-2;x+=5){if(vari(a2,w,x,y,R)<25)continue;let m=1e9,bx=0,by=0;
  for(let dy=-S;dy<=S;dy++)for(let dx=-S;dx<=S;dx++){const X=x+dx,Y=y+dy;if(X<R||Y<R||X>=w-R||Y>=h-R)continue;const s=zssd(a2,b2,w,h,x,y,X,Y,R)+0.02*(dx*dx+dy*dy);if(s<m){m=s;bx=dx;by=dy}}
  const X0=2*x,Y0=2*y,r=5;if(X0<r||Y0<r||X0>=W-r||Y0>=H-r)continue;let mm=1e9,cx=0,cy=0;const v=new Map();
  for(let dy=2*by-2;dy<=2*by+2;dy++)for(let dx=2*bx-2;dx<=2*bx+2;dx++){const X=X0+dx,Y=Y0+dy;if(X<r||Y<r||X>=W-r||Y>=H-r)continue;const s=zssd(A,B,W,H,X0,Y0,X,Y,r);v.set(dx+','+dy,s);if(s<mm){mm=s;cx=dx;cy=dy}}
  if(mm>220)continue;const sub=(l,c,q)=>l==null||q==null?0:Math.max(-.5,Math.min(.5,(l-q)/(2*(l+q-2*c)||1)));
  P.push([X0-W/2,Y0-H/2,cx+sub(v.get((cx-1)+','+cy),mm,v.get((cx+1)+','+cy)),cy+sub(v.get(cx+','+(cy-1)),mm,v.get(cx+','+(cy+1)))])}
 let rnd=12345;const R1=()=>(rnd=(rnd*1103515245+12345)&0x7fffffff)/0x7fffffff;
 const fit=I=>{let n=I.length,mx=0,my=0,mu=0,mv=0;for(const p of I){mx+=p[0];my+=p[1];mu+=p[0]+p[2];mv+=p[1]+p[3]}mx/=n;my/=n;mu/=n;mv/=n;let c=0,s=0,d=0;for(const p of I){const x=p[0]-mx,y=p[1]-my,u=p[0]+p[2]-mu,v=p[1]+p[3]-mv;c+=x*u+y*v;s+=x*v-y*u;d+=x*x+y*y}if(d<1)return null;c/=d;s/=d;return[c,s,mu-c*mx+s*my,mv-s*mx-c*my]};
 const res=(m,p)=>Math.hypot(m[0]*p[0]-m[1]*p[1]+m[2]-p[0]-p[2],m[1]*p[0]+m[0]*p[1]+m[3]-p[1]-p[3]);
 let best=[],D=0;for(let i=0;i<W*H;i+=3)D+=Math.abs(A[i]-B[i]);D/=W*H/3;
 if(P.length<8)return{n:P.length,q:0,d:D};
 for(let k=0;k<250;k++){const i=P[R1()*P.length|0],j=P[R1()*P.length|0];if(Math.hypot(i[0]-j[0],i[1]-j[1])<25)continue;const m=fit([i,j]);if(!m)continue;const I=P.filter(p=>res(m,p)<1.3);if(I.length>best.length)best=I}
 let m=best.length>4?fit(best):null;if(!m)return{n:P.length,q:0,d:D};best=P.filter(p=>res(m,p)<1.3);m=fit(best);
 let e=P.map(p=>res(m,p)).sort((x,y)=>x-y);
 return{n:P.length,q:best.length/P.length,d:D,z:Math.log(Math.hypot(m[0],m[1])),r:Math.atan2(m[1],m[0])*180/Math.PI,x:m[2]/W,y:m[3]/H,e:e[e.length*0.7|0]}}
G.camTrack=track;if(typeof module!=='undefined')module.exports=track;})(typeof window!=='undefined'?window:globalThis);
