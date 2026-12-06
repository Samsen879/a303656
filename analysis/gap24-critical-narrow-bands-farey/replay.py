from collections import Counter, defaultdict
from fractions import Fraction as F
from math import ceil, floor, gcd, isqrt, prod

V = 337
X, H = V**96, V**64
ANCHORS = (29, 37)
P_SHARED, E0 = 13, 1080
PRIMES = [p for p in range(5, V+1, 4)
          if all(p % d for d in range(2, isqrt(p)+1))]
BINS = defaultdict(list)
for p in PRIMES:
    k = 0
    while p**(2**(k+1)) <= V:
        k += 1
    BINS[k].append(p)


def spacing_control():
    t, q = 2200, 29
    lo, hi = F(1, 11), F(1, 11)+F(5, t)
    multiplicities = defaultdict(list)
    ordinary, private_multiple = Counter(), Counter()
    for pivot in range(t//2, t+1):
        if pivot % q == 0:
            continue
        for h in range(ceil(lo*pivot), floor(hi*pivot)+1):
            k = gcd(pivot, h)
            multiplicities[F(h, pivot)].append(k)
            if h % q:
                ordinary[k] += 1
            else:
                assert gcd(h, q*pivot) == q*gcd(h//q, pivot)
                private_multiple[k] += 1
    reconstructed = Counter()
    by_dyad = defaultdict(set)
    for rational, repeated in multiplicities.items():
        reconstructed.update(repeated)
        assert sorted(repeated) == [
            k for k in range(1, t//rational.denominator+1)
            if t//2 <= k*rational.denominator and k*rational.denominator % q
        ]
        d0 = 2**(rational.denominator.bit_length()-1)
        by_dyad[d0].add(rational)
    assert reconstructed == ordinary+private_multiple
    assert len(multiplicities[lo]) > 50  # zero-width rational center retains repeats
    for d0, fractions in by_dyad.items():
        ordered = sorted(fractions)
        assert all(b-a >= F(1, 4*d0*d0) for a,b in zip(ordered, ordered[1:]))
        assert len(ordered) <= 1+4*(hi-lo)*d0*d0


def atom_control():
    lo, hi = F(-17, 2), F(71)
    integers = [n for n in range(-30, 118) if lo < n <= hi]
    cells_lo, cells_hi = integers[0]-F(1,2), integers[-1]+F(1,2)
    assert abs(lo-cells_lo)+abs(hi-cells_hi) <= 2
    m, h = 108, 11
    included = Counter(-h*n % m for n in integers)
    excluded = Counter(-h*n % m for n in integers if n != hi)
    assert included-excluded == {-h*int(hi) % m: 1}


def top(k):
    return 11+216*k, 8+216*k


def norm(k, j):
    s, t = top(k)
    return s*s+t*t+(2+j*s)**2+(2+j*t)**2-12


def anchor_weight(k, j, q):
    a = sum(v*v for v in top(k))
    roots = {p: sum(norm(k,u)*(norm(k,u)+24) % p == 0 for u in range(p))
             for p in PRIMES}
    assert all(roots[p] == 4-2*(a % p == 0)-((a-6) % p == 0)-((a+6) % p == 0)
               for p in PRIMES)
    y = {p: F(p+1, 2*p-1) for p in PRIMES}
    variables = {p: y[p]*F(roots[p],p) for p in PRIMES}
    upper, correction = {}, {}
    for k0, primes in BINS.items():
        marked = int(q in primes)
        cap = 13+2*k0-marked
        e = [F(1)]+[F(0)]*cap
        for p in primes:
            if p != q:
                for i in range(cap,0,-1):
                    e[i] += variables[p]*e[i-1]
        upper[k0] = sum((-1)**(i+marked)*e[i] for i in range(cap))
        correction[k0] = e[cap]
    brun = prod(upper.values())-sum(
        value*prod(v for k0,v in upper.items() if k0 != i)
        for i,value in correction.items()
    )
    assert brun < 0 and norm(k,j) % q == 0
    return -y[q]*brun*(1-F(roots[q],q))


def choose(j, q, other, target):
    k, stride = 3, 5
    at_p = next(r for r in range(P_SHARED) if top(r)[0] % P_SHARED == 0)
    at_q = next(r for r in range(q) if norm(r,j) % q == 0 and top(r)[0] % q)
    for residue, modulus in ((at_p,P_SHARED),(at_q,q),(0,other)):
        k += stride*((residue-k)*pow(stride,-1,modulus) % modulus)
        stride *= modulus
    lo, hi = 0, 1
    while norm(k+hi*stride,j) <= target:
        hi *= 2
    while hi-lo > 1:
        mid = (lo+hi)//2
        if norm(k+mid*stride,j) <= target:
            lo = mid
        else:
            hi = mid
    return k+lo*stride


def native(phase, j, k, q):
    s,t = top(k)
    z,w = 2+j*s, 2+j*t
    a,m = s*s+t*t, norm(k,j)
    assert s*w-t*z == 6 and gcd(s,t) == 1
    assert F(X,10**6) <= a <= F(X,1000)
    assert (m % 216,m % 5,m % q) == (phase,3,0)
    assert m == (s-w)**2+(t+z)**2 and m+24 == (s+w)**2+(t-z)**2
    assert anchor_weight(k,j,q) > 0
    z0 = z % E0
    zeta = (z-z0)//E0
    assert zeta % s == (-6*pow(t,-1,s)-z0)*pow(E0,-1,s) % s
    roots_q = set()
    for zq in range(q):
        wq = (6+t*zq)*pow(s,-1,q) % q
        mq = a+zq*zq+wq*wq-12
        if mq*(mq+24) % q == 0:
            roots_q.add((zq-z0)*pow(E0,-1,q) % q)
    assert zeta % q in roots_q and len(roots_q) <= 4
    miss_q = next(r for r in range(q) if r not in roots_q)
    wrong = zeta + s*((miss_q-zeta)*pow(s,-1,q) % q)
    assert (wrong-zeta) % s == 0 and wrong % q == miss_q
    a0 = a+F(36,a)-12
    displacement = F((s*z+t*w)**2,a)
    assert displacement == m-a0 and a0+H < m-H
    def disk(endpoint):
        return int(displacement <= endpoint-a0)
    assert disk(m)-disk(m-H) == 1 and disk(m+H)-disk(m) == 0
    return s,m,zeta,wrong


def verify_band(pivot, q, d, zeta, wrong):
    modulus = q*pivot
    lo = F(1,V**16)
    hi = lo+F(V**6,q*V**48)
    first,last = ceil(lo*modulus),floor(hi*modulus)
    assert 0 < first < last < modulus//2
    quotient = pivot//d
    deleted = last//quotient-(first-1)//quotient
    assert last-first+1-deleted > V**6//10**5
    h = next(h for h in range(first,first+4) if h % q and h % quotient)
    hp = next(h for h in range(first,first+2*q) if h % q == 0 and h % quotient)
    assert lo <= F(h,modulus) <= hi and lo <= F(hp,modulus) <= hi
    assert gcd(hp,q*pivot) == q*gcd(hp//q,pivot)
    assert h*(wrong-zeta) % modulus != 0
    assert hp*(wrong-zeta) % modulus == 0


def fixture(phase):
    j = {73:370,181:100}[phase]
    k = choose(j,29,37,X//2)
    left,m1,z1,bad1 = native(phase,j,k,29)
    k = choose(j,37,29,m1+H//2)
    right,m2,z2,bad2 = native(phase,j,k,37)
    assert gcd(left*right,29*37) == 1 and left != right
    assert F(49,100)*H < m2-m1 < F(51,100)*H
    d = gcd(left,right)
    assert d % P_SHARED == 0
    verify_band(left,29,d,z1,bad1)
    verify_band(right,37,d,z2,bad2)
    print(f'phase {phase}: native critical bin, private-anchor modes and both atoms')


spacing_control()
atom_control()
fixture(73)
fixture(181)
assert F(7,12)+F(1,16)+F(1,2*87) < F(2,3)
assert F(7,12)+F(2,87) < F(2,3)
print('PASS: Farey weighted spacing and critical complementary band controls')
