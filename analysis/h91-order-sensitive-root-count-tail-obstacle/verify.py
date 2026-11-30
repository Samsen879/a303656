from math import gcd, isqrt
from runpy import run_path

v = run_path("base_plane_verify.py")
R, M, pell = (v[x] for x in ("R", "M", "pell"))

def mul(x, y, p):
    a,b = x
    c,d = y
    return (a*c+250*b*d)%p, (a*d+b*c)%p

def power(a, n, p):
    b = (1,0)
    while n:
        if n & 1:
            b = mul(b,a,p)
        a = mul(a,a,p)
        n //= 2
    return b

def W(z):
    return 100*z**4 + 36*z*z + 5

p = 823
assert gcd(p, 4*M*70400*50000*48576) == 1
r = pell(42,p)
assert r == (292,126)
assert mul(pell(2*R,p),power(r,2*M,p),p) == (364,422)
assert W(422)%p == 0

p = 181751
assert p%4 == 3 and all(p%d for d in range(2,isqrt(p)+1))
assert pow(10,(p-1)//2,p) == 1
assert (p-1)//gcd(p-1,2*M) == 3635
g = pell(2*M,p)
assert all(727%d for d in range(2,isqrt(727)+1))
assert g != (1,0) and power(g,727,p) == (1,0)

squares = {u*u%p:u for u in range(p)}
X = set()
for z in range(p):
    u = squares.get((1+250*z*z)%p)
    if W(z)%p == 0 and u is not None:
        X.update(((u,z),(-u%p,z)))
assert len(X) == 4
u,z = pell(2*R,p)
quot = {x:mul(x,(u,-z),p) for x in X}
assert [x for x in X if power(quot[x],3635,p)==(1,0)] == [(24233,27743)]
assert power(quot[(24233,27743)],727,p) == (33026,104085)
assert all(power(y,727,p)!=(1,0) for y in quot.values())
print('823 good reduction; 181751 full-power false positive')
