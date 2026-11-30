from itertools import permutations
from math import isqrt, prod
from runpy import run_path

v = run_path("verify.py")
R, M, pell = (v[k] for k in ("R", "M", "pell"))
p = 839
assert all(p % d for d in range(2, isqrt(p)+1))
W = lambda z: 100*z**4 + 36*z*z + 5

start = (u, z) = pell(2*R, p)
g, h = pell(2*M, p)
roots = []
for k in range(p+1):
    if W(z) % p == 0:
        roots.append(k)
    u, z = (u*g+250*z*h) % p, (u*h+z*g) % p
    if (u, z) == start:
        break
assert (k+1, roots) == (419, [36, 55])

def resultant(a, b, q):
    def times_V(c):
        return [-48576*c[3] % q, c[0], (c[1]-352*c[3]) % q, c[2]]
    c, d = [2,0,0,0], [0,1,0,0]
    for _ in range(a):
        c, d = d, [(x-y) % q for x,y in zip(times_V(d), c)]
    c = [-x % q for x in c]
    c[0] = (c[0] + 2*pell(2*abs(R*a+M*b), q)[0]) % q
    cols = [c]
    for _ in range(3):
        cols.append(times_V(cols[-1]))
    return sum(
        (-1)**sum(s[i] > s[j] for i in range(4) for j in range(i+1,4))
        * prod(cols[j][s[j]] for j in range(4))
        for s in permutations(range(4))
    ) % q

assert (12*36-13) % 419 == (12*23081-13) % 419 == 0
assert resultant(12, 13, p*p) == 0
assert resultant(12, 14, p) == 381
for k, e, unit in [(36, 1, 397), (23081, 2, 119)]:
    q = p**(e+1)
    z = pell(2*(R+M*k), q)[1]
    assert W(z) % q == p**e * unit
assert 14080**2+11*14240**2==2**10*3*5**5*11*23
