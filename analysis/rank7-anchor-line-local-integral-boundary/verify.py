from math import gcd, isqrt

def turn(v, h):
    a, r = divmod(sum(x*y for x,y in zip(v,h)), 3)
    assert r == 0
    return tuple(x-2*a*y for x,y in zip(v,h))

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
assert gcd(u*d,C) == 1 and M > 0 and M % 8 == 5
assert z % 12 == u % 12 == 6 and d % 8 == 4 and d % 27 == 9
assert d % 53 == M % 53 == 0 and d % 53**2 and M % 53**2

def F(V):
    return C*V*V-(u*V+d)**2

assert F(2) % 32 == 4 and F(9) % 243 == 81

p, w = 53, 53
s, mod = u % p, p
for _ in range(8):
    e, rem = divmod(s*s-(C-w*w),mod)
    assert rem == 0
    s += mod*(-e*pow(2*s,-1,p) % p)
    mod *= p
assert (s*s-(C-w*w)) % mod == 0
assert (s-u) % p == 0 and (s-u) % p**2
q = mod//p
V = (d//p)*pow((s-u)//p,-1,q) % q
B = V*w % q
assert V % p == 21 and (F(V)-B*B) % q == 0
print("literal", gcd(u*d,C), V % p, V, B)

D,u,s = 4793,68,13
assert D == u*u+s*s and s*s == 5**2+12**2
assert all(D % j for j in range(2,isqrt(D)+1))

def integer_points(z):
    d = z-u
    n = D*d*d
    out = set()
    for l in range(1,isqrt(n)+1):
        if n % l:
            continue
        for r,t in ((l,n//l),(-l,-n//l)):
            if (t-r) % (2*s) == 0 and (r+t+2*u*d) % (2*s*s) == 0:
                V = (r+t+2*u*d)//(2*s*s)
                B = abs(t-r)//(2*s)
                assert D*V*V-(u*V+d)**2 == B*B
                out.add((V,B))
    return sorted(out)

for z,x,y in ((4,4,69),(64,11,24)):
    assert D-z*z == x*x+y*y and gcd(x,y) == 1
    assert gcd(D,u*(z-u)) == 1 and z % 4 == u % 4 == 0
assert integer_points(4) == [(-3656,47192),(34,698)]
assert integer_points(64) == []
assert gcd(698,D) == 1 and (68*34-64)**2+698**2 == D*34**2
print("controls", integer_points(4), integer_points(64))
