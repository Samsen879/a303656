# python3 -B - < this script, from the N6 evidence directory
import json, sys
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations, product
from math import gcd, isqrt, prod
from pathlib import Path

sys.path.insert(0, "independent")
from rebuild import A, S, B, C, reconstructed
from exchange_neighbors import log_floor
from plus_stock import stock
from plus_joint_certificate import P0, P1, M, d_roots
from phase_quotient import psi, phase_to_target, MOD, PERIOD
from plus_catalog_dual import run as build_catalog

N, J = 22610, 18445783
V = isqrt(2*B*B+25)
menu = [(int(r["hex"], 16), r["e"])
        for r in json.loads(Path("chart_audit/menu.json").read_text())["menu"]]
assert prod(q**e for q,e in menu) == A//C
assert all(gcd(q,r)==1 for (q,_),(r,_) in combinations(menu,2))
assert J == 613*30091 and dict(menu)[J] == 1 and gcd(J,S) == 1
F = [(q,e) for q,e in menu if q not in (2,P0,P1,J)]
G = prod(q**e for q,e in F)
assert len(F) == 72 and 16*P0*P1*J*G == A//C

catalog = {}
def capture(path, value):
    assert path.name == "plus-catalog-dual.json"
    assert sha256(value.encode()).hexdigest() == (
        "dcd12a7340518aba1ea33ddf031553cd541e6d129e36de57e5587c36cbda6947")
    catalog.update(json.loads(value))
    return len(value)

original = Path.write_text
Path.write_text = capture
try:
    build_catalog()
finally:
    Path.write_text = original
assert len(catalog["catalog"]) == 8749
T = {r["T_mod"] % M for r in catalog["catalog"]}
targets = {(u+P0*((v-u)*pow(P0,-1,P1)%P1))%M
           for u,v in product((-2,2), repeat=2)}

def bounds(w, p):
    delta = isqrt(w*w-4*p*p)
    return isqrt((w-delta+1)//2-1)+1, isqrt((w+delta)//2)

w = 2*V-2*S
lo,hi = bounds(w,A)
lb,ub = log_floor(lo),log_floor(hi)+1
powers = [pow(9,k,M) for k in range(N+1)]
logs = [log_floor(q) for q,_ in F]
special = [(s,log_floor(s),s*s%M,(16*P0*P1*J//s)**2%M)
           for s in (2**v*P0**i*P1**j*t
                     for v,i,j,t in product((1,3),(0,1),(0,1),(613,30091)))]
seen, pending, count = set(), [], Counter()

for rec,(a,_,_,_) in reconstructed():
    core = a//3**rec["phase"]
    for q in (2,P0,P1,J):
        while core%q == 0:
            core //= q
    n, digits = core, []
    for q,cap in F:
        k = 0
        while n%q == 0:
            n //= q
            k += 1
        assert k<=cap
        digits.append(k)
    assert n==1 and G%core==0
    L = log_floor(core)
    for i,j in product(
        [None]+[k for k,(_,e) in enumerate(F) if digits[k]<e],
        [None]+[k for k,v in enumerate(digits) if v]):
        v = digits.copy()
        if i is not None: v[i] += 1
        if j is not None: v[j] -= 1
        key = bytes(v)
        if key in seen: continue
        seen.add(key)
        add = 1 if i is None else F[i][0]
        rem = 1 if j is None else F[j][0]
        assert core%rem==0
        l = L+(0 if i is None else logs[i])-(0 if j is None else logs[j]+1)
        h = L+1+(0 if i is None else logs[i]+1)-(0 if j is None else logs[j])
        ar = pow(core//rem*add,2,M)
        br = pow((G//core)//add*rem,2,M)
        for s,ls,aa,bb in special:
            for k in range(max(0,-((h+ls+1-lb)//16)),
                           min(N,(ub-l-ls)//16)+1):
                count["envelope"] += 1
                if 0<k<N:
                    tr = (ar*aa*powers[k]+br*bb*powers[N-k])%M
                    assert all((target-tr)%M not in T for target in targets)
                    continue
                a = core//rem*add*s*3**k
                b,rest = divmod(A,a)
                assert rest==0
                if a*a+b*b>w: continue
                count["endpoints"] += 1
                r,t = d_roots(a,b,P0),d_roots(a,b,P1)
                if r and t:
                    pending.append((a,b,r,t))

assert len(seen)==13672 and len(special)*len(seen)==218752
assert sha256(b"".join(sorted(seen))).hexdigest() == (
    "7e0004581366edcfa445df0305a4f1596ad27aaaf3d84270041b336a363b8075")
assert (count["envelope"],count["endpoints"],len(pending))==(267677,62,39)

def halves(blocks):
    out = [(0,1)]
    for q,e in blocks:
        z = psi(q%P0,q%P1)
        out = [((v+j*z)%MOD,d*q**j) for v,d in out for j in range(e+1)]
    return out

def first(d, bound):
    l,h = 1,N
    while l<h:
        m = (l+h)//2
        if d*3**m<bound: l=m+1
        else: h=m
    return l

pm = stock()
left = defaultdict(list)
for v,d in halves(pm[:16]): left[v].append(d)
right = halves(pm[16:])
assert sum(map(len,left.values()))*len(right)==805306368
for a,b,r,t in pending:
    wanted, words = defaultdict(set), defaultdict(set)
    for x,y in product(r,t): wanted[psi(x,y)].add((x,y))
    for v,d in right:
        for z,roots in wanted.items():
            for f in left.get((z-v)%MOD,()):
                words[d*f].update(roots)
    count["words"] += len(words)
    lower,upper = bounds(2*V-a*a-b*b,S)
    for d,roots in words.items():
        phases = {phase_to_target(d%P0,d%P1,x,y) for x,y in roots}
        assert None not in phases
        count["classes"] += len(phases)
        l,h = first(d,lower),first(d,upper+1)
        count["height_words"] += l<h
        assert all(k%PERIOD not in phases for k in range(l,h))
assert (count["words"],count["classes"],count["height_words"])==(112,224,8)
print(dict(count))
