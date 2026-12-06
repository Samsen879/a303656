from math import gcd, isqrt, lcm

R = 118536220448448324881040462661376648365814827955343742729008547426606854213992029455971221942850
ps = [4259,167,103,179,7,23,479,419,19,3,31,463,7,887,3,11,67,3,59,7,
      163,431,439,3,19,283,3,907,499,1439,23,1319,3,7,359,3,11,1907,787,7]
forms = [(2,73),(1,1),(1,8)] + [(1,e) for e in (32,34,36,37,40,41,42)]
forms += [(2,e) for e in range(-31,90,4) if e != 73]
assert len(ps) == len(set(forms)) == 40
rows = [(c,e,p) for (c,e),p in zip(forms,ps) if (c,e) != (2,65)]
dy = (24,27,28,30,31,38,39,43,44)
assert len(rows)-2+len(dy) == 46
assert all(e//(e&-e)%4 == 3 and 4*(e&-e) <= 64 for e in dy)

I = (1,0)
def mul(a,b,m):
    x,y = a
    u,v = b
    return (x*u+5*y*v)%m, (x*v+y*u)%m

def beta(n,m):
    a,b = I,(9,4)
    while n:
        if n&1:
            a = mul(a,b,m)
        b = mul(b,b,m)
        n //= 2
    return a

def F(n,c,e,m):
    z = beta(n,m)[1]*pow(5,-1,m)%m
    return (c*(500*z**4+180*z*z)+e)%m

def order(p,k):
    assert p%4 == 3 and all(p%d for d in range(2,isqrt(p)+1))
    b = (p-1 if pow(5,(p-1)//2,p)==1 else p+1)*p**(k-1)
    m = p**k
    assert beta(b,m) == I
    ds = {d for d in range(1,isqrt(b)+1) if b%d == 0}
    return next(d for d in sorted(ds | {b//d for d in ds})
                if beta(d,m) == I)

def join(a,m,b,k):
    g = gcd(m,k)
    assert (b-a)%g == 0
    return (a+m*((b-a)//g*pow(m//g,-1,k//g)%(k//g)))%lcm(m,k)

L0 = lcm(10,*(order(p,2) for p in {p for _,_,p in rows}-{179}))
B = 159310
assert gcd(L0,B) == 10 and beta(10,5) == I
A,L = join(R,L0,320,B),lcm(L0,B)

p,h,H = 1399,233,325967
q = p*p
assert (order(p,1),order(p,2)) == (h,H) and gcd(L,H) == 1
assert [r for r in range(h) if F(r,2,65,p)==0] == [37,196]
assert beta(h,q) == (1,1270292)
assert F(37,2,65,q) == 257*p
assert F(37+h,2,65,q) == (257+729)*p
assert F(3532,2,65,q) == 0

n = join(A,L,37,H)
assert n > 0 and n%B == 320 and n%H == 37
for c,e,s in rows:
    v = F(n,c,e,s*s)
    assert v and v%s == 0
    if s != 179:
        assert v == F(R,c,e,s*s)
assert F(n,1,32,179**2) == 10561
assert F(n,1,9,31) and F(n,1,25,179)
assert F(n,2,65,359) == 186
assert F(n,2,65,q) == 359543
assert F(n,2,73,4259**2) == 17108403
print("46 retained rows + replacement at 1399: OK")

bad=join(A,L,3532,H)
assert bad%B==320 and F(bad,2,65,q)==0 and F(bad,2,65,359)==186
assert all(F(bad,c,e,s*s)==F(n,c,e,s*s) for c,e,s in rows)
assert beta(1,20)[1]%4==0 and all(beta(k,20)[1]%4==0 for k in range(1,21))
print("same 46 retained rows on exact failed depth-two lift")
