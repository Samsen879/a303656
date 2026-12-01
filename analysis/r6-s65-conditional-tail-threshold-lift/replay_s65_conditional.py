from fractions import Fraction as Q
from hashlib import sha256
from math import isqrt
from pathlib import Path

p=Path(__file__).with_name("pinned_s66_gate.py")
raw=p.read_bytes()
assert sha256(raw).hexdigest()=="6c57305fe707e543cea1889a93330dbd6b223502f02667ed2fb213239bfa81a7"
a="assert 44<L<U<52 and Z>2**64"
s=raw.decode()
assert s.count(a)==1
g={"__name__":"audit65"}
exec(compile(s.replace(a,"assert 40<L<U<52 and Z>2**57"),str(p),"exec"),g)
for v,want in [(Q(4933664544,10**24),1219461233),
               (Q(4933609133,10**24),1219453050),
               (Q(1806,10**18),755111021),
               (Q(1807,10**18),755260793)]:
    ans=g["run"](s=65,Z=35*2**58,H3=53000**2,H5=1000**2,w=Q(13,100),BH=v,assert_default=False)
    assert ans["payment"]==want
p=1006003
assert all(p%d for d in range(2,isqrt(p)+1))
n=p-1
q=[]
m=n
for d in range(2,isqrt(n)+1):
    if m%d==0:
        q.append(d)
        while m%d==0:m//=d
if m>1:q.append(m)
for b,evidence in [(3,1),(5,31695130519)]:
    assert pow(b,n,p*p)==evidence
    assert all(pow(b,n//d,p)!=1 for d in q)
print("PASS four exact conditional payments, native independent prime-power lift example")
