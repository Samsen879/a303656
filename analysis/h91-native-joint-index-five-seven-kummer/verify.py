from math import gcd, isqrt
from runpy import run_path

v = run_path("base_plane_verify.py")
R, M, pell = (v[k] for k in ("R", "M", "pell"))
B = 2*M
rows = [
    (3486631751, 350, 284623, [284623], 4, (2,0,0,0)),
    (5995137751, 1050, 163133, [37,4409], 4, (1,1,0,0)),
    (11773756751, 350, 961123, [961123], 4, (1,1,1,1)),
    (69555585751, 1050, 1892669, [1892669], 8, (1,0,1,0)),
]

def prime(p):
    return p >= 2 and all(p%d for d in range(2,isqrt(p)+1))

for p,d,T,qs,total,expected in rows:
    n = p-1
    assert prime(p) and p%8 == 7
    assert gcd(p,35*B*70400*50000*48576) == 1
    assert gcd(n,B) == d and n == 35*d*T

    theta = pow(250,(p+1)//4,p)
    assert theta*theta%p == 250

    def scalar(pair):
        return (pair[0]+theta*pair[1])%p

    eps = scalar(pell(1,p))
    a_inv = pow(scalar(pell(2*R,p)),-1,p)
    g = scalar(pell(B,p))
    assert pow(eps,n//35,p) == pow(g,T,p) == 1

    remaining = T
    for q in qs:
        assert prime(q) and remaining%q == 0 and pow(g,T//q,p) != 1
        while remaining%q == 0:
            remaining //= q
    assert remaining == 1

    def sqrt_mod(x):
        y = pow(x%p,(p+1)//4,p)
        return y if y*y%p == x%p else None

    roots = set()
    s = sqrt_mod(-11)
    for t in (s,-s):
        z = sqrt_mod((-9+2*t)*pow(50,-1,p))
        if z is not None:
            u = sqrt_mod(1+250*z*z)
            if u is not None:
                roots.update((x%p,y%p) for x in (u,-u) for y in (z,-z))

    quotients = [scalar(w)*a_inv%p for w in roots]
    counts = tuple(sum(pow(x,n//(j*d),p)==1 for x in quotients)
                   for j in (1,5,7,35))
    assert len(roots) == total and counts == expected
    print(p,d,T,*counts)

assert pell(2*(R+349846*M),11773756751) == (8417645476,5589830248)
