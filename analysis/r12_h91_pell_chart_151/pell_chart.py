from fractions import Fraction as F
from math import gcd, isqrt

assert gcd(2265,1209556)==1

def pell(e,q):
    def mul(U,V):
        a,b = U
        c,d = V
        return (a*c+250*b*d)%q,(a*d+b*c)%q
    U,V = (1,0),(39480499,2496966)
    while e:
        if e&1:
            U = mul(U,V)
        V = mul(V,V)
        e //= 2
    return U

for p,r,N in [(151,6,2265),(4259,40,1209556)]:
    assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
    q = p*p
    assert pell(N,q)==(1,0)
    y,w = pell(r,q)
    Z = 2*y*w%q
    t = (500*Z**4+180*Z*Z)%q
    if p==151:
        assert (1+100*pow(3,-1,q)*Z*Z)%q==151*80
        assert (2*t+25)%q==151*101
        assert (t+9)%q==9487**2%q==7622 and 9487%p
    else:
        assert (2*t+73)%q==4259*4017

Z = F(6,5)
assert 1+250*Z*Z==19**2 and 1+F(100,3)*Z*Z==7**2
assert 500*Z**4+180*Z*Z+9==3**2+36**2
assert isqrt(10)**2 != 10
print("PASS: frozen Pell phases and relaxed positive control")
