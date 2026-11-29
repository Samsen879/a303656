from math import gcd, isqrt, lcm

R = 118536220448448324881040462661376648365814827955343742729008547426606854213992029455971221942850
ps = [4259,167,103,179,7,23,479,419,19,3,31,463,7,887,3,11,67,3,59,7,
      163,431,439,3,19,283,3,907,499,1439,23,1319,3,7,359,3,11,1907,787,7]
forms = [(2,73),(1,1),(1,8)] + [(1,e) for e in (32,34,36,37,40,41,42)]
forms += [(2,e) for e in range(-31,90,4) if e != 73]
rows = [(c,e,p) for (c,e),p in zip(forms,ps)]
dy = (24,27,28,30,31,38,39,43,44)
assert len(ps) == len(set(forms)) == 40
assert len((set(forms)-{(1,1),(1,8)}) | {(1,e) for e in dy}) == 47
assert all(e//(e&-e)%4 == 3 and 4*(e&-e) <= 64 for e in dy)

def mul(a,b,m):
    x,y = a
    u,v = b
    return (x*u+5*y*v)%m, (x*v+y*u)%m

def power(n,m):
    a,b = (1,0),(9,4)
    while n:
        if n&1:
            a = mul(a,b,m)
        b = mul(b,b,m)
        n //= 2
    return a

def F(n,c,e,m):
    z = power(n,m)[1]*pow(5,-1,m)%m
    return (c*(500*z**4+180*z*z)+e)%m

def order(m,bound):
    assert power(bound,m) == (1,0)
    divisors = {d for d in range(1,isqrt(bound)+1) if bound%d == 0}
    return next(d for d in sorted(divisors | {bound//d for d in divisors})
                if power(d,m) == (1,0))

h,H = {},{}
for p in set(ps):
    assert p%4 == 3 and all(p%d for d in range(2,isqrt(p)+1))
    B = p-1 if pow(5,(p-1)//2,p)==1 else p+1
    h[p] = order(p,B)
    H[p] = order(p*p,p*h[p])
assert [(h[p],H[p]) for p in (31,179,359)] == [
    (5,155),(89,15931),(179,64261)]
assert all(F(n,1,9,31) for n in range(h[31]))
assert [r for r in range(h[179]) if not F(r,1,32,179)] == [36,53]
assert [r for r in range(h[359]) if not F(r,2,65,359)] == [89,90]
assert (F(320,1,32,179**2),F(320,2,65,359)) == (10561,186)

for c,e,p,r,miss in [(1,32,179,36,6978),(1,32,179,53,8953),
                     (2,65,359,89,17631),(2,65,359,90,46630)]:
    vals = {n:F(n,c,e,p*p) for n in range(r,H[p],h[p])}
    assert set(vals.values()) == set(range(0,p*p,p))
    assert [n for n,v in vals.items() if not v] == [miss]

L0 = lcm(10,*(H[p] for p in H if p not in (179,359)))
G = lcm(H[179],H[359])
assert G == 89*179*359 and gcd(L0,G) == 1 and R%10 == 0
B = lcm(10,H[179])
classes = [r for r in range(0,B,10)
           if r%179 in (89,90) and r%89 in (36,53)]
assert classes == [41260,73300,86010,118050]
assert power(10,5) == (1,0)

for r in classes:
    a = (R if r%179 == 90 else -R)%H[359]
    y0 = r%H[179]
    assert (a-y0)%179 == 0
    y = y0 + H[179]*((a-y0)//179*pow(89,-1,359)%359)
    b = R%L0
    n = b + L0*((y-b)*pow(L0,-1,G)%G)
    assert n>0 and n%B == r and n%H[359] == a
    for c,e,p in rows:
        v = F(n,c,e,p*p)
        assert v and v%p == 0
        if p != 179:
            assert v == F(R,c,e,p*p)
    assert F(n,1,9,31) and F(n,1,25,179)
    assert F(n,2,73,4259**2) == 17108403 == 4259*4017
    print(r,F(n,1,32,179**2),F(n,2,65,359**2),F(n,2,73,4259**2))

# Verify the six universal quartic identities at five distinct Z.
for z in range(5):
    x,y=20*z*z,10*z*z
    coords=((x-6*z,y+12*z),(x-4*z+2,y+8*z+1),(x+4,y+1),
            (x+3,y+3),(x+5,y-1),(x+2,y+5))
    assert [a*a+b*b-(500*z**4+180*z*z) for a,b in coords]==[0,5,17,18,26,29]

assert power(5,25)[0] in (1,24) and power(5,25)[1]%5==0
for n in (10,320):
    M=10**(3*n)
    y,w=power(n,M)  # Positive coordinates <18^n, so no wrapping.
    z=w//5
    T=500*z**4+180*z*z
    assert w%5==0 and y%5==1 and y*y-125*z*z==1 and z%4==0
    a,b=10*z*z+4*(1-y)//5,20*z*z+(8+2*y)//5
    assert a*a+b*b==T+4
    u=power(n//2,M)[0]
    if u%25==1: u=-u
    assert u%25==24
    a,A=divmod(-6*u*u-16*u+15,25)
    b,B=divmod(-8*u*u+12*u+20,25)
    assert A==B==0 and a*a+b*b==1+5*z*z
    assert (2*(5*z*a-2*b))**2+(2*(5*z*b+2*a))**2==T+16
print("eight-positive controls verified")

