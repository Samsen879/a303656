from math import gcd
from hashlib import sha256
from pathlib import Path
import json, sys
x=3**72
y=x**19
q=x*x-x+1
c, rem=divmod(y*y-y+1,q)
m, rem2=divmod(c,34226703361)
assert not rem and not rem2 and c%q==19 and q%19==1 and gcd(c,q)==1
s=3**24
m30=((s**57+1)*(s+1)//((s**3+1)*(s**19+1)))//651169
assert (y+1)%m30==0 and (y**3+1)%m30==0 and gcd(m,m30)==1
for u in [m,m30,1,q,m*q,34226703361,*range(1,400)]:
    v=34226703361*u
    assert (m%u==0)==((y*y-y+1)%v==0 and gcd(v,q)==1)
if len(sys.argv)>1:
    data=Path(sys.argv[1]).read_bytes()
    assert sha256(data).hexdigest()=="4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa"
    stocks=dict(json.loads(data))
    assert int(stocks[33],16)==m and int(stocks[30],16)==m30
print("PASS: exact native ownership, cofactor removal and wrong half-power control")
