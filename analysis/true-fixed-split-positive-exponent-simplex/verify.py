from collections import Counter
from itertools import product
from math import gcd, isqrt, lcm, prod

def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))

X, J, B = 2**40, 432, 220
s, t = 3**3 + 5**3, 3**15 + 5**3
D, h = J//4, (t-s)//4
x, y, q, w = 31, 20047, 571, 2131
L, Q = x*y, q*w
m = L*Q
ps = (x, y, q, w)
assert X//2 < m <= 2*X and L < Q and X < Q*Q
assert B % 216 == 4 and (B-s) % 16 == (B-t) % 16 == 4
assert len(set(ps)) == 4
assert all(prime(p) and p % 12 == 7 and gcd(p,J*h) == 1 for p in ps)

def hits(s, t, lo, hi):
    v0 = ((B-s)//4)*pow(L,-1,D) % D
    k = (((t-s)//4)*pow(L,-1,Q)-v0)*pow(D,-1,Q) % Q
    a = s + 4*L*(v0 + D*k)
    f = lambda e: (e-a)//(J*m)
    n = a + J*m*(f(lo)+1)
    # Independent CRT in the fibre n = B + J*j.
    ia = (s-B)*pow(J,-1,L) % L
    ib = (t-B)*pow(J,-1,Q) % Q
    raw = B + J*(ia + L*((ib-ia)*pow(L,-1,Q) % Q))
    assert (a-raw) % (J*m) == 0
    assert n % J == B and (n-s) % L == (n-t) % Q == 0
    return f(hi)-f(lo), n

cnt, n = hits(s,t,X,2*X)
rev, _ = hits(t,s,X,2*X)
assert (cnt,n,rev) == (1,1734593377756,0) and n > t
assert hits(s,t,X,n)[0] == 1 and hits(s,t,n,2*X)[0] == 0
print("window", m, (2*X-B)//J-(X-B)//J, cnt, n, rev)

divs = [prod(p for p,b in zip(ps,bits) if b)
        for bits in product((0,1),repeat=4)]
def support(Z):
    return sorted((a,b) for a in divs for b in divs
                  if max(a,b) <= Z and lcm(a,b) == m)
assert support(Q-1) == [] and support(Q) == [(L,Q),(Q,L)]
print("cutoff", Q-1, support(Q-1), Q, support(Q))

ys = [z for z in range(18007,38000,12)
      if prime(z) and gcd(z,J*h) == 1 and X//2 < x*z*Q <= 2*X]
seen = {}
for z in ys:
    if z % q in seen:
        z1, z2 = seen[z % q], z
        break
    seen[z % q] = z
assert z1 % Q != z2 % Q and Counter(z % q for z in (z1,z2)) == {426:2}
k = h*pow(D,-1,Q) % Q
phases = [w*k*pow(x*z,-1,Q) % Q for z in (z1,z2)]
assert phases == [w*(k*pow(x*z,-1,q) % q) for z in (z1,z2)]
assert phases[0] == phases[1]
print("collision", len(ys), q, z1, z2, z1 % q)

P = [31,43,67]
counts = Counter((pow(u,-1,Q)-pow(v,-1,Q)) % Q for u,v in product(P,repeat=2))
energy = sum(c*c for c in counts.values())
assert (counts[0], energy) == (3,15)
print("energy", counts[0], energy)

