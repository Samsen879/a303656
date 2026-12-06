from math import gcd, isqrt

def L(m, N):
    def mul(a, b):
        return ((a[0]*b[0]-a[1]*b[1]) % N,
                (a[0]*b[1]+a[1]*b[0]) % N)
    r, q = (1,0), (2,1)
    while m:
        if m & 1:
            r = mul(r,q)
        q = mul(q,q)
        m //= 2
    return r[1]

def support(N, m):
    d = gcd(N,L(m,N))
    while (g := gcd(d,N//d)) > 1:
        d *= g
    return d

def shell(N, m, prime_divisors):
    d = support(N,m)
    for p in prime_divisors:
        d //= gcd(d,support(N,m//p))
    return d

for N,v,sign in ((121,(2,6,9),1), (1331,(3,19,31),11)):
    assert sum(t*t for t in v) == N and gcd(v[0],N) == 1
    assert gcd(N,L(3,N)) == 11
    assert shell(N,3,(3,)) == N and N%12 == sign
    assert shell(N,33,(3,11)) == 1
    print(N, sign)
assert [gcd(11**4,L(m,11**4)) for m in (3,33,363)] == [11,121,1331]

C,rem = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
M = C-2370**2
r = pow(2,(M-1)//4,M)
assert not rem and gcd(C,10) == 1 and (r*r+1)%M == 0
a,x = M,r
while x*x > M:
    a,x = x,a%x
y = isqrt(M-x*x)
assert x*x+y*y == M and gcd(C,x) == 1
for m in (35,427):
    g = gcd(C,L(m,C))
    assert g == 1
    print(m,g)
