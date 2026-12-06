from fractions import Fraction
from itertools import product
from math import gcd, isqrt, lcm, prod

X, J, B = 2**36, 432, 220
s, t = 3**3 + 5**3, 3**5 + 5**5
h, c = (t-s)//4, 7*19
F, D = J*c, J*c//4

def prime(p):
    return p > 1 and all(p % d for d in range(2, isqrt(p)+1))

def crt(a, d, b, e):
    return a + d*((b-a)*pow(d, -1, e) % e)

def low(ds, dt):
    return crt(crt(B, J, s, ds), J*ds, t, dt)

def count(a, d, l, r):
    return (r-a)//d - (l-a)//d

def route(L, Q, Bc, l, r, exact=True):
    v0 = ((Bc-s)//4)*pow(L, -1, D) % D
    k = (h*pow(L, -1, Q)-v0)*pow(D, -1, Q) % Q
    a = s + 4*L*(D*k + v0*exact)
    period = F*L*Q
    return count(a, period, l, r), a + period*((l-a)//period+1)

assert B%216 == 4 and (B-s)%16 == (B-t)%16 == 4 and gcd(h,c) == 1
A, A_swap = low(7,19), low(19,7)
N, Nc = count(B,J,X,2*X), count(A,F,X,2*X)
print("fibre", A, A_swap, N, Nc, Fraction(Nc)-Fraction(N,c))

for ps, n, common in [
    ((43,619,31,379), 95245527676, ()),
    ((379,547,31,67), 71950049932, (67,)),
]:
    x,y,q,w = ps
    L,Q = x*y,q*w
    m = c*L*Q
    assert len(set(ps+(7,19))) == 6
    assert all(prime(p) and p%12 == 7 and gcd(p,F) == 1 for p in ps)
    assert tuple(p for p in ps if h%p == 0) == common
    assert X//2 < m <= 2*X and L >= Q
    raw = crt(crt(A,F,s,L), F*L, t,Q)
    assert route(L,Q,A,X,2*X) == (1,n)
    assert count(raw,J*m,X,2*X) == 1 and (n-raw)%(J*m) == 0
    assert route(L,Q,A_swap,X,2*X)[0] == 0
    assert route(L,Q,A,n-1,n)[0] == 1
    assert route(L,Q,A,n,2*X)[0] == 0
    assert route(L,Q,A,n-1,n,False)[0] == 0
    if common:
        p = common[0]
        moved = crt(crt(A,F,s,L*p), F*L*p, t,Q//p)
        assert (moved-raw)%(J*m) == 0

    ds = [prod(p for p,b in zip(ps+(7,19),bits) if b)
          for bits in product((0,1),repeat=6)]
    levels = [max(d,e) for d in ds for e in ds if lcm(d,e) == m]
    Z = min(v for v in levels if v > isqrt(X))
    before, after = sum(v<Z for v in levels), sum(v<=Z for v in levels)
    assert Z-1 > isqrt(X) and after > before
    print("route", m, n, Q//gcd(Q,h), Z, before, after)

