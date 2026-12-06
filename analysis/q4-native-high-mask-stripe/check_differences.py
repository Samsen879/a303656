"""The pole and phase signs in both arithmetic differences."""
from collections import Counter
from fractions import Fraction as F


def add(c,p,loc,v):
    c[loc%p] += v


for p in (17,19,23):
    for a in range(p):
        for b in range(p):
            c = Counter()
            for loc,v in ((0,1),(a,-1),(b,-1),(a+b,1)):
                add(c,p,loc,v)
            poles = {loc:v for loc,v in c.items() if v%p}
            if a==0 or b==0:
                assert not poles
            else:
                assert 3<=len(poles)<=4
                assert all(v in (-2,-1,1,2) for v in poles.values())
            for x in range(p):
                if any((x+u)%p==0 for u in (0,a,b,a+b)):
                    continue
                direct = (pow(x,-1,p)-pow(x+a,-1,p)-pow(x+b,-1,p)
                          +pow(x+a+b,-1,p))%p
                merged = sum(v*pow(x+u,-1,p) for u,v in poles.items())%p
                assert direct==merged

T = F(4,5)
P = F(3,16)+T/2
A = P-F(1,2)
assert (T-P)/4==F(17,320)
assert (T-P)/4-A/2==F(3,320)
assert 2*T-2*P-A==F(27,80)
print("exact two-shift pole cases and weighted saving exponent passed")
