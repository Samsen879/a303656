import json, sys
from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations, product
from math import gcd, isqrt, prod
from pathlib import Path

sys.path[:0] = ["independent", "root"]
from rebuild import A, S, B, C, PRIMES, INERT, EXPONENTS, reconstructed
from exactlogs import scaled_bounds
from plus_stock import stock
from plus_catalog_dual import products
from plus_joint_certificate import P0, P1, d_roots, square_roots
from phase_quotient import MOD, PERIOD, psi, phase_to_target

N, V, SCALE = 22610, isqrt(2*B*B+25), 10**6
J, parts = 166028917, (3079,53923)
atoms = (5,7,13,19,37,41)
assert prod(parts)==J and A%32==16 and S%64==25
assert A%P0==0 and A%(P0*P0)!=0
assert all(all(p%d for d in range(2,isqrt(p)+1)) for p in (*parts,*PRIMES,*INERT))
raw = Path("chart_audit/menu.json").read_bytes()
assert sha256(raw).hexdigest() == (
    "f1775cb066a8ebd7f45f2f8e89829ea5ee84fd364ad800917219d00cc947b648")
menu = [(int(x["hex"],16),x["e"]) for x in json.loads(raw)["menu"]]
assert prod(p**e for p,e in menu)==A//C
assert all(gcd(p,q)==1 for (p,_),(q,_) in combinations(menu,2))
assert dict(menu)[J]==1 and gcd(J,S)==1
caps = tuple(dict(menu)[t] for t in atoms)
assert caps==(1,1,1,2,1,1)
pm = stock()
assert prod(e+1 for p,e in pm)==805306368

def interval(W,P):
    d = isqrt(W*W-4*P*P)
    return isqrt((W-d+1)//2-1)+1,isqrt((W+d)//2)

def code(word):
    n,r = 0,1
    for k,(_,cap) in zip(word,pm):
        n += k*r
        r *= cap+1
    return n

W = 2*V-2*A
top = isqrt(W)
bot = (S+top-1)//top
low,high = sorted(products(pm[:16])),products(pm[16:],top)
keys = [u for u,_,_ in low]
catalog = []
for r,rc,rw in high:
    l = bisect_left(keys,(bot+r-1)//r)
    h = bisect_right(keys,top//r)
    for s,sc,sw in low[l:h]:
        d,e = r*s,C*rc*sc
        T = d*d+e*e
        if T<=W:
            assert d*e==S
            catalog.append((T,code(sw+rw),d))
del low,high,keys
catalog.sort()
assert len(catalog)==len({c for _,c,_ in catalog})==8749
ts = [t for t,_,_ in catalog]

forbidden = {}
for j,p in enumerate(PRIMES,1):
    assert all((pow(3,e,p)==1)==bool((i&j).bit_count()%2)
               for i,e in enumerate(EXPONENTS,1))
    roots = set()
    for i,e in enumerate(EXPONENTS,1):
        if not (i&j).bit_count()%2:
            continue
        r = pow(3,e,p*p)
        u = 1+p*((r-1)//p*pow(2,-1,p)%p)
        assert pow(u,2,p*p)==r
        roots.update((2*u%(p*p),-2*u%(p*p)))
    assert len(roots)==8
    forbidden[p] = roots

inert = {p:{2*u%p for e in EXPONENTS for u in square_roots(pow(3,e,p),p)}
         for p in INERT}
assert sum(map(len,inert.values()))==44
idx = {m:defaultdict(int) for m in (128,*PRIMES,*(p*p for p in PRIMES),*INERT)}
for i,t in enumerate(ts):
    for m,tab in idx.items():
        tab[t%m] |= 1<<i
all_bits = (1<<len(ts))-1

def lookup(m,residues,L):
    out = 0
    for u in residues:
        out |= idx[m].get((u-L)%m,0)
    return out

def gate(p,L):
    return lookup(p,(2,-2),L)&~lookup(p*p,forbidden[p],L)

def row(U,j,p):
    for i,e in enumerate(EXPONENTS,1):
        v = (pow(U,2,p*p)-pow(3,e,p*p))%(p*p)
        if not v or (v%p==0)!=bool((i&j).bit_count()%2):
            return False
    return True

def rawcheck(a,b,d,key,plus,reason):
    e,rem = divmod(S,d)
    assert rem==0 and a*b==A and a%2==b%2==0
    U = (a*a+b*b+d*d+e*e)//2
    assert B<U<=V and (U%64,U%3)==(27,2)
    x,y = (b-a)//2,(e-d)//2
    assert U==B+2*(x*x+y*y)
    assert 4*((x*(x+a)-y*(y+d))**2+(x*(y+d)+y*(x+a))**2)==U*U-B*B
    assert 4*(((x+a)*x-y*(y+d))**2+((x+a)*(y+d)+y*x)**2)==U*U-C*C
    rr = tuple(p for j,p in enumerate(PRIMES,1) if row(U,j,p))
    bad = tuple((p,i) for p in INERT for i,e in enumerate(EXPONENTS,1)
                if (pow(U,2,p)-pow(3,e,p))%p==0)
    print("CONTROL",reason,key,plus,U%2**32,rr,bad,flush=True)
    return rr,bad

def pick(mask,a,b,key,reason):
    _,addr,d = catalog[(mask&-mask).bit_length()-1]
    return rawcheck(a,b,d,key,addr,reason)

opts = []
for exps in product(*(range(e+1) for e in caps)):
    s = prod(p**e for p,e in zip(atoms,exps))
    for nu,i,j,t in product((1,3),(0,1),(0,1),parts):
        d = s*2**nu*P0**i*P1**j*t
        opts.append((d,scaled_bounds(d),(exps,nu,i,j,t)))
assert len(opts)==len({x[0] for x in opts})==1536
lo,hi = interval(2*V-2*S,A)
lb,ub = scaled_bounds(lo)[0],scaled_bounds(hi)[1]
seen, pending, controls = set(), [], set()
ct, states, pairs = Counter(), Counter(), Counter()
order = (73,29,53,1181,5501,P0,P1)

def record(label,mask):
    states[label] += bool(mask)
    pairs[label] += mask.bit_count()

for rec,(a,_,_,_) in reconstructed():
    c = a//3**rec["phase"]
    for p in (2,P0,P1,J,*atoms):
        while c%p==0:
            c//=p
    if c in seen:
        continue
    seen.add(c)
    cl,ch = scaled_bounds(c)
    for s,(sl,sh),address in opts:
        start = max(0,-((ch+sh-lb)//SCALE))
        stop = min(N,(ub-cl-sl)//SCALE)+1
        for k in range(start,stop):
            ct["envelope"]+=1
            a = c*s*3**k
            if not lo<=a<=hi:
                continue
            ct["minus_height"]+=1
            b,rem = divmod(A,a)
            assert rem==0
            r = (a if a%4==2 else b)//2
            if r*r%16!=1:
                continue
            key = (rec["tag"],address,k)
            L = a*a+b*b
            if k in (0,N):
                ct["endpoint"]+=1
                x,y = d_roots(a,b,P0),d_roots(a,b,P1)
                if x and y:
                    pending.append((a,b,x,y,key))
                continue
            ct["interior"]+=1
            h = bisect_right(ts,2*V-L)
            z = ((1<<h)-1)&idx[128].get((54-L)%128,0)
            record("heads_height",z)
            if not z:
                continue
            rows = {p:gate(p,L) for p in PRIMES}
            bad = 0
            for p,targets in inert.items():
                bad |= lookup(p,targets,L)
            ok = all_bits&~bad
            record("inert",z&ok)
            a1,a2 = z&ok&rows[73],z&ok&rows[29]
            if a1 and a2 and not (a1&a2) and "marginal" not in controls:
                controls.add("marginal")
                rr,bad = pick(a1,a,b,key,"marginal-73")
                assert not bad and 73 in rr and 29 not in rr
                rr,bad = pick(a2,a,b,key,"marginal-29")
                assert not bad and 29 in rr and 73 not in rr
            t = z
            for j,p in enumerate(order,1):
                t &= rows[p]
                record(("rows",j),t)
                record(("rows_inert",j),t&ok)
                if j>=2 and t&ok and j not in controls:
                    controls.add(j)
                    rr,bad = pick(t&ok,a,b,key,("rows-inert",j))
                    assert not bad and set(order[:j])<=set(rr)
                if j==7:
                    assert not (t&ok)
    print("ANCHOR",rec["tag"],len(seen),dict(ct),len(pending),flush=True)

assert len(seen)==10 and len(seen)*len(opts)==15360
assert sha256(b"".join(format(c,"x").encode()+b"\n" for c in sorted(seen))).hexdigest()==(
    "f668db42fa026a10523c8a311489b48d79ccbef06431e7245843168efc9a8cb9")
assert controls=={"marginal",2,3,4}
labels = ["inert"]+[("rows_inert",j) for j in range(1,8)]
assert [states[t] for t in labels]==[4151,2065,1390,586,6,0,0,0]
assert [pairs[t] for t in labels]==[7957697,224477,19603,1230,6,0,0,0]
print("INTERIOR",dict(states),dict(pairs),flush=True)

def half(blocks):
    out = [(0,1)]
    for p,e in blocks:
        z = psi(p%P0,p%P1)
        out = [((u+i*z)%MOD,d*p**i) for u,d in out for i in range(e+1)]
    return out

left = defaultdict(list)
for u,d in half(pm[:16]):
    left[u].append(d)
right = half(pm[16:])
assert sum(map(len,left.values()))*len(right)==805306368

def first(d,v):
    l,h = 1,N
    while l<h:
        m = (l+h)//2
        if d*3**m<v:
            l = m+1
        else:
            h = m
    return l

for a,b,xx,yy,key in pending:
    wanted,words = defaultdict(set),defaultdict(set)
    for x,y in product(xx,yy):
        wanted[psi(x,y)].add((x,y))
    for z,d in right:
        for u,r in wanted.items():
            for f in left.get((u-z)%MOD,()):
                words[d*f].update(r)
    ct["words"]+=len(words)
    lo,hi = interval(2*V-a*a-b*b,S)
    for d,r in words.items():
        cs = {phase_to_target(d%P0,d%P1,x,y) for x,y in r}
        assert None not in cs
        ct["classes"]+=len(cs)
        l,h = first(d,lo),first(d,hi+1)
        ct["ep_height"]+=l<h
        assert all(k%PERIOD not in cs for k in range(l,h))

assert len(pending)==14
assert dict(ct)==dict(envelope=16621,minus_height=16621,interior=8264,
                      endpoint=18,words=62,classes=124,ep_height=8)
print("FINAL",len(seen)*len(opts),len(pending),dict(ct),flush=True)
