local R=script.Parent local T=require(R:WaitForChild("Stage16")) T.init(require(R:WaitForChild("Kit12"))) local S,E=unpack(require(R:WaitForChild("TiltFilm"))(T))
ST_=E.ST
SHOT=function(n,f) S[n](f) if #E.A.warn>0 then print("WARN "..n.." "..f.." "..table.concat(E.A.warn," / ")) end DUMP(n.."_"..f) end
