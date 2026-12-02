from fractions import Fraction
from math import prod

P = (7, 11)
M, a = 72, 25
N = prod(p*p for p in P)
X = M*N
ns = list(range(X+a, 2*X, M))
assert len(ns) == N

def bad(n, s, p):
    r = (n-s) % (p*p)
    return r != 0 and r % p == 0

def local(s, t, p):
    h = s-t
    size = p-1 if h % (p*p) == 0 else (p if h % p == 0 else 2*(p-1))
    return p*p-size

controls = [(8,14,3737), (28,14,4242), (28,126,4343), (28,28,4773)]
for s, t, expected in controls:
    assert all(sum(not (bad(n,s,p) or bad(n,t,p)) for n in range(p*p))
               == local(s,t,p) for p in P)
    assert sum(all(not (bad(n,s,p) or bad(n,t,p)) for p in P)
               for n in ns) == expected == prod(local(s,t,p) for p in P)
    for pp in ((), (7,), (11,), P):
        d = prod(pp)
        rho = prod(p*p-local(s,t,p) for p in pp)
        count = sum(all(bad(n,s,p) or bad(n,t,p) for p in pp)
                    for n in ns[:137])
        assert abs(Fraction(count)-Fraction(137*rho,d*d)) <= rho
