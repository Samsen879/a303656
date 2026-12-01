import json, runpy, sys
from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations, product
from math import gcd, isqrt, prod
from pathlib import Path

sys.path[:0] = ["independent", "root"]
from rebuild import A, B, C, S, reconstructed
from exactlogs import scaled_bounds
from plus_stock import stock
from plus_joint_certificate import P0, P1, M, d_roots
from phase_quotient import MOD, PERIOD, psi, phase_to_target
import plus_catalog_dual as catalog_module

OLD = Path(sys.argv[1]).resolve()
assert sha256(OLD.read_bytes()).hexdigest() == (
    "68152630411d7177babd94ab85f8813c3d2270d9fd51c50ec46441864f84b42f")
N, SCALE = 22610, 10**6
J, K, FULL = 18445783, 32285041, 128*M
V = isqrt(2*B*B+25)
assert A%32 == 16 and S%128 == 25 and N%2 == 0
raw = Path("chart_audit/menu.json").read_bytes()
assert sha256(raw).hexdigest() == (
    "f1775cb066a8ebd7f45f2f8e89829ea5ee84fd364ad800917219d00cc947b648")
menu = [(int(row["hex"],16),row["e"]) for row in json.loads(raw)["menu"]]
assert prod(q**e for q,e in menu) == A//C
assert all(gcd(q,r)==1 for (q,_),(r,_) in combinations(menu,2))
fac = ((613,30091),(103,307,1021))
assert tuple(map(prod,fac)) == (J,K) and gcd(J*K,S) == 1
assert all(all(p%d for d in range(2,isqrt(p)+1)) for p in sum(fac,()))
assert dict(menu)[J] == dict(menu)[K] == 1
D = [[prod(p for i,p in enumerate(fs) if w>>i&1)
      for w in range(1<<len(fs))] for fs in fac]
F = [(q,e) for q,e in menu if q not in (2,P0,P1,J,K)]
G, R = prod(q**e for q,e in F), 16*P0*P1*J*K
assert len(F)==71 and G*R==A//C

payload = []
def capture(path, value):
    assert path.name == "plus-catalog-dual.json"
    assert sha256(value.encode()).hexdigest() == (
        "dcd12a7340518aba1ea33ddf031553cd541e6d129e36de57e5587c36cbda6947")
    payload.append(value)
    return len(value)

write = Path.write_text
Path.write_text = capture
try:
    catalog_module.run()
finally:
    Path.write_text = write
assert len(payload)==1
build = catalog_module.run
catalog_module.run = lambda: Path("plus-catalog-dual.json").write_text(payload[0])
try:
    old = runpy.run_path(str(OLD))
finally:
    catalog_module.run = build

data = json.loads(payload[0])
assert len(data["catalog"])==8749 and int(data["modulus"])%FULL==0
T = {row["T_mod"]%FULL for row in data["catalog"]}
targets = []
for u,v in product((-2,2),repeat=2):
    z = (u+P0*((v-u)*pow(P0,-1,P1)%P1))%M
    targets.append((z+M*((54-z)*pow(M,-1,128)%128))%FULL)

def chi(x):
    assert x%2
    return 1 if x%8 in (1,7) else -1

def slot(j,k,v,i,h):
    return ((8*j+k)*2+(v-1)//2)*4+2*i+h

def sector(j,k):
    if j in (0,3):
        assert k not in (0,7)
        return "K"
    return "J" if k in (0,7) else "both"

options = {}
for j,k,v,i,h in product(range(4),range(8),(1,3),(0,1),(0,1)):
    if j in (0,3) and k in (0,7):
        continue
    s = D[0][j]*D[1][k]*2**v*P0**i*P1**h
    assert R%s==0
    options[slot(j,k,v,i,h)] = (s,v,sector(j,k))
assert len(options)==len({t[0] for t in options.values()})==224
masks = {t: sum(1<<j for j,row in options.items() if row[2]==t)
         for t in ("J","K","both")}
full_mask = sum(masks.values())
groups = {}
for sign,kpar in product((1,-1),(0,1)):
    rows = []
    for s,v,t in options.values():
        adj = chi(s//2) if v==1 else chi(G)*chi((R//s)//2)
        if sign*adj != (-1)**kpar:
            continue
        l,h = scaled_bounds(s)
        assert h-l<=2
        rows.append((l,h,s,s*s%FULL,(R//s)**2%FULL,t))
    rows.sort()
    assert len(rows)==112
    groups[sign,kpar]=([t[0] for t in rows], rows)

def bounds(w,p):
    delta = isqrt(w*w-4*p*p)
    return isqrt((w-delta+1)//2-1)+1, isqrt((w+delta)//2)

def first(d,u):
    l,h=1,N
    while l<h:
        m=(l+h)//2
        if d*3**m<u:
            l=m+1
        else:
            h=m
    return l

W = 2*V-2*S
lo,hi = bounds(W,A)
L0,H1 = scaled_bounds(lo)[0],scaled_bounds(hi)[1]
powers = [pow(9,k,FULL) for k in range(N+1)]
logs = [scaled_bounds(q) for q,_ in F]
seen, pending, counts = set(), [], defaultdict(Counter)

for rec,(a,_,_,_) in reconstructed():
    c=a//3**rec["phase"]
    for q in (2,P0,P1,J,K):
        while c%q==0:
            c//=q
    n, digits = c, []
    for q,cap in F:
        d=0
        while n%q==0:
            n//=q
            d+=1
        assert d<=cap
        digits.append(d)
    assert n==1 and G%c==0
    L,H = scaled_bounds(c)
    for i,j in product([None]+[k for k,(_,e) in enumerate(F) if digits[k]<e],
                       [None]+[k for k,d in enumerate(digits) if d]):
        word=digits.copy()
        if i is not None:
            word[i]+=1
        if j is not None:
            word[j]-=1
        key=bytes(word)
        if key in seen:
            continue
        seen.add(key)
        x,y=(1 if i is None else F[i][0]),(1 if j is None else F[j][0])
        l=L+(0 if i is None else logs[i][0])-(0 if j is None else logs[j][1])
        h=H+(0 if i is None else logs[i][1])-(0 if j is None else logs[j][0])
        ratio=x*pow(y,-1,FULL)%FULL
        ar=pow((c%FULL)*ratio,2,FULL)
        br=pow((G//c%FULL)*pow(ratio,-1,FULL),2,FULL)
        sign=chi(c*ratio%8)
        for parity in (0,1):
            keys,rows=groups[sign,parity]
            k0=max(0,-((h+keys[-1]+2-L0)//SCALE))
            k1=min(N,(H1-l-keys[0])//SCALE)
            for k in range(k0+(parity-k0)%2,k1+1,2):
                bot=bisect_left(keys,L0-h-k*SCALE-2)
                top=bisect_right(keys,H1-l-k*SCALE)
                for sl,sh,s,aa,bb,t in rows[bot:top]:
                    if h+sh+k*SCALE<L0:
                        continue
                    cnt=counts[t]
                    cnt["envelope"]+=1
                    trace=(ar*aa*powers[k]+br*bb*powers[N-k])%FULL
                    if 0<k<N:
                        assert all((u-trace)%FULL not in T for u in targets)
                        continue
                    a,rem=divmod(c*x*s,y)
                    assert rem==0
                    a*=3**k
                    b,rem=divmod(A,a)
                    assert rem==0 and (a*a+b*b)%FULL==trace
                    if a*a+b*b>W:
                        continue
                    cnt["endpoint"]+=1
                    r,z=d_roots(a,b,P0),d_roots(a,b,P1)
                    if r and z:
                        cnt["local"]+=1
                        pending.append((t,a,b,r,z))
    print("anchor",rec["tag"],len(seen),flush=True)

# Compare the two sets in coprime exponent coordinates.
pos = old["F"].index((K,1))
assert old["F"][:pos]+old["F"][pos+1:]==F
prior = defaultdict(int)
for key in old["seen"]:
    k=(0,7)[key[pos]]
    base=key[:pos]+key[pos+1:]
    for j,v,i,h in product((1,2),(1,3),(0,1),(0,1)):
        prior[base] |= 1<<slot(j,k,v,i,h)
assert prior.keys()==seen
assert all(mask & ~masks["J"]==0 for mask in prior.values())
assert sum(mask.bit_count() for mask in prior.values())==218752
assert len(seen)==13308
assert sha256(b"".join(sorted(seen))).hexdigest()==(
    "4b56fb8312bf86e4c8cd9b1bda0b3f52fc2561e4e37cfb9e3422ca05739a5dc5")

def digest(field):
    d=sha256()
    for base in sorted(seen):
        mask=field(prior[base])
        if mask:
            d.update(base+mask.to_bytes(32,"little"))
    return d.hexdigest()

delta = {t:sum((mask & ~oldmask).bit_count() for oldmask in prior.values())
         for t,mask in masks.items()}
assert delta=={"J":207104,"K":1277568,"both":1277568}
assert sum(delta.values())==2762240
print("set digests", digest(lambda x:x), digest(lambda x:full_mask),
      digest(lambda x:full_mask & ~x), "difference",delta,flush=True)

def halves(menu):
    out=[(0,1)]
    for q,e in menu:
        z=psi(q%P0,q%P1)
        out=[((v+j*z)%MOD,d*q**j) for v,d in out for j in range(e+1)]
    return out

pm=stock()
left=defaultdict(list)
for v,d in halves(pm[:16]):
    left[v].append(d)
right=halves(pm[16:])
assert sum(map(len,left.values()))*len(right)==805306368
for t,a,b,r,z in pending:
    wanted, words = defaultdict(set),defaultdict(set)
    for x,y in product(r,z):
        wanted[psi(x,y)].add((x,y))
    for v,d in right:
        for u,roots in wanted.items():
            for f in left.get((u-v)%MOD,()):
                words[d*f].update(roots)
    cnt=counts[t]
    cnt["words"]+=len(words)
    lower,upper=bounds(2*V-a*a-b*b,S)
    for d,roots in words.items():
        phases={phase_to_target(d%P0,d%P1,x,y) for x,y in roots}
        assert None not in phases
        cnt["classes"]+=len(phases)
        l,h=first(d,lower),first(d,upper+1)
        cnt["height"]+=l<h
        assert all(k%PERIOD not in phases for k in range(l,h))

fields=("envelope","endpoint","local","words","classes","height")
expected = {"J":(197800,42,25,68,136,6),
            "K":(599958,172,89,260,520,34),
            "both":(598963,154,96,262,524,30)}
assert len(pending)==210
for t in expected:
    out=tuple(counts[t][f] for f in fields)
    assert out==expected[t]
    print(t,13308*masks[t].bit_count(),dict(zip(fields,out)))
print("interior hits 0, endpoint height-class hits 0")
