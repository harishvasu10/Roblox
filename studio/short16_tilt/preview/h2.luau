local R=script.Parent local ST=require(R:WaitForChild("Base")) ST_=ST local KT=require(R:WaitForChild("Kit12")) local RM=require(R:WaitForChild("Room14")) local PE=require(R:WaitForChild("People"))
RM.init(ST,KT) local C=require(R:WaitForChild("Cast14"))(PE,ST,KT,RM) C.build() ST.ready() C.start() C.none() C.flush() RM.G.Parent=nil
local S={} local T=require(R:WaitForChild("Stage16")) T.init(KT) local E=require(R:WaitForChild("TiltStage"))(S,{ST=ST,KT=KT,RM=RM,C=C,PE=PE,T=T}) for _,n in {"A","B","C"} do require(R:WaitForChild("TiltClips"..n))(S,E) end
E_=E SHOT=function(n,f) S[n](f) if #E.A.warn>0 then print("WARN "..n.." "..f.." "..table.concat(E.A.warn," / ")) end DUMP(n.."_"..f) end
local A,CM=E.A,E.CM
local sets={{"Hero","Lily","Mom","Dad","Gran"},{"Mayor","MayorR","MayorG","Shop","OldLady"},{"Fire1","Fire2","Fire3","Pizza","Kid4"}}
for k,l in sets do E.shot(1,"TK","day",0,function(f) for i,n in l do A.pose(n,CFrame.new(6-2.9*(i-1)+0,0,4)*CFrame.Angles(0,0,0),{RA={0,0,4},LA={0,0,-4}},"smile") end E.look(Vector3.new(0,4,-12),Vector3.new(0,3,4),46) end) S.c1(k) DUMP("p"..k) end
