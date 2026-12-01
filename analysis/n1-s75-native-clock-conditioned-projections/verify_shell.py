from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod

def parity_options(free):
    return [(0, 1)] if free else [(0,), (1,)]

def weight(r):
    tri = r % 3 == 2
    if r % 4 == 1:
        return F(11,12) if tri else F(1)
    a, b = r % 12 in (1,11), r % 5 in (1,4)
    best = F(0)
    for slots in product(*map(parity_options, (a,b,a,b))):
        vals = []
        for i,j,k,l in product(*slots):
            h = 3**i + 5**j - 3**k - 5**l
            dy = F(1,2) + F(3,4)*(h%4 == 0) + F(1,2)*(h%8 == 0)
            tr = (F(11,9) if j == l else F(8,9)) if tri else F(4,3)
            vals.append(dy*tr)
        best = max(best,sum(vals)/len(vals))
    return F(3,8)*best

d = sum(weight(r) for r in range(60) if gcd(r,60)==1)/16
assert d == F(2449,3072)
e0 = d*16/F(840*50)
dp, dm = d+e0, d-e0
log43_hi = sum((-1)**(j+1)*F(1,3**j*j) for j in range(1,6))
B, v = F(29,100), F(19,25)
assert log43_hi+2*e0/dp < B
assert F(541,1000)**4 > (F(7,20)/dm)**3
assert F(738,1000)**4 > (F(53,100)/dm)**3
lam = F(1000001,1000000)
I = 3*v-F(3,10)*v**5+F(1,9)*v**9+B/v**3
coef = lam*dp*I*(F(28,9)*F(541,1000)+F(16,7)*F(738,1000))
assert coef < F(7724,1000)

Z, K = 21*2**69, 2**64
C0 = F(693147,10**6)*2**75
P = lam*F(51,50)*F(328,1000)/50
W = isqrt(Z)
small = (3,5,7,11,13,17,19,23,29,31,37,41,43)
norm_per_log = (F(4,3)*F(891,500)*(1+F(1,5000))
                *prod(1-F(1,p*p) for p in small))
prefix = 101*(F(50,9)/C0+F(2**20)/C0**2)
shell = norm_per_log*(
    F(101,100)*(coef/isqrt(isqrt(Z**3))+51*F(85,84*Z))
    +51*(prefix*P+F(1,Z))
)/(1-P)
assert shell < F(4091,10**19)

depth = 99*F(7584,10**23)/(1-P-F(W+6,Z)-F(1,W))
other = F(125,10**20)+F(107,10**22)+F(519,10**21)
periodic = shell+depth+other
eps = F(1,2**300)
assert F(104,69)*Z < 2**74-10*K
assert periodic+2*F(22,10**9)*eps+eps**2 < (1-eps)*F(4184,10**19)
