import eh_test, eh_film
from studio import Studio
s=Studio()
try:
    print(s.luau('local F=shared.F local K=F.K local o={} for f=4646,4755,8 do F.at(f/30) local c=K.ST.cf.Position o[#o+1]=string.format("%d %.1f %.1f %.1f",f,c.X,c.Y,c.Z) end return table.concat(o," | ")'))
finally: s.close()
