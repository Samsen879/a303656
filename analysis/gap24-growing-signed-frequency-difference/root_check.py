"""Standalone rational rectangular optimization and count checks."""
from fractions import Fraction as F
from math import gcd
U,V,n=F(5,24),F(1,6),F(1,2)
z1=(n+U-2*V)/3
z2=(n+V-2*U)/3
assert z1>0 and z2>0
assert z1+z2+U+V==n+U-z1==n+V-z2
assert z1+z2+U+V-n==F(1,12)
assert F(3,2)+F(1,12)-F(1,3)==F(5,4)
assert F(2,3)+1-F(2,24)-F(1,3)==F(5,4)
assert F(7,8)+F(1,12)-1<0 and 2*F(7,8)+F(1,8)-2<0
for q in (99,121,175,225):
    for c,d in ((8,11),(6,13),(13,6)):
        assert c*c<=q*d and d*d<=q*c
        for r,s,target in ((q-1,q-3,1),(q-4,2,2),(1,q-2,4)):
            if gcd(target,q)>1:
                continue
            for k in (1,2,7):
                B=(k*s+q//2)%q-q//2
                C=(k*r+q//2)%q-q//2
                expected={(x,y) for x in range(c+1) for y in range(d+1)
                          if ((r+x)*(s+y)-target)%q==0}
                got=set()
                for x in range(c+1):
                    if gcd(r+x,q)!=1:
                        continue
                    answer=(target*pow(r+x,-1,q)-s)%q
                    if answer<=d:
                        got.add((x,answer))
                        a=k*x*answer+B*x+C*answer
                        assert (k*x+C)*(k*answer+B)==k*a+B*C
                assert got==expected
print('PASS: exact rectangular unit counts, localized exponents and growing-phase decay')
