from collections import Counter
from itertools import product
from math import gcd, isqrt, lcm
from runpy import run_path

v = run_path("verify.py")
B = 2*v["M"]
p = 22956499
n = p+1
C = lcm(8,B,625,343)
assert all(p%d for d in range(2,isqrt(p)+1))
assert p%8 == 3 and n%6125 == 0 and gcd(n,B) == 700
assert gcd(p,C*250*3036*3125*11) == 1
assert pow(250,(p-1)//2,p) == p-1
s = 3172014
assert s*s%p == p-11

for sign,(U,Z),(u,z) in [
    (1,(20368542,20198501),(15443944,20846011)),
    (-1,(18957853,5492690),(13562601,3055669)),
]:
    assert U*U%p == (-44+sign*10*s)%p
    assert (U*U-250*Z*Z)%p == (u*u-250*z*z)%p == 1
    assert ((u*u+250*z*z)%p,2*u*z%p) == (U,Z)
    assert (100*Z**4+36*Z*Z+5)%p == 0

mixed = Counter()
nonempty = 0
for A in range(0,125,5):
    one = Counter()
    for X,Y in product(range(125),range(49)):
        z = [(x-A)%125 for x in (X,-X)
             if (x-A)%25 == 0 and Y%7 == 0]
        one[len(z),z.count(0),len(z)*(Y==0),z.count(0)*(Y==0)] += 1
    for (x,c),(y,d) in product(one.items(),repeat=2):
        sig = tuple(i+j for i,j in zip(x,y))
        nonempty += bool(sig[0])*c*d
        if sig[1] and sig[2] and not sig[3]:
            mixed[sig] += c*d
assert mixed == {(2,1,1,0):3840,(4,1,2,0):288,(4,2,2,0):48}
assert nonempty == 19189625
