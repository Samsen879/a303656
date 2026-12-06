import json
import sys
from collections import Counter
from functools import cache
from hashlib import sha256
from itertools import combinations, product
from math import gcd, isqrt, prod
from pathlib import Path

raw = Path(sys.argv[1]).read_bytes()
assert sha256(raw).hexdigest() == (
    "e9616d907ef88afe7362ce3d5d1ab21223d542d20d9e4eb49b4dcc4121becd19"
)
receipts = json.loads(raw)
N = 22610
B, C = 3**92378, 3**N
A, S = (B-C)//2, (B+C)//2
A0, S0 = A//C, S//C
V = isqrt(2*B*B+25)
F = (73, 1181, 29, 5501, 53, 956353, 5301533)
E = (20748, 45220, 13260, 184756, 15708, 20020, 12540)
I = (7, 11, 19, 23, 31, 101399)
assert A % 32 == 16 and S % 16 == 9 and A0 % 3 and S0 % 3
assert all(4*(2*V-2*q) < 17*p for p, q in ((A,S), (S,A)))

@cache
def cyclo(k):
    ds = sorted({d for i in range(1,isqrt(k)+1) if k%i==0 for d in (i,k//i)})
    q,r = divmod(3**k-1,prod(cyclo(i) for i in ds[:-1]))
    assert r==0
    return q

@cache
def power(k):
    return 3**k

base = 193*6529*prod(map(cyclo, (48,144,272,912,2448,2736,139536)))
plus = [base*prod(map(cyclo, ids))
        for ids in ((304,432,7344), (304,432,5168), (8208,))]
minus = (459,646,1224,3876,3672,4104,2907,7752,11628,8721,23256,69768)

def check(a, d):
    b, e = A//a, S//d
    assert a*b == A and d*e == S and (b-a)%2 == (e-d)%2 == 0
    x, y = (b-a)//2, (e-d)//2
    U = B+2*(x*x+y*y)
    assert 2*U == a*a+b*b+d*d+e*e
    assert B < U <= V and (U%64, U%3) == (27, 2)

    def norm4(r, s, v, w):
        return 4*((r*v-s*w)**2+(r*w+s*v)**2)

    assert norm4(x,y,x+a,y+d) == U*U-B*B
    assert norm4(x+a,y,x,y+d) == U*U-C*C
    profile = []
    for j, p in enumerate(F,1):
        q = p*p
        residues = [((U%q)**2-pow(3,k,q))%q for k in E]
        if all(r and (r%p == 0) == bool((i&j).bit_count()%2)
               for i,r in enumerate(residues,1)):
            profile.append(p)
    inert = all((pow(U,2,p)-pow(3,k,p))%p for p in I for k in E)
    return U, profile, inert

def canon(x, P0):
    assert x%3 and P0%x == 0
    return min(x, P0//x)

original = {}
for row in receipts:
    c = int(row["coefficient_hex"],16)*prod(
        cyclo(k) for k in minus if k != 7752 or not row["cut_phi7752"])
    f = plus[row["plus_index"]]
    U, profile, inert = check(c*power(row["phase"]), f)
    assert U%2**32 == row["tag"]
    assert 10000*(25+U*U)//(25+B*B) == row["height_floor_10000"]
    assert sha256(format(U,"x").encode()).hexdigest() == row["U_hex_sha256"]
    assert [U%(p*p) for p in F] == row["U_mod_p2"]
    assert [U%p for p in I] == row["U_mod_inert"]
    assert profile == row["profile"] == [p for p in F if p != row["missing_row"]]
    assert len(profile) == 6 and inert
    original[canon(c,A0),canon(f,S0)] = U
assert len(original) == len(set(original.values())) == 10
assert Counter(row["missing_row"] for row in receipts) == {5301533:9,956353:1}

def extend(xs, P0):
    out = set(xs)
    for a,b in combinations(xs,2):
        g = gcd(a,b)
        out.update((canon(g,P0), canon(a//g*b,P0)))
    return out

def phase(c, P, P0):
    cut = isqrt(P)//c
    lo, hi = -1, N+1
    while hi-lo > 1:
        k = (lo+hi)//2
        if power(k) <= cut:
            lo = k
        else:
            hi = k
    out = []
    for k in (lo,lo+1):
        if 0 <= k <= N:
            a, b = c*power(k), (P0//c)*power(N-k)
            if P < 4*a*a and a*a < 4*P:
                out.append((a, a*a+b*b, k in (0,N)))
    return out

x0 = {c for c,f in original}
y0 = {f for c,f in original}
X, Y = extend(x0,A0), extend(y0,S0)
assert (len(x0),len(y0),len(X),len(Y)) == (10,3,100,8)
xp = {c:phase(c,A,A0) for c in X}
yp = {f:phase(f,S,S0) for f in Y}
tally = [[0]*5 for _ in range(2)]
six = {}
for c,f in product(X,Y):
    s = int(c not in x0 or f not in y0)
    tally[s][0] += 1
    heads = 0
    for (a,L,ba),(d,R,bd) in product(xp[c],yp[f]):
        w = L+R
        if not 2*B < w <= 2*V:
            continue
        tally[s][1] += 1
        if w%128 != 54 or ba == bd or a%2 or (A//a)%2:
            continue
        heads += 1
        U, profile, inert = check(a,d)
        assert 2*U == w
        tally[s][2] += 1
        if inert:
            tally[s][3] += 1
            tally[s][4] = max(tally[s][4],len(profile))
            if len(profile) == 6:
                six[c,f] = U
    assert heads <= 1
assert tally == [[30,33,30,20,6], [770,447,51,12,1]]
assert six == original
print(tally)
