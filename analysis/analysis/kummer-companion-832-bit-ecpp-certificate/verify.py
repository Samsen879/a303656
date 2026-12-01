from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path
import json
import sys

C, rem = divmod(3**540+5**270+7986363-3**113-5**200, 441*39929)
N = C-2370**2
assert rem == 0 and N.bit_length() == 832
def add(P,Q,n,a):
    if P is None:
        return Q
    if Q is None:
        return P
    x,y = P
    X,Y = Q
    if x == X:
        if (y+Y)%n == 0:
            return None
        assert y == Y
        slope = (3*x*x+a)*pow(2*y,-1,n)%n
    else:
        slope = (Y-y)*pow(X-x,-1,n)%n
    z = (slope*slope-x-X)%n
    return z,(slope*(x-z)-y)%n

def mul(P,k,n,a):
    Q = None
    for bit in bin(k)[2:]:
        Q = add(Q,Q,n,a)
        if bit == "1":
            Q = add(Q,P,n,a)
    return Q

raw=Path(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name("N_ecpp.json")).read_bytes()
assert sha256(raw).hexdigest()=="fe5471123d4f9d2b8775c23907634856d65173dea30f2e421b8ce524f38ef276"
rows=json.loads(raw)
assert len(rows)==38
n=N
for n0,t,s,a,(x,y) in rows:
    assert n0==n and n>3 and gcd(n,6)==1 and s>0
    q,r=divmod(n+1-t,s)
    assert r==0 and (isqrt(isqrt(n))+2)**2<q<n
    a,x,y=a%n,x%n,y%n
    b=(y*y-x*x*x-a*x)%n
    assert gcd(4*a**3+27*b*b,n)==1
    S=mul((x,y),s,n,a)
    assert S is not None and mul(S,q,n,a) is None
    n=q
p=2504323
assert n==4595908526371 and n-1==2*3**3*5*7*971*p
assert p*p>n and all(p%d for d in range(2,isqrt(p)+1))
assert pow(2,n-1,n)==1 and gcd(pow(2,(n-1)//p,n)-1,n)==1
print("prime N",N.bit_length(),len(rows),n)
