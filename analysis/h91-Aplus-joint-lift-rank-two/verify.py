from fractions import Fraction as F
from math import prod

B = -208725

def candidates(b):
    primes = (2, 3, 5, 11, 23)
    out = set()
    for mask in range(32):
        d = prod(p for i,p in enumerate(primes) if mask >> i & 1)
        if b % d == 0:
            out.add(d)
            if b < 0:
                out.add(-d)
    return out

def screen(b, ds, p, modulus):
    sq = {j*j % modulus for j in range(modulus)}
    pairs = [(u,1) for u in range(modulus)]
    pairs += [(1,v) for v in range(0,modulus,p)]
    return {d for d in ds if any(
        (d*u**4+(b//d)*v**4) % modulus in sq for u,v in pairs)}

for b, tests, expected in (
    (B, ((3,9,16),(5,125,8)), {-1265,-69,-15,-11,1,115,165,759}),
    (-4*B, ((2,32,8),(3,9,4),(5,125,2)), {1,69}),
):
    ds = candidates(b)
    assert len(ds) == 32
    for p, modulus, count in tests:
        ds = screen(b,ds,p,modulus)
        assert len(ds) == count
    assert ds == expected

P, Q, R = (759,16698), (460,-1150), (1485,54450)
for x,y in (P,Q,R):
    assert y*y == x*(x*x+B)
assert B == -69*55**2 and -4*B == 69*110**2
assert 759 == 3*11*23 and 460 == 4*5*23

c1,c2,c3,c4 = F(-34,5), F(-141,5), F(8,5), F(29,2)
def inverse(point):
    X,Y = point
    X0, Z0 = F(X,25)-c2/3, F(Y,125)
    den = X0**2-4*c4
    t = (2*Z0+c1*X0+2*c3)/den
    S = (X0*t*t-c1*t-2)/2
    assert S*S == 1+c1*t+c2*t*t+c3*t**3+c4*t**4
    u = (1+t-F(5,2)*t*t)/S
    v = (t+t*t/2)/S
    L = (1+t+3*t*t)/S
    assert 5*u*u-44*u*v-55*v*v == 5
    assert u*u+11*v*v == L*L
    return den,u,v,L

def mod(q,p):
    q = F(q)
    return q.numerator * pow(q.denominator,-1,p) % p

den,u,v,L = inverse(Q)
assert (u,v,L) == (F(-25,41),F(12,41),F(-47,41))
assert 1-u*v/5 == F(1741,1681)
assert mod(den,17) and mod(1-u*v/5,17) == 5
assert pow(5,8,17) == 16

den,u,v,L = inverse(R)
assert (u,v,L) == tuple(F(x,235) for x in (-565,-48,-587))
e = -u*v/5
assert 1+e == F(49801,55225)
assert mod(den,17) and mod(1+e,17) == 4**2 % 17
assert mod((-L*L-4)/e,17) == 7**2 % 17
assert 1+sum(y*y % 17 == x*(x*x+B) % 17
             for x in range(17) for y in range(17)) == 16
print("Rank-two descent and both original 17-adic coupling controls verified")
