from hashlib import sha256
from itertools import combinations
from math import gcd, isqrt, prod

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def audit(v):
    n=dot(v,v)
    W=[v]
    for e in (1,-1):
        normal=(1,-1,e)
        k,r=divmod(dot(v,normal),3)
        assert r==0
        W.append(tuple(x-2*k*y for x,y in zip(v,normal)))
    X,Y,Z=W
    assert n%24==17 and all(dot(a,a)==n for a in W)
    dots=[dot(a,b) for a,b in combinations(W,2)]
    det=sum(X[i]*(Y[(i+1)%3]*Z[(i+2)%3]
                 -Y[(i+2)%3]*Z[(i+1)%3]) for i in range(3))
    assert (det*det-2*prod(dots))%n==0
    g=[gcd(n,k) for k in (*v,*dots,det)]
    assert g==[1]*7
    print(n if n.bit_length()<100 else "literal C",g)
    return n

assert all(31%d for d in range(2,isqrt(31)+1))
assert 31%4==3 and 28241%31**2==12*31
assert 89643041==496**2+9455**2
assert audit((1,4,168))==28241
assert audit((1,4,9468))==89643041

C,r=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert r==0 and C.bit_length()==832
assert sha256(str(C).encode()).hexdigest()==(
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2")
S=C-2370**2
a,b=S,pow(2,(S-1)//4,S)
assert (b*b+1)%S==0
while b*b>S:
    a,b=b,a%b
assert audit((b,isqrt(S-b*b),2370))==C
print("C UNKNOWN")
