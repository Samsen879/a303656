from fractions import Fraction as Q
from itertools import product
from math import ceil, lcm
from pathlib import Path
from runpy import run_path

here = Path(__file__).resolve().parent
new = run_path(str(here / 'a303656_c1_pell29_single13_corrected.py'))
D, t = new['D'], new['t']
k, v = 305034272, 1313646088
assert D(1820,k) == v*v
out = new['extract'](1820,k,v)
assert out == (-657114078, -112101923)
assert new['gn'](out) == t(1820)+13
predivision = new['gm'](out, (2,-1))
assert predivision == (-1426330079, 432910232)
assert any(c%5 for c in new['gm'](predivision, (2,-1)))

for (a,b),(c,d) in product(new['F'],new['G']):
    k = (a-c)**2+(b-d)**2
    v = 2*(b*(a-c)-a*(b-d))
    assert new['gn'](new['extract'](1820,k,v)) == t(1820)+13

def threshold_squared(a,b,s,case):
    a,b,s = map(Q,(a,b,s))
    alpha = a*(1800-a)
    beta = (1800-2*a)*b+36*a
    gamma = -b*b+36*b-64
    assert 0 < a < 1800 and s > 0
    assert beta*beta-4*alpha*gamma == (1800*b-36*a)**2+256*alpha
    if case == 1:
        assert alpha == s*s
        u = beta/(2*s)
        h = u*u-gamma
        assert h > 0
        l = lcm(s.denominator,u.denominator)
        return max(0,(l*h-u)/s)

    assert case == 29 and alpha == 29*s*s
    e = beta-s*s
    l = lcm(a.denominator,b.denominator,s.denominator)
    assert (l*l*e).denominator == 1
    j = ceil(l*(abs(e)+abs(gamma))/s)
    b0 = l*l*abs(gamma)+j*j+2*l*s*j
    return b0*(l*l*abs(e)+12*l*s*j)

y,w = 1,0
ws = [w]
for _ in range(8):
    y,w = 9801*y+29*1820*w,1820*y+9801*w
    assert y*y-29*w*w == 1
    ws.append(w)

for a,s,case in ((900,900,1),(60,60,29)):
    b = 429399056-a*1820**2
    assert D(1820,a*1820**2+b) == 1541373104**2
    limit = threshold_squared(a,b,s,case)
    n = next(m for m,w in enumerate(ws) if w*w > limit)
    assert all(r >= n for r,_ in new['phases'])
    print('a,b:', a,b, 'last possible m:',n-1)
print('corrected extractor verified on all 256 ordered seed representations')
