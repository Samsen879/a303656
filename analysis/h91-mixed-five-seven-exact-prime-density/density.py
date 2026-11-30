from collections import Counter
from itertools import product
from math import gcd, isqrt
from runpy import run_path

hist = Counter()
nonempty = 0
for A in range(0,125,5):
    one = Counter()
    for X,Y in product(range(125),range(49)):
        z = [(u-A)%125 for u in (X,-X)
             if (u-A)%25 == 0 and Y%7 == 0]
        one[len(z),z.count(0),len(z)*(Y==0),z.count(0)*(Y==0)] += 1
    for (u,c),(v,d) in product(one.items(),repeat=2):
        s = tuple(x+y for x,y in zip(u,v))
        nonempty += bool(s[0])*c*d
        if s[1] and s[2] and not s[3]:
            hist[s] += c*d
assert hist == {(2,1,1,0):3840,(4,1,2,0):288,(4,2,2,0):48}
assert nonempty == 19189625

v = run_path("verify.py")
R,M,pell = (v[k] for k in ("R","M","pell"))
assert (2*R)%5 and (2*R)%7 == 0
p,T = 271847185751,22191607
assert all(p%i for i in range(2,isqrt(p)+1))
assert all(T%i for i in range(2,isqrt(T)+1))
n = p-1
assert gcd(n,2*M) == 350 and n == 12250*T
theta = pow(250,(p+1)//4,p)
assert theta*theta%p == 250

def scalar(pair):
    u,z = pair
    return (u+theta*z)%p

g = scalar(pell(2*M,p))
assert g != 1 and pow(g,T,p) == 1
inv = pow(scalar(pell(2*R,p)),-1,p)
out = []
for z in (84270634282,187576551469):
    u = 146496998237
    assert (u*u-250*z*z)%p == 1
    assert (100*z**4+36*z*z+5)%p == 0
    y = scalar((u,z))*inv%p
    assert pow(y,n//350,p) == 1
    out.append(tuple(pow(y,e,p) for e in (n//1750,n//2450,T)))
assert out == [(93690417645,3550065613,201643725157),
               (1,213040056535,317845921)]
print(hist, nonempty, out)
