from bisect import bisect_left as rank
from fractions import Fraction as Q
from math import gcd, isqrt, lcm

def ceildiv(x, d):
    return -((-x)//d)

def count(m, A, n, B, L, U):
    assert m > 0 and n > 0
    if L > U:
        return 0
    d = gcd(m, n)
    M, N = m//d, n//d

    def buckets(table, modulus):
        out = {}
        for x in {a % modulus for a in table}:
            a, r = divmod(x, d)
            out.setdefault(r, []).append(a)
        return out

    left, right = buckets(A, m), buckets(B, n)
    total = 0
    for r in left.keys() & right.keys():
        lo, hi = ceildiv(L-r, d), (U-r)//d
        if lo > hi:
            continue
        arow, brow = left[r], right[r]
        full, tail = divmod(hi-lo+1, M*N)
        total += full*len(arow)*len(brow)
        if not tail:
            continue
        lo = hi-tail+1
        inv = pow(M, -1, N) if N > 1 else 0
        ranks = sorted(inv*b % N for b in brow)
        for a in arow:
            first, last = ceildiv(lo-a, M), (hi-a)//M
            if first <= last:
                start = (first+inv*a) % N
                end = start+last-first+1
                total += rank(ranks, min(N, end))-rank(ranks, start)
                if end > N:
                    total += rank(ranks, end-N)
    return total

R0 = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M0 = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
BETA = (39480499, 2496966)
assert BETA[0]**2-250*BETA[1]**2 == 1

def mul(a, b, m):
    x, y = a
    u, v = b
    return (x*u+250*y*v) % m, (x*v+y*u) % m

def pell(e, m):
    a, b = (1, 0), BETA
    while e:
        if e & 1:
            a = mul(a, b, m)
        b, e = mul(b, b, m), e//2
    return a

def W(z):
    return 100*z**4+36*z*z+5

def row(p):
    assert p > 5 and all(p % d for d in range(2, isqrt(p)+1))
    state = origin = pell(2*R0, p)
    step = pell(2*M0, p)
    chi = 1 if pow(250, (p-1)//2, p) == 1 else -1
    roots = []
    for k in range(p-chi):
        if W(state[1]) % p == 0:
            roots.append(k)
        state = mul(state, step, p)
        if state == origin:
            T = k+1
            break
    else:
        raise AssertionError(p)
    assert (p-chi) % T == 0 and gcd(p, T) == 1

    m = p*p
    stepT = pell(2*M0*T, m)
    assert tuple(a % p for a in stepT) == (1, 0)
    lifts = []
    for s in roots:
        at = pell(2*(R0+M0*s), m)
        V0 = W(at[1]) % m
        V1 = W(mul(at, stepT, m)[1]) % m
        assert V0 % p == V1 % p == 0
        slope = ((V1-V0)//p) % p
        a = s+T*((-(V0//p)*pow(slope, -1, p)) % p)
        assert W(pell(2*(R0+M0*a), m)[1]) % m == 0
        lifts.append(a)
    return T, roots, lifts

def weighted(p, q, left, right, L, U):
    m, A, Ap = left
    n, B, _ = right
    t = p*m
    a, b, j = (count(1, [0], s, C, L, U)
               for s, C in ((m,A), (n,B), (t,Ap)))
    ab = count(m, A, n, B, L, U)
    jb = count(t, Ap, n, B, L, U)
    bp, bq = Q(p,p+1), Q(q,q+1)
    return (a,b,j,ab,jb), U-L+1-a-bq*b+bq*ab+bp*j-bp*bq*jb

assert count(6,[0,2],2,[0],-13,-3) == 4  # right quotient modulus one
assert count(1,[0,2],1,[0],-9,-5) == 5  # deduplication
assert count(1,[0],1,[0],-5,-9) == 0    # reversed interval

L, U = -332904757, 333015868
rows = {p: row(p) for p in (25799,51599,839,45307)}
assert rows == {
    25799: (12899,[3794,6042,11195,11540],
                  [199254647,284261305,248046066,235469886]),
    51599: (25799,[17502,25190],[50041763,592834612]),
    839: (419,[36,55],[23081,47402]),
    45307: (839,[408,438],[23859051,22635819]),
}
for p, q, want, weight in (
    (25799,51599,(206503,51624,8,16,0),Q(4293523279799,6450)),
    (839,45307,(3178620,1587416,3790,7580,0),Q(629078282512903,951468)),
):
    m, A, Ap = rows[p]
    n, B, Bq = rows[q]
    assert n == p and lcm(m,n) == lcm(p*m,n)
    assert gcd(q,lcm(p*m,n)) == 1
    assert not ({a % p for a in Ap} & set(B))
    assert weighted(p,q,rows[p],rows[q],L,U) == (want,weight)
    assert count(m,A,q*n,Bq,L,U) == 0  # the other row's lift also misses here

P = 332781301
assert lcm(12899,25799) == P
_, score = weighted(25799,51599,rows[25799],rows[51599],0,P-1)
assert score/P == Q(2860809947697,2861919188600)
print("Four frozen rows and both signed contractions verified")

# Compare the compressed computation with direct counting on small cases.
checks = 0
for m in range(1, 13):
    for n in range(1, 13):
        for i in range(20):
            for j in range(8):
                A = {a for a in range(m) if (a*a + 13*i + a*j) % 11 < 5}
                B = {b for b in range(n) if (b*b + 11*j + b*i) % 7 < 3}
                lo = -70 + 7*i - j
                hi = lo + (17*i + 23*j) % 300 - 20
                want = sum(x % m in A and x % n in B for x in range(lo, hi + 1))
                assert count(m, A, n, B, lo, hi) == want
                checks += 1
assert checks == 23040
print(f"{checks} direct signed-window comparisons passed")
