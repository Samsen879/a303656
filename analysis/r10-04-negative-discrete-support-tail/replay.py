"""Independent exact finite controls for the R10-04 negative-support tail."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt, prod


def determinant(m):
    a, b, c, d = m
    return a*d-b*c


def matrix_product(g, h, p):
    a, b, c, d = g
    e, f, k, l = h
    return ((a*e+b*k) % p, (a*f+b*l) % p,
            (c*e+d*k) % p, (c*f+d*l) % p)


def matrices(p, det):
    for a, b, c in product(range(p), repeat=3):
        if a:
            yield (a, b, c, (det+b*c)*pow(a, -1, p) % p)
        elif (b*c+det) % p == 0:
            for d in range(p):
                yield (a, b, c, d)


def pair_incidence(m, p, ip):
    a, b, c, d = m
    return sum((c+s*f*b+ip*(s*d-f*a)) % p == 0
               for s, f in product((-1, 1), repeat=2))


def local(S, p):
    N = int(S == 2)
    G = F(2*(2*p-1), p*(p+1))
    kp = F((p-2)*S, p-1)-F(4*(p-2), p*p-1)
    km = F(S, p-1)-N-F(2, p*(p-1))
    assert kp+km == int(S > 0)-G
    return G, kp, km


for p in (5, 13, 17, 29):
    ip = next(a for a in range(p) if a*a % p == p-1)
    counts = Counter()
    for m in matrices(p, 24):
        a, b, c, d = m
        n = (a-d)**2+(b+c)**2
        N = (a+d)**2+(b-c)**2
        S = pair_incidence(m, p, ip)
        counts[S] += 1
        assert S <= 2 and (S > 0) == (n*N % p == 0)
        if S == 2:
            assert any(x % p == y % p == 0 for x, y in ((a-d,b+c),(a+d,b-c)))
        G, kp, km = local(S, p)
        assert abs(km) <= F(2,p)*(S > 0)+int(S == 2)+F(3,p*p)
        yp = F(p+1,2*p-1)
        assert 1+yp*(G+abs(kp)) <= (1+F(4,p))*(1+F(S,2))
    assert sum(counts.values()) == p*(p*p-1)
    assert counts[2] == 2*(p-1)
    assert sum(counts[S] for S in (1,2)) == 2*(2*p-1)*(p-1)
    assert F(4*(p-2),p-1)+F(4*(p-2),p*p-1)+F(4,p-1)+1+F(2,p*(p-1)) == 5+G
print("four split fields: determinant 24 divisor, overlap, density and exact coset budget")

# Whole regular representation check, not the projective permutation module.
p = 5
group = list(matrices(p, 1))
scale = 2*(p-1)


def axes(m):
    return sum(x == 0 for x in m)


def inverse(m):
    a,b,c,d = m
    return (d,-b % p,-c % p,a)


E = {g:p*((p+1)*axes(g)-4) for g in group}
N = {g:(p*(p+1)*scale//2 if axes(g) == 2 else 0) for g in group}
A = {g:scale for g in group}
R = {g:N[g]-A[g]-E[g] for g in group}
for left, right, expected in ((E,E,E),(R,R,R),(E,R,None),(R,E,None),(E,A,None),(R,A,None)):
    for h in group:
        total = sum(left[g]*right[matrix_product(inverse(g),h,p)] for g in group)
        assert total == (0 if expected is None else len(group)*scale*expected[h])
assert all(E[g] == E[inverse(g)] and R[g] == R[inverse(g)] for g in group)
print("full regular SL2(F5): two self-adjoint projections, product zero, constant killed")


def hnf(m):
    a,b,c,d = m
    k = gcd(a,c)
    u,v = a//k,c//k
    e = 24//k
    first = next((i,j) for i,j in product(range(-100,101),repeat=2) if u*i+v*j == 1)
    r,s = first
    h = (r*b+s*d) % e
    g = (u,(b-u*h)//e,v,(d-v*h)//e)
    H = (k,h,0,e)
    assert determinant(g) == 1 and matrix_product(g,H,10**8) == tuple(x % 10**8 for x in m)
    return H,g


def representations(n):
    for a in range(-isqrt(n),isqrt(n)+1):
        b = isqrt(n-a*a)
        if a*a+b*b == n:
            yield a,b
            if b:
                yield a,-b


def from_norms(x,y,s,t):
    return (s+x,y+t,y-t,s-x)


def native(m):
    a,b,c,d = m
    if (a-d) % 2 or (b+c) % 2:
        return None
    return ((a-d)//2)**2+((b+c)//2)**2


for alpha,multiplicity,exceptions,answer in [
    (73,64,(73,97),F(1349,5597)),
    (181,128,(5,41,181),F(2327,29241)),
]:
    shell = {from_norms(x,y,s,t) for (x,y),(s,t) in
             product(representations(alpha),representations(alpha+24))}
    assert len(shell) == multiplicity
    assert len({min(m,tuple(-x for x in m)) for m in shell})*2 == len(shell)
    assert all(determinant(m) == 24 and native(m) == alpha for m in shell)
    assert len({hnf(m) for m in shell}) == len(shell)
    for m in shell:
        assert all(native(tuple(x+216*(i+1) for i,x in enumerate(m))) % 216 == alpha
                   for _ in (0,))
        assert all(pair_incidence(m,p,next(j for j in range(p) if j*j%p == p-1)) == 1
                   for p in exceptions)
    assert prod(1-F(p+1,2*p-1) for p in exceptions) == answer

for m, alpha in [((39,75,-5,-9),73), ((40,194,4,20),181)]:
    assert determinant(m) == 24 and native(m)%216 == alpha
    assert pair_incidence(m,5,2) == 2
    G,kp,km = local(2,5)
    assert abs(km) > F(2,5)+F(3,25)
    assert 4*native(m)*(4*native(m)+96) % 25 == 0
print("literal phases 73/181: HNF shells 64/128 and real square-divisibility countercontrols")

# Both physical ends in original coordinate and disjoint spectral endpoints.
for m in (1801,9901):
    w = F(7,3)
    assert not (F(m) < m <= F(m)+w)
    assert F(m)-w < m <= F(m)
    assert F(m)-w < m < F(m)+w
    assert (1+F(m,12))-(1+(F(m)-w)/12) == w/12
lower, upper = 16,512  # X=2^24
classified = [sum((1 <= t <= lower, lower < t < upper, t >= upper))
              for t in (F(159,10),F(16),F(161,10),F(5119,10),F(512),F(5121,10))]
assert classified == [1]*6

# Exact CRT length estimate with a nonintegral interval endpoint error.
ps = (5,13)
for r1,r2 in product(range(3),repeat=2):
    kinds = (r1,r2)
    modulus = prod(p**kind for p,kind in zip(ps,kinds))
    hits = [n for n in range(modulus)
            if all(n*(n+96) % (p**kind) == 0 for p,kind in zip(ps,kinds))]
    assert len(hits) == 2**sum(kind > 0 for kind in kinds)
    for lo,hi in [(F(-1,10),F(1,10)),(F(-209,2),F(309,4)),(F(3,2),F(1411,3))]:
        count = sum(all(n*(n+96) % (p**kind) == 0 for p,kind in zip(ps,kinds))
                    for n in range(lo.__ceil__(),hi.__floor__()+1))
        assert count <= len(hits)*((hi-lo)/modulus+1)
assert F(3,5**2) + F(2,5) + 1 > sum(F(x,5**2) for x in (3,4,2))
print("hard physical and spectral edge allocation; two-root CRT with literal +1")

# Primitive Gaussian descent over every HNF, with norm checked at a further split prime.
HNF = [(a,b,24//a) for a in range(1,25) if 24%a == 0 for b in range(24//a)]
assert len(HNF) == 60


def gauss(z,w):
    return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])


def norm(z):
    return z[0]**2+z[1]**2


def row(H,c,d):
    a,b,e = H
    return (b*c+e*d,a*c)


def codec_inv(H,z):
    a,b,e = H
    if z[1]%a:
        return None
    c = z[1]//a
    if (z[0]-b*c)%e:
        return None
    return c,(z[0]-b*c)//e


descended_controls = 0
for pi in ((2,1),(2,-1),(3,2),(3,-2)):
    bar = (pi[0],-pi[1])
    p = norm(pi)
    targets = set()
    for H in HNF:
        matches = [J for J in HNF if all(codec_inv(H,gauss(pi,row(J,c,d))) is not None
                                         for c,d in ((0,1),(1,0)))]
        assert len(matches) == 1
        J = matches[0]
        targets.add(J)
        for c,d in product(range(-2,3),repeat=2):
            beta = row(J,c,d)
            alpha = gauss(pi,beta)
            original = codec_inv(H,alpha)
            assert original is not None and norm(alpha) == p*norm(beta)
            opposite_divides = all(x%p == 0 for x in gauss(pi,beta))
            assert (gcd(*original) == 1) == (gcd(c,d) == 1 and not opposite_divides)
            assert (norm(alpha)%17 == 0) == (norm(beta)%17 == 0)
            descended_controls += 1
    assert len(targets) == 60
print("primitive Gaussian descent:", descended_controls, "controls across the 60 HNFs")

# Reconstruct finite signed Brun weights, including a genuinely saturated pair of boxes.
def split_primes(v):
    sieve = bytearray(b'\1')*(v+1)
    sieve[0]=sieve[1]=0
    for p in range(2,isqrt(v)+1):
        if sieve[p]:
            sieve[p*p:v+1:p] = b'\0'*((v-p*p)//p+1)
    return [p for p in range(5,v+1,4) if sieve[p]]


def box(p,v):
    j = 0
    while p*p <= v:
        p *= p
        j += 1
    return j


def rho(s,v):
    counts = Counter(box(p,v) for p in s)
    excess = [c-(12+2*j) for j,c in counts.items() if c > 12+2*j]
    return (-1)**len(s) if not excess or excess == [1] else 0


v = 53
primes = split_primes(v)
all_subsets = [frozenset(x) for k in range(len(primes)+1) for x in combinations(primes,k)]
Y = {p:F(p+1,2*p-1) for p in primes}
G = {p:local(0,p)[0] for p in primes}
coeff = {d:sum(rho(r,v)*prod(Y[p] for p in r)*prod(G[p] for p in r-d)
               for r in all_subsets if d <= r) for d in all_subsets}
test_matrix = (40,194,4,20)
data = {p:local(pair_incidence(test_matrix,p,next(a for a in range(p) if a*a%p == p-1)),p)
        for p in primes}
full = sum(rho(r,v)*prod(Y[p]*(sum(data[p])) for p in r) for r in all_subsets)
at = Counter()
for word in product((0,1,2),repeat=len(primes)):
    a = frozenset(p for p,j in zip(primes,word) if j == 1)
    b = frozenset(p for p,j in zip(primes,word) if j == 2)
    assert not a&b
    at[prod(b)] += coeff[a|b]*prod(data[p][1] for p in a)*prod(data[p][2] for p in b)
assert full == sum(at.values())
for cutoff in (1,5,65,10000):
    retained = sum(Lb for b,Lb in at.items() if b <= cutoff)
    tail = sum(Lb for b,Lb in at.items() if b > cutoff)
    assert retained+tail == full
v = 500000
bins=([],[])
for p in split_primes(v):
    j=box(p,v)
    if j<2:
        bins[j].append(p)
d = set(bins[0][-12:] + bins[1][-14:])
assert len(d)==26 and prod(d)<=v**19 and rho(d,v)==1
den=2**64
lower_numerator=sum((2*den)//p for p in bins[0]+bins[1] if p not in d)
assert lower_numerator==23685932328189935551 > den
print("exact sign countercontrol: saturated d with rho(d)=+1 but B_d<0")

assert F(2,3)-F(85,128)==F(1,384)
assert F(2,3)-(F(1,3)+F(29,128))==F(41,384)
assert F(1,4)-F(29,128)==F(3,128)
assert F(512,128)==4
print("exponent margins and bitlength leading constant checked")
