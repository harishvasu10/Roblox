local R=script.Parent local ST=require(R:WaitForChild("Base")) ST_=ST local KT=require(R:WaitForChild("Kit12")) local RM=require(R:WaitForChild("Room14")) local PE=require(R:WaitForChild("People"))
RM.init(ST,KT) local C=require(R:WaitForChild("Cast14"))(PE,ST,KT,RM) C.build() ST.ready() C.start() C.none() C.flush() local GR=require(R:WaitForChild("Grim")) GR.build(workspace) GR.hide() RM.G.Parent=nil
local P=require(R:WaitForChild("Sam14")) P.init(ST,KT,RM) local V3,CF=Vector3.new,CFrame.new local CO=require(R:WaitForChild("Coat14")) CO.init(ST,KT,P)
local S={} local E={ST=ST,KT=KT,RM=RM,C=C,GR=GR,PE=PE,P=P,CO=CO} require(R:WaitForChild("SamClips"))(S,E) local X=S.SamX
local RO=require(R:WaitForChild("Rooms14")) RO.init(ST,KT,RM) E.R=RO require(R:WaitForChild("RoomClips"))(S,E)
if MODS["StreetClips"] then local OO=require(R:WaitForChild("Street14")) OO.init(ST,KT,RM) E.O=OO require(R:WaitForChild("StreetClips"))(S,E) end
SHOT=function(n,f) local t=X.T[n] or S.RoomX.T[n] or S.StreetX.T[n] local a,b=t[1],t[2] S[n](f,(f-a)/(b-a),a,b) ST.lampsEnd() local w=C.who.Hero if w.F then local a,b=ST.px(w.F.Head.Position) print(string.format("%s %d HY head %.2f %.2f %.2f px %d %d",n,f,w.F.Head.X,w.F.Head.Y,w.F.Head.Z,a,b)) end DUMP(n.."_"..f) end
