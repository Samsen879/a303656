from collections import Counter, defaultdict
from itertools import combinations
from math import gcd, isqrt, prod

N = 3**540 + 5**270 + 7986363
S = sorted(3**(5+18*u) + 5**(200+9*v)
           for u in range(30) for v in range(19))
L = S[-1]+1
top = min(3**545+5**200, 3**5+5**371)
W = top-L
assert len(S) == len(set(S)) == 570 and L <= N < top and N % 8 == 5

B = 10**6
f = bytearray(b"\1")*(B+1)
f[:2] = b"\0\0"
for p in range(2,isqrt(B)+1):
    if f[p]:
        f[p*p::p] = b"\0"*len(f[p*p::p])
primes = [p for p in range(2,B+1) if f[p]]
P = [p for p in primes if p <= 883 and p % 4 == 3]

def val(x,p):
    assert x
    e = 0
    while x % p == 0:
        x //= p
        e += 1
    return e

def table(n):
    return [[val(n-s,p) for s in S] for p in P]

T = table(N)
E = list(map(max,T))
I = [i for i in range(570) if all(row[i] % 2 == 0 for row in T)]
M = prod(p**e for p,e in zip(P,E))
G = M*prod(P)
assert len(P) == 78 and len(I) == 198 and G % 8 == 1

# G is the universal all-multiples period, not the smaller step
# used with an exact chosen coefficient in #146.
G0 = prod(p**max(e,1) for p,e in zip(P,E))
inside = N+226*G0
assert inside < top and inside%8==3 and table(inside)==T
shifted = N+226*G
assert shifted > top and shifted % 8 == 7 and table(shifted) == T
assert all((shifted-s) % 4 == 3 for s in S)

# In-window rank-7 control from #129.
a = 510006294652314638045334351785008788074689825012297648277871046016764280927143859693890902903528247254814219545994501501254487044
b = 426555791266389183990407439052933158350285745301258128542933418197011309936236533377845989352039571704738163890501714254140422789
n = S[6]+a*a+b*b
assert L <= n < top and n % 8 == 5 and table(n) == T
assert all(val(n-s,7) % 2 for s in S[:6])

# Same-mod-8 control with exact minimum rank 572.
w0, w = 3**5+5**371, 3**23+5**371
assert top == w0 < w < min(3**545+5**200, 3**5+5**380)
assert val(N-w0,79) == 1 and G % 79**2 == 0

def norm(z,p,e):
    assert z % p
    for a in range(1,p):
        b = pow((z-a*a) % p,(p+1)//4,p)
        if (a*a+b*b-z) % p == 0:
            break
    else:
        raise AssertionError(p)
    d = p
    for _ in range(1,e):
        a += d*((z-a*a-b*b)//d*pow(2*a,-1,p) % p)
        d *= p
    return a,b,d

def join(a,b,D,x,y,q):
    inv = pow(D,-1,q)
    return a+D*((x-a)*inv % q), b+D*((y-b)*inv % q), D*q

a,b,D = 1,2,8
for p,e in zip(P,E):
    a,b,D = join(a,b,D,*norm(N-w,p,e+1))
new = iter(q for q in primes if q > 883 and q % 4 == 3)
pairs = []
for i in I:
    q = next(q for q in new if (S[i]-w) % q)
    pairs.append((i,q))
    a,b,D = join(a,b,D,*norm(S[i]-w,q,1))
n = w+(a+D)**2+b*b
assert n > w and n % 8 == 5 and table(n) == T
assert all(s < w0 for s in S) and w0 < w
assert val(n-w0,79) == 1 and all(val(n-S[i],q) == 1 for i,q in pairs)

# Maximum class sizes and a factorless check of the large-prime overlaps.
X = [S[i] for i in I]
A = [[abs(x-y) for y in X] for x in X]
caps = {}
for p in primes:
    groups = defaultdict(list)
    for i,x in enumerate(X):
        groups[x % p].append(i)
    if p > 883 and p % 4 == 3:
        caps[p] = max(map(len,groups.values()))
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

high = Counter()
for i,row in enumerate(A):
    blocks = []
    for j,x in enumerate(row):
        if j == i or x == 1:
            continue
        nxt = []
        for b,c in blocks:
            g = gcd(b,x)
            if g == 1:
                nxt.append((b,c))
            else:
                rest = strip(b,g)
                if rest > 1:
                    nxt.append((rest,c))
                nxt.append((b//rest,c+1))
                x = strip(x,g)
        if x > 1:
            nxt.append((x,1))
        blocks = nxt
    high.update((c+1,b) for b,c in blocks if c >= 5)

q = 282429005041
assert high == {(6,q):42, (7,q):28}
assert B < q < (B+1)**2 and q % 4 == 1

need = 2*len(I)
assert sum(max(0,c-5) for c in caps.values()) == 12
assert (need-12+4)//5 == 77
assert sum(c for q,c in caps.items() if q < 3511) < need
assert sum(c for q,c in caps.items() if q <= 3511) >= need
discount = [(q,c) for q,c in caps.items() if q < 10**c]
assert len(discount) == 20 and sum(c for q,c in discount) == 90
lower = prod(q for q,c in discount)*10**(need-90)
assert lower > 10**377 and M*lower > 10**243*W
