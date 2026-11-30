import sys
from pathlib import Path
src=Path(sys.argv.pop(1)).read_text()
exec(src.split('\nold={12:',1)[0])
raw,F=build(12)
for a,v,level,neg in [
 ((8,5,0,0),(136154666670,66889116676,23808,6893,55917),14,False),
 ((8,5,0,0),(132939098083,20001487085,13402,1690,11994),13,True),
 ((8,2,0,7),(3753549636,106802,6528183711,10098,297),14,False),
 ((8,2,0,7),(22081841,22916,14971214,2024,297),13,True)
]:
 _,x=raw(a,v,level)
 assert len(F(x,p**level))==33 and not any(F(x,p**level))
 if neg:
  f=F(x,p**14)
  assert f[14]==p**13
  assert all(F(r.add(x,r.unit(32,i),p**13),p**14)[14]==f[14] for i in range(32))
 print(a,level,r.digest(x))
