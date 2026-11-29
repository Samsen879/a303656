from itertools import product
from math import gcd

q, delta = 729, 27
def threshold(h0, h1):
    hb = (h0 + delta*h1) % q
    return next(t for t in range(7)
                if any((h0*b-3**t)%q == 0 and (h1*b)%gcd(hb,q) == 0
                       for b in range(q)))

assert (threshold(81,0), threshold(81,27)) == (4,5)
roots = [u for u in range(q) if u*(u-delta)%q == 0]
assert roots == list(range(0,q,27))
assert all((81+27*u)%q == 81 for u in roots)

def D(x,y):
    return (x+y)**2-(x-y)**2

for s in (0,27):
    counts = [sum(D(x,x-243)%m == D(9,729+s*x)%m == 0
                  for x in range(0,m,9))
              for m in (3**8,3**9,3**10)]
    assert counts == [81,0,0]

g = lambda z: 24*z*z + 10*z
assert (g(2)-2*g(1)+g(0))%9 != 0
for u,z in product(range(27), repeat=2):
    Q,H = u*(u-3), 1+u*z
    assert (z*g(z)*Q + (1-u*g(z))*H)%27 == 1

p,k,q=3,3,27
def vp(x):
    x%=q
    if not x:return k
    return next(j for j in range(k) if x%p**(j+1))
for delta in (0,3,9):
    for h0,h1 in product(range(q),repeat=2):
        hb=(h0+delta*h1)%q
        got=threshold(h0,h1)
        predicted=min(k,vp(h0)+max(0,vp(hb)-vp(h1)))
        assert got==predicted
print("all 2187 scalar coefficient ideals matched the formula")
