from collections import Counter
from fractions import Fraction as F
from math import prod
from runpy import run_path

v = run_path("base_plane_verify.py")
R, M, pell = (v[x] for x in ("R", "M", "pell"))
rows = [(30119,1369,[1164,1366]), (11027,5513,[2276,4583]),
        (42403,7067,[2571,2993])]

def W(z):
    return 100*z**4 + 36*z*z + 5

loads, bad, digits = [], [], []
for p,T,expected in rows:
    base = (u,z) = pell(2*R,p)
    g,h = pell(2*M,p)
    roots = []
    for k in range(T):
        if W(z)%p == 0:
            roots.append(k)
        u,z = (u*g+250*z*h)%p, (u*h+z*g)%p
        assert ((u,z) == base) == (k == T-1)
    assert roots == expected
    g,h = pell(2*M*T,p*p)
    assert (g%p,h%p) == (1,0)
    for k in roots:
        u,z = pell(2*(R+M*k),p*p)
        dz = ((g-1)*z+u*h)//p
        assert (400*z**3+72*z)*dz%p
    digits.append({r%37 for r in roots})
    bad.append(F(len(roots)*p,T*(p+1)))
    if T == 1369:
        loads.append(bad[-1])
    else:
        load = max(Counter(r%37 for r in roots).values())
        loads.append(F(load*p,(T//37)*(p+1)))

bound = prod(1-z for z in loads)
assert bound == F(18047683578252156283,18291965764363699008)
assert digits[0].isdisjoint(digits[1])
assert bad[1]/(1-bad[0]) == F(1024077490,2819001372551) > bad[1]
print(loads, bound)
