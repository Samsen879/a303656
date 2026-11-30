import sys
from pathlib import Path
src=Path(sys.argv.pop(1)).read_text()
exec(src.split('\nold={12:',1)[0])
raw,F=build(12)
a=(8,2,0,7)
for v,level,sha in [
 ((1553723696592,6214035,1742142054922,591140,297),15,'bb591406cec0c16bebb99aef4e7791a6d666dd1c67016760ee8a8a0f53dc99ae'),
 ((3753549636,106802,6528183711,10098,297),14,'5de5ed315cb4aece061afda74fe5dca64025b567d64c672a04bbd09b0f821237')
]:
 _,x=raw(a,v,level)
 assert len(F(x,p**level))==33 and not any(F(x,p**level))
 assert r.digest(x)==sha
 if level==14:
  f=F(x,p**15)
  assert f[14]==3*p**14
  assert all(F(r.add(x,r.unit(32,i),p**14),p**15)[14]==f[14] for i in range(32))
 print(a,level,sha)
