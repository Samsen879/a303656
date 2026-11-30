from math import isqrt, prod

C = (20748,45220,13260,184756,15708,20020,12540)
P = (73,1181,29,5501,53,956353,5301533)
T = 2*prod(p*p for p in P)
k0 = 8732953510580026147810689787569370037240378698023
for p in range(3,101400,4):
    if any(p%d == 0 for d in range(3,isqrt(p)+1,2)):
        continue
    a = [pow(3,c//2,p) for c in C]
    roots = {x for v in a for x in (v,-v%p)}
    s = next(s for s in range(15) if (a[3]+2*s*s)%p not in roots)
    k0 += T*((s-k0)*pow(T,-1,p)%p)
    T *= p
assert (T.bit_length(), k0.bit_length(),
        k0>>(73200-64), k0%2**64) == (
    73201,73200,11018518487015651349,17396238690116892453)

b = 3**46189
H = 25+b**4
K = isqrt((isqrt(2*b**4+25)-b*b)//2)
assert 0 < k0 < T and (K-k0)//T == 88
U = b*b+2*k0*k0
assert U%3 == 2
for t in (1,88):
    k = k0+t*T
    u = b*b+2*k*k
    n = 25+u*u
    assert H<n<=2*H and n-H == (2*k*b)**2+(2*k*k)**2
    assert (u-b*b)//2 == k*k and (u+b*b)//2 == k*k+b*b
    for i,p in enumerate(P,1):
        for j,c in enumerate(C,1):
            r = (u*u-pow(3,c,p*p))%(p*p)
            assert r and (r%p==0) == bool((i&j).bit_count()%2)

menu = {
    1:(107,83,43,7,79,5501,23,47,956353,59,31),
    2:(73,5501,23), 3:(5501,29,23),
    5:(103,53,79,43,83,5301533,67,1181,107),
    6:(31,11), 7:(11,71,47,232-153,83,956353,53,103,43),
}
for j,primes in menu.items():
    m = C[j-1]//4
    L = list(range(m+1))
    for p in primes:
        assert T%p == 0
        h = pow(2,-1,p)
        B = (U-pow(3,2*m,p))*h%p
        def ok(l):
            y = (pow(3,2*m-l,p)-pow(3,l,p))*h%p
            return pow((B-y*y)%p,(p-1)//2,p) != p-1
        L = [l for l in L if ok(l)]
    assert not L

D = {x*x+y*y for x in range(1,101) for y in range(1,101)
     if (x*x+y*y)%2 and x*x+y*y<=10000}
test = P+(3,7,11,19,23,31,43,47,59,67,71,79,83,103,107)
assert len(D) == 1280
for j in menu:
    L = set(D)
    for p in test:
        assert T%p == 0
        u,a = U%p,pow(3,C[j-1],p)
        L = {d for d in L if pow((2*d*u-a-d*d)%p,(p-1)//2,p) != p-1}
    assert L == ({2117} if j==1 else set())
assert T%127 == 0
r = (2*2117*U-pow(3,C[0],127)-2117**2)%127
assert r == 105 and pow(r,63,127) == 126
print("PASS: 89 representatives; no shared coordinate or displacement <= 100")
