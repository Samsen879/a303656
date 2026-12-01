import json
import sys
from collections import Counter, defaultdict
from functools import cache
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
from sympy import sqrt_mod

raw = Path(sys.argv[1]).read_bytes()
assert sha256(raw).hexdigest() == (
    "e9616d907ef88afe7362ce3d5d1ab21223d542d20d9e4eb49b4dcc4121becd19"
)
from functools import cache
from math import gcd, isqrt, prod

B, C = 3**92378, 3**22610
A, S = (B-C)//2, (B+C)//2
H = 25+B*B
E = (20748,45220,13260,184756,15708,20020,12540)
F = (73,1181,29,5501,53,956353,5301533)
I = (7,11,19,23,31,101399)
WANT = (73,1181,29,53,956353)

def divisors(n):
    return sorted({q for j in range(1,isqrt(n)+1) if n%j == 0
                   for q in (j,n//j)})

@cache
def phi(g,n):
    z = 3**(g*n)-1
    for d in divisors(n)[:-1]:
        z,r = divmod(z,phi(g,d))
        assert r == 0
    return z

def odd(n):
    return n//(n & -n)

def val(n,q):
    e = 0
    while n%q == 0:
        n //= q
        e += 1
    return e

def refine(words):
    words = set(words)-{1}
    while True:
        v = sorted(words)
        hit = next(((x,y,gcd(x,y)) for i,x in enumerate(v) for y in v[:i]
                    if gcd(x,y)>1),None)
        if hit is None:
            return v
        x,y,g = hit
        words.difference_update((x,y))
        words.update({g,x//g,y//g}-{1})

a0 = 2*prod(odd(phi(19,d)) for d in
    (1,3,6,17,18,34,36,153,204,216,408,459,612,1224,3672))//7
d0 = 97*prod(odd(phi(1,d)) for d in (432,816,912,2448,5168,139536))
base = [phi(1,d) for d in divisors(69768)]
signed = [gcd(phi(1,d),3**(d//6)+1+sgn*3**((d//6+1)//2))
          for d in divisors(69768) if d%12 == 6 for sgn in (-1,1)]
minus = base + signed + [a0,A//C//a0]
la = [q for q in refine(minus) if any(z%q == 0 for z in signed)]
ra = refine([odd(phi(1,d)) for d in divisors(139536) if 69768%d]
            + [d0,S//C//d0])

def stock(P,z,atoms):
    assert P%z == 0
    menu = [(q,val(P,q)) for q in atoms]
    G = prod(q**e for q,e in menu)
    fixed = z//gcd(z,G)
    other = (P//z)//gcd(P//z,G)
    assert fixed*other*G == P and gcd(fixed*other,G) == 1
    return menu,fixed

def product_at(menu,code):
    x = 1
    for q,e in menu:
        code,k = divmod(code,e+1)
        x *= q**k
    assert code == 0
    return x

def seed(st,code):
    i,k = divmod(code,22611)
    menu,fixed = st
    return fixed*3**k*product_at(menu,i)

left = stock(A//C,a0,refine(la+[13]))
right = stock(S//C,d0,refine(ra+[577,769,1418632417,56227703611393,6529]))
atoms = refine(refine(minus+[2,13])+[a0,A//C//a0,*F[5:]])
active = [(q,val(A,q)) for q in atoms if gcd(q,6*prod(F[5:])) == 1][:48]
half = [sorted(active[i::2]) for i in range(2)]
assert [prod(e+1 for q,e in h) for h in half] == [16777216,25165824]
G = prod(q**e for q,e in active)
a_seed = seed(left,326389785)
K = a_seed//gcd(a_seed,G)
assert A%(K*G) == 0

d_seed = seed(right,35424943221)
z,r = divmod(d_seed,3**18189)
assert r == 0 and z%3 and (S//C)%z == 0
plus = [None]+[q for q,e in right[0]]
assert plus[3] == 193

for p in (*F,*I):
    assert all(p%d for d in range(2,isqrt(p)+1))
for j,p in enumerate(F,1):
    assert all((pow(3,e,p) == 1) == bool((i&j).bit_count()%2)
               for i,e in enumerate(E,1))

def row(U,j,p):
    for i,e in enumerate(E,1):
        r = (U*U-pow(3,e,p*p))%(p*p)
        if r == 0 or (r%p == 0) != bool((i&j).bit_count()%2):
            return False
    return True

def twice_mul(a,b,c,d):
    return 2*(a*c-b*d),2*(a*d+b*c)

def replay(shelf,fixture):
    i,j,k = shelf
    ci,cj,tag,height,fail = fixture
    u,v = plus[i],plus[j]
    assert z%v == 0 and ((S//C)//z)%u == 0 and gcd(u,v) == 1
    d = z//v*u*3**k
    a = K*product_at(half[0],ci)*product_at(half[1],cj)
    s,ar = divmod(A,a)
    t,dr = divmod(S,d)
    assert ar == dr == 0 and (s-a)%2 == (t-d)%2 == 0
    x,y = (s-a)//2,(t-d)//2
    U = B+2*(x*x+y*y)
    n = 25+U*U
    assert 2*U == a*a+s*s+d*d+t*t
    assert H<n<=2*H and 10000*n//H == height
    assert (U%64,U%3,U%2**32) == (27,2,tag)

    z4 = twice_mul(x,y,x+a,y+d)
    z2 = twice_mul(x+a,y,x,y+d)
    assert sum(c*c for c in z4) == n-(25+3**E[3])
    assert sum(c*c for c in z2) == n-(25+3**E[1])
    assert tuple(p for j,p in enumerate(F,1) if row(U,j,p)) == WANT

    failures = tuple((p,i) for p in I for i,e in enumerate(E,1)
                     if (U*U-pow(3,e,p))%p == 0)
    assert failures == fail
    print(tag, height, tuple(U%(p*p) for p in WANT), failures)
    return n,z4,z2

N = 22610
A0, S0 = A//C, S//C
V, root_A = isqrt(2*B*B+25), isqrt(A)
P, L = F[-2:], (3,5,7,11,13,17,19)
M, MS = prod(P), prod(F[:5])
assert A%32 == 16 and S%16 == 9 and A0%3 and S0%3
assert all(4*(2*V-2*y) < 17*x for x,y in ((A,S),(S,A)))
assert all(pow(9,2*l,p) == 1 and pow(9,l,p) == p-1 and pow(9,2,p) != 1
           for p,l in zip(F,L))
Q = [q for q,e in active[-36:]]
G = prod(Q)
assert len(Q) == 36 and all(e == 1 for q,e in active[-36:])
assert gcd(G,6*prod(F)) == gcd(G,A0//G) == 1 and A0%G == 0
assert all(gcd(q,r) == 1 for i,q in enumerate(Q) for r in Q[:i])

def physical(a,d):
    b,e = A//a,S//d
    assert a*b == A and d*e == S and (b-a)%2 == (e-d)%2 == 0
    x,y = (b-a)//2,(e-d)//2
    U = B+2*(x*x+y*y)
    assert 2*U == a*a+b*b+d*d+e*e and B < U <= V
    assert (U%64,U%3) == (27,2)
    assert sum(z*z for z in twice_mul(x,y,x+a,y+d)) == U*U-B*B
    assert sum(z*z for z in twice_mul(x+a,y,x,y+d)) == U*U-C*C
    rows = tuple(p for j,p in enumerate(F,1) if row(U,j,p))
    bad = tuple(p for p in I if any((U*U-pow(3,e,p))%p == 0 for e in E))
    return U,rows,bad,sha256(format(U,"x").encode()).hexdigest()

def cy(ids):
    return prod(phi(1,j) for j in ids)

db = 193*6529*cy((48,144,272,912,2448,2736,139536))
ds = [db*cy(ids) for ids in ((304,432,7344),(304,432,5168),(8208,))]
cuts, known = set(), set()
for rec in json.loads(raw):
    c = int(rec["coefficient_hex"],16)*cy(
        j for j in (459,646,1224,3876,3672,4104,2907,7752,11628,8721,23256,69768)
        if j != 7752 or not rec["cut_phi7752"])
    k = rec["phase"]
    if c%4 == 0:
        c,k = A0//c,N-k
    assert c%4 == 2 and A0%c == 0 and c%3
    U,rows,bad,h = physical(c*3**k,ds[rec["plus_index"]])
    assert not bad and list(rows) == rec["profile"] and h == rec["U_hex_sha256"]
    assert [U%(p*p) for p in F] == rec["U_mod_p2"]
    assert [U%p for p in I] == rec["U_mod_inert"] and U%2**32 == rec["tag"]
    known.add(h)
    cuts.add(c//gcd(c,G))
cuts = sorted(cuts)
assert len(known) == len(cuts) == 10

def sign(c,p):
    return 1 if c%p else -1

def target(c,R,p,l):
    unit = c if sign(c,p) == 1 else A0//c
    A2 = pow(A,2,p)
    assert unit%p
    roots = set()
    for s in (2,-2):
        v = (s-R)%p
        ww=[(v+j)*pow(2,-1,p)%p for j in sqrt_mod(v*v-4*A2,p,all_roots=True)] if A2 else [v]
        roots.update(w for w in ww if pow(w,(p-1)//2,p) == 1)
    return [{pow(w*pow(pow(unit,2,p)*pow(9,par,p)%p,-1,p)%p,l,p)
             for w in roots} for par in (0,1)]

def crt(x,y):
    p,q = P
    return x+p*((y-x)*pow(p,-1,q)%q)

def products(weights,m):
    out = [1]
    for v in weights:
        out += [z*v%m for z in out]
    return out

sl = products([q%MS for q in Q[:18]],MS)
sr = products([q%MS for q in Q[18:]],MS)

@cache
def p3(k):
    return 3**k

def phases(c):
    limit = root_A//c
    lo,hi = -1,N+1
    while hi-lo > 1:
        k = (lo+hi)//2
        if p3(k) <= limit:
            lo = k
        else:
            hi = k
    return [k for k in (lo,lo+1) if 0 < k < N]

counts, controls = Counter(), {}
for eps in product((-1,1),repeat=2):
    qs = [crt(*(pow(q,2*l*s,p) for p,l,s in zip(P,L[-2:],eps))) for q in Q]
    left = products([pow(x,-1,M) for x in qs[:18]],M)
    right = defaultdict(list)
    for j,w in enumerate(products(qs[18:],M)):
        right[w].append(j)
    for ic,c in enumerate(cuts):
        if tuple(sign(c,p) for p in P) != eps:
            continue
        assert gcd(c,G) == 1 and A0%(c*G) == 0
        for jd,d in enumerate(ds):
            assert S%d == 0 and d%3
            R = d*d+(S//d)**2
            goals = [target(c,R,p,l) for p,l in zip(F,L)]
            for par in (0,1):
                keys = {crt(x,y) for x,y in product(goals[-2][par],goals[-1][par])}
                counts["keys"] += len(keys)
                masks = {(i,j) for t in keys for i,w in enumerate(left)
                         for j in right.get(t*w%M,())}
                counts["two"] += len(masks)
                for i,j in masks:
                    residue = sl[i]*sr[j]%MS
                    for p,l,goal in zip(F[:5],L[:5],goals):
                        if pow(residue,2*l*sign(c,p),p) not in goal[par]:
                            break
                        counts[p] += 1
                    else:
                        counts["seven"] += 1

                    # Separate control pass, using both large rows only.
                    mask = i+(j<<18)
                    u = c*prod(q for bit,q in enumerate(Q) if mask>>bit&1)
                    v = A0//u
                    for k in phases(u):
                        if k%2 != par:
                            continue
                        if any((pow(u,2,p)*pow(9,k,p)+pow(v,2,p)*pow(9,N-k,p)+R)%p
                               not in (2,p-2) for p in P):
                            continue
                        a,b = u*p3(k),v*p3(N-k)
                        w = a*a+b*b+R
                        if not 2*B < w <= 2*V:
                            continue
                        counts["height"] += 1
                        if w%128 != 54:
                            continue
                        U,rows,bad,h = physical(a,d)
                        assert set(P) <= set(rows)
                        controls[U%2**32] = (ic,jd,i,j,k,rows,bad,h)

assert counts == {"keys":240,"two":4165,73:332,1181:11,29:11,"height":9}
assert set(controls) == {316927899,1756495195,2002667355,2577946075}
for tag,result in sorted(controls.items()):
    print(tag,*result)
