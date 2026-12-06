from collections import Counter
from fractions import Fraction as F
from math import lcm
def orbit(base,p):
    a=[1]
    while (v:=a[-1]*base%p)!=1:
        a.append(v)
    return a
def energy(a,b,p):
    c=Counter((x+y)%p for x in a for y in b)
    return sum(v*v for v in c.values())
for p,want in [(13,(3,4,15,36,18,F(1,8))),
               (271,(30,27,5610,3051,3072,F(256,54675))),
               (43,(42,42,72366,72366,72366,F(1723,74088)))]:
    a,b=orbit(3,p),orbit(5,p)
    e,f,g=energy(a,a,p),energy(b,b,p),energy(a,b,p)
    assert (len(a),len(b),e,f,g,F(g,(len(a)*len(b))**2))==want
    assert g*g<=e*f
    print(p, len(a), len(b), e, f, g)
a,b=F(13,23),F(41,115)
assert a*(1+F(10,13))==1 and b*(1+F(10,13))==F(41,65)
assert b/a==F(41,65) and (1-a)/a==F(10,13)
