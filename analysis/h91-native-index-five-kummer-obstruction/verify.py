from math import gcd, isqrt, lcm
from runpy import run_path

v = run_path("base_plane_verify.py")
R, M, pell = (v[k] for k in ("R", "M", "pell"))
p, B = 181751, 2*M
n = p-1
assert p % 4 == 3 and all(p%d for d in range(2,isqrt(p)+1))
assert B%25 == 0 and B%125 != 0
assert n%125 == 0 and n%625 != 0 and gcd(B,n) == 50
assert gcd(p,lcm(2500,B)*70400*50000*48576) == 1

theta = pow(250,(p+1)//4,p)
assert theta == 104949 and theta*theta%p == 250

def project(pair):
    u,z = pair
    return (u+theta*z)%p

eps = project(pell(1,p))
assert eps == pow(57742,5,p) == 80936
a_inv = pow(project(pell(2*R,p)),-1,p)
squares = {u*u%p:u for u in range(p)}
roots = set()
for z in range(p):
    if (100*z**4+36*z*z+5)%p == 0:
        u = squares.get((1+250*z*z)%p)
        if u is not None:
            roots.update(((u,z),(-u%p,z)))

table = []
for root in sorted(roots):
    d = project(root)*a_inv%p
    table.append((*root,pow(d,n//50,p),pow(d,n//125,p)))
assert table == [
    (24233,27743,1,141561),
    (24233,154008,155888,4144),
    (157518,27743,25863,4144),
    (157518,154008,181750,141561),
]
print(table)
