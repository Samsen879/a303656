from math import gcd, isqrt

def turn(v, h):
    q, r = divmod(sum(x*y for x,y in zip(v,h)), 3)
    assert r == 0
    return tuple(x-2*q*y for x,y in zip(v,h))

def vp(n, p):
    assert n != 0
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e

C, rem = divmod(
    3**540+5**270+7986363-3**113-5**200, 441*39929
)
assert rem == 0 and C.bit_length() == 832 and C % 24 == 17
M = C-2370**2
r = pow(2, (M-1)//4, M)
assert r*r % M == M-1
a, b = M, r
while b*b > M:
    a, b = b, a % b
v = (b, isqrt(M-b*b), 2370)
assert sum(x*x for x in v) == C and gcd(*v) == 1

P = turn(turn(v,(1,-1,1)),(1,1,1))
Q = turn(turn(v,(1,-1,-1)),(1,-1,1))
for x,y,w in (P,Q):
    assert C == x*x+y*y+w*w and gcd(x,y) == gcd(w,C) == 1
z,u = P[2],Q[2]
d, M = z-u, C-u*u
assert z % 12 == u % 12 == 6
assert vp(d,2) == vp(d,3) == 2
assert vp(d,53) == vp(M,53) == 1
assert (u%53, (d//53)%53, (M//53)%53) == (34,11,23)
want = 2*u*(d//53)*pow(M//53,-1,53) % 53
assert want == 21
assert len({pow(5,j,53) for j in range(52)}) == 52
assert pow(5,52,53) == 1

def allowed(base, start, mod, period):
    assert pow(5,52*period,mod) == 1
    squares = {x*x % mod for x in range(mod)}
    out = []
    for j in range(period):
        V = base*pow(5,start+52*j,mod) % mod
        if (C*V*V-(u*V+d)**2) % mod in squares:
            out.append(j)
    return out

panels = (
    (-18,6,3,((31,[1,2]),(157,[0]))),
    (18,32,3,((7,[0]),(157,[1]))),
    (-36,27,3,((7,[1]),(31,[0]))),
    (36,1,16,((256,[]),)),
)
for base,start,period,checks in panels:
    assert [j for j in range(52)
            if base*pow(5,j,53)%53 == want] == [start]
    survivors = set(range(period))
    for mod,expected in checks:
        got = allowed(base,start,mod,period)
        assert got == expected
        survivors.intersection_update(got)
    assert not survivors
    print("excluded", base, start, period)

D,u,z,r,s,V = 28667153,6,1914,112,5353,18
assert D == r*r+s*s and gcd(r,s) == 1
assert D-z*z == 1309**2+4826**2 and gcd(1309,4826) == 1
assert D-u*u == 694**2+5309**2 and gcd(694,5309) == 1
assert D%24 == 17 and gcd(D,u*z) == 1 and u%12 == z%12 == 6
assert vp(z-u,2) == vp(z-u,3) == 2
assert vp(z-u,53) == vp(D-u*u,53) == 1
X,B = z+(V-1)*u, V*s
assert X == V*r and X*X-D*V*V == -B*B and gcd(B,D) == 1
rho = X*pow(B,-1,D) % D
assert rho == 18684793 and (rho*rho+1)%D == 0
print("positive", D, V, X, B, rho)
