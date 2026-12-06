import sys
from pathlib import Path
src=Path(sys.argv.pop(1)).read_text()
exec(src.split('\nold={12:',1)[0])
raw,F=build(12)
for j,v,digit in [
 (0,(2989271372780,66889116676,23808,6893,55917),7),
 (1,(154358025492,5771345925,69249,4535,5950),7),
 (6,(93005224173,3897646461,47577,5353,253),8)
]:
 a=(8,5+2*j,j,0)
 _,x=raw(a,v,14)
 assert len(F(x,p**14))==33 and not any(F(x,p**14))
 f=F(x,p**15)
 assert f[31]==p**14*digit
 assert all(F(r.add(x,r.unit(32,i),p**14),p**15)[31]==f[31] for i in range(32))
 print(a,digit,r.digest(x))
