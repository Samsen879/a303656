# Three true positive minima and a cover-cost bound at cutoff 883

**Ranks 7 and 14 are both attained with all 44,460 original valuation entries preserved.** Together with [#127](https://github.com/Samsen879/a303656/pull/127), the three positive outcomes have exact certificates. The new targets stay in the 570-row window and satisfy \(0<n_7-N<10^{-92}N\) and \(0<n_{14}-N<10^{-89}N\). Both have exact two-square witnesses with coordinate gcd \(21\). For \(n_{14}\), rank 7 is excluded by \(v_{887}=1\). The old table excludes every other row below rank 14. [Fixed phase and table convention in #127](https://github.com/Samsen879/a303656/pull/127/files)

**Infinity remains open.** A cost-aware CRT construction produced a same-table target in the native window with exact odd-valuation exclusions for **135 of the 198 old-panel survivors**. The stronger result is a budget obstruction valid for **all** new inert primes. Let \(W\) be the integer width of the window below the next shift, and let \(M=\prod_{p\le883,\ p\equiv3\ (4)}p^{\max_i v_p(N-S_i)}\). Any full cover using one residue class per new prime has coarse stride
\[
D=M\prod q>10^{54}W.
\]
With \(D\le W\), even an optimistic capacity count covers at most **149 of 198**. The naive choice of one distinct new prime per survivor requires at least a 787-digit stride, against a 260-digit window width.

The bound credits actual overlaps. For example, primes \(19927,5167,1171\) have maximum classes of sizes \(10,8,7\). For primes above \(10^6\), the replay strips smaller prime factors from shift differences and uses GCD splitting to recover every possible overlap of size at least three. It then charges each overlap a lower bound on its prime cost. The final knapsack ignores intersections, so its capacity bound is optimistic. In checking coarse coverage, redundant duplicate supports can be dropped, and a minimal cover uses at most one prime per necessary row. Each small-prime capacity therefore needs only the 198 cheapest entries of that size. Any large prime whose chosen class contains three or more survivors appears in the support-block scan from each of those survivors. Replacing those primes by the certified lower costs (and ignoring overlaps among distinct supports) makes the relaxed capacity no smaller than actual coverage. **The weak point is placement:** a stride larger than \(W\) loses the uniform CRT guarantee, while a particular residue class may still hit the window.

### Exact replay

The first part verifies the two true minima and the 135-row partial exclusion. The second part verifies the all-prime budget bound. It uses only the Python standard library.

```python
from collections import defaultdict
from itertools import combinations
from math import gcd, isqrt, prod

N = 3**540 + 5**270 + 7986363
S = sorted(3**(5+18*u) + 5**(200+9*v)
           for u in range(30) for v in range(19))
L = S[-1] + 1
TOP = min(3**545 + 5**200, 3**5 + 5**371)
W = TOP-L
assert len(S) == len(set(S)) == 570 and L <= N < TOP
assert (S[6], S[13]) == (3**113+5**200, 3**239+5**200)

B = 10**6
flag = bytearray(b"\1")*(B+1)
flag[:2] = b"\0\0"
for p in range(2, isqrt(B)+1):
    if flag[p]:
        flag[p*p::p] = b"\0"*len(flag[p*p::p])
primes = [p for p, f in enumerate(flag) if f]
P = [p for p in primes if p <= 883 and p % 4 == 3]

def val(r, p):
    e = 0
    while r % p == 0:
        r //= p
        e += 1
    return e

def table(n):
    return [[val(n-s,p) for s in S] for p in P]

T = table(N)
E = [max(row) for row in T]
U = [i for i in range(570) if all(row[i] % 2 == 0 for row in T)]
assert len(P) == 78 and len(U) == 198
assert [i+1 for i in U if i < 19] == [7, 14, 19]

def crt(x, D, a, q):
    return x+D*((a-x)*pow(D,-1,q) % q), D*q

fixed = {331,443,463,503,523,563,571,587,599,607,647,659}
certs = [
    (7, 5343183,
     510006294652314638045334351785008788074689825012297648277871046016764280927143859693890902903528247254814219545994501501254487044,
     426555791266389183990407439052933158350285745301258128542933418197011309936236533377845989352039571704738163890501714254140422789),
    (14, 9877044,
     650173812540191844554009493240636765120033383645749151622360032921055029689379275698237477830617022505429293964538220328093915705,
     139033366983722407294761579945012304032209613373800772930479999817571462026089674211836888177238423240341987065480512462815315172),
]
for rank, j, a, b in certs:
    c, D = N % 8, 8
    for p,e in zip(P,E):
        q = p**(e + (p in fixed))
        if q > 1:
            c,D = crt(c,D,N,q)
    if rank == 14:
        c,D = crt(c,D,S[6],887)
    n = N + (c-N) % D + j*D
    assert N < n < TOP and table(n) == T
    assert 10**(92 if rank == 7 else 89)*(n-N) < N
    assert n == S[rank-1]+a*a+b*b and gcd(a,b) == 21
    if rank == 14:
        assert flag[887] and 887 % 4 == 3 and val(n-S[6],887) == 1

partial = 3986581515945046019980668761362641508399495149167338279697265568162909137782032401293538633315905613878401403685086043315136673844851127138524253785416383077050337750920375517683732582537469128373515617143617704209539959310776485563881832174464046741904123485
assert N < partial < TOP and table(partial) == T
Q = [q for q in primes if 883 < q <= 100000 and q % 4 == 3]
hits = [next((q for q in Q if (partial-S[i]) % q == 0
              and (partial-S[i]) % (q*q)), 0) for i in U]
assert sum(q > 0 for q in hits) == 135 and max(hits) == 70439

# Each remaining factor of A[i][j] is greater than B.
X = [S[i] for i in U]
r = len(X)
A = [[abs(x-y) for y in X] for x in X]
cheap = defaultdict(list)
for p in primes:
    groups = defaultdict(list)
    for i,x in enumerate(X):
        groups[x % p].append(i)
    if p > 883 and p % 4 == 3:
        w = max(map(len,groups.values()))
        if len(cheap[w]) < r:
            cheap[w].append(p)
    for group in groups.values():
        for i,j in combinations(group,2):
            d = A[i][j]
            while d % p == 0:
                d //= p
            A[i][j] = A[j][i] = d

def strip(x,g):
    while (d := gcd(x,g)) > 1:
        x //= d
    return x

# For each anchor, all prime factors of a block have the same support.
large = {}
for i,row in enumerate(A):
    blocks = []
    for j,x in enumerate(row):
        if j == i or x == 1:
            continue
        new = []
        for b,mask in blocks:
            g = gcd(b,x)
            if g == 1:
                new.append((b,mask))
            else:
                tail = strip(b,g)
                if tail > 1:
                    new.append((tail,mask))
                new.append((b//tail, mask | (1<<j)))
                x = strip(x,g)
        if x > 1:
            new.append((x,1<<j))
        blocks = new
    for b,mask in blocks:
        if mask.bit_count() >= 2:
            mask |= 1<<i
            large[mask] = gcd(large.get(mask,b),b)
assert len(large) == 358 and all(b > B for b in large.values())

def price(b):
    # With every prime factor > B, this small a block is itself prime.
    if b < (B+1)**2:
        return b if b % 4 == 3 else None
    if b % 4 == 1:
        for a in (2,3,5,7,11,13,17,19,23,29,31):
            t = pow(a,(b-1)//4,b)
            if (t*t+1) % b == 0:
                return None
    return B+1

# One package per large support of size >= 3 is enough in the relaxation.
# All smaller large-prime classes are credited with capacity two.
opts = [(p,w) for w,ps in cheap.items() for p in ps]
opts += [(B+1,2)]*r
opts += [(q,mask.bit_count()) for mask,b in large.items()
         if (q := price(b)) is not None]
dp = [1] + [None]*r
for q,w in opts:
    for k in range(r-1,-1,-1):
        if dp[k] is not None:
            j = min(r,k+w)
            y = dp[k]*q
            if dp[j] is None or y < dp[j]:
                dp[j] = y

M = prod(p**e for p,e in zip(P,E))
assert max(k for k,d in enumerate(dp) if d and M*d <= W) == 149
assert M*dp[r] > 10**54*W
ps = [p for p in primes if p > 883 and p % 4 == 3]
assert M*prod(ps[:43]) <= W < M*prod(ps[:44])
assert len(str(M*prod(ps[:r]))) == 787
```
