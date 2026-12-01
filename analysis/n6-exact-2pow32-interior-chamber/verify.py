import json, sys
from collections import Counter
from hashlib import sha256
from itertools import combinations, product
from math import gcd, isqrt, prod
from pathlib import Path
import numpy as np

sys.path[:0] = ["independent", "root"]
from rebuild import A,B,C,S,PRIMES,INERT,EXPONENTS,reconstructed
from exactlogs import scaled_bounds
from plus_stock import stock
from plus_catalog_dual import run
from plus_joint_certificate import P0 as P,P1 as Q,square_roots
from phase_quotient import psi,MOD,PERIOD,LOG0,LOG1,C0,C1

N,V,TICK = 22610,isqrt(2*B*B+25),10**6
assert PERIOD==1292 and A%32==16 and (A//C)%3 and (S//C)%3
assert all(pow(3,646,p)==p-1 for p in (P,Q))
assert 4*(2*V-2*S)<17*A

data = {}
def capture(path,text):
    assert path.name=="plus-catalog-dual.json"
    assert sha256(text.encode()).hexdigest()==(
        "dcd12a7340518aba1ea33ddf031553cd541e6d129e36de57e5587c36cbda6947")
    data.update(json.loads(text))
    return len(text)

old = Path.write_text
Path.write_text = capture
try:
    run()
finally:
    Path.write_text = old
assert len(data["catalog"])==8749
for j,p in enumerate(PRIMES,1):
    assert all(pow(3,e,p)==1 for i,e in enumerate(EXPONENTS,1)
               if (i&j).bit_count()%2)

def allow(p,t):
    aa = A%p
    if not aa:
        assert A%(p*p)!=0
    for sig in (2,-2):
        b = (sig-t)%p
        roots = (b,) if not aa else tuple(
            (b+u)*pow(2,-1,p)%p for u in square_roots(b*b-4*aa*aa,p))
        if any(z and pow(z,(p-1)//2,p)==1 for z in roots):
            return True
    return False

words = data["catalog"]
for p in PRIMES:
    assert int(data["modulus"])%p==0
    cache,keep = {},[]
    for w in words:
        t = w["T_mod"]%p
        if t not in cache:
            cache[t] = allow(p,t)
        if cache[t]:
            keep.append(w)
    words = keep
assert len(words)==999 and {w["T_mod"]%128 for w in words}=={114}
assert sha256(b"".join(sorted(bytes(w["exponents"]) for w in words))).hexdigest()==(
    "034307c4b89e3e48552d8bb30d677e723a4bda8fb5aa11be8968fdee7747ba4c")

raw = Path("chart_audit/menu.json").read_bytes()
assert sha256(raw).hexdigest()==(
    "f1775cb066a8ebd7f45f2f8e89829ea5ee84fd364ad800917219d00cc947b648")
menu = [(int(x["hex"],16),x["e"]) for x in json.loads(raw)["menu"]]
assert prod(f**e for f,e in menu)==A//C
assert all(gcd(p,q)==1 for (p,_),(q,_) in combinations(menu,2))
assert all(e==1 for _,e in menu[44:])
fs = [p for p,_ in menu[44:]]
assert len(fs)==32 and all(gcd(f,6*P*Q)==1 for f in fs)
G,rest = divmod(A,16*C*P*Q)
assert rest==0
rec,(a0,_,_,_) = next(reconstructed())
assert rec["tag"]==1462114907
base = a0//3**rec["phase"]
for p in (2,P,Q,*fs):
    while base%p==0:
        base//=p
assert G%(base*prod(fs))==0 and gcd(base,6*P*Q)==1
assert sha256(format(base,"x").encode()).hexdigest()==(
    "8362566a6df6b74bc67b384d2c2ed8a46f61a3e947756557e8f4006b6df538aa")

fixed = 2*P*Q
cP = base*pow(8*(G%P)*pow(3,N,P),-1,P)%P
cQ = base*pow(8*(G%Q)*pow(3,N,Q),-1,Q)%Q
offset = psi(cP,cQ)
b0,b1 = LOG0(cP),LOG1(cQ)
pm = stock()
ii = [square_roots(-1,p)[0] for p in (P,Q)]
table = {}
for ix,w in enumerate(words):
    roots = []
    for p,h in zip((P,Q),ii):
        assert S%p==p-1
        d = prod(pow(q,e,p) for (q,_),e in zip(pm,w["exponents"]))%p
        inv = pow(d,-1,p)
        rt = sorted({h*(d+s*inv)*z%p for s,z in product((-1,1),repeat=2)}-{0})
        assert len(rt)==4 and all((x*x+w["T_mod"])%p in (2,p-2) for x in rt)
        roots.append(rt)
    for u,v in product(*roots):
        x,y = pow(u,-1,P),pow(v,-1,Q)
        key = (psi(x,y)-offset)%MOD
        if key in table:
            assert table[key][0]==ix
        else:
            table[key] = (ix,LOG0(x),LOG1(y))
assert len(table)==7992
targets = np.array(sorted(table),dtype=np.int64)

def half(atoms):
    # Address, two modular logs, two certified real-log bounds, residue mod 32.
    rows = np.array([[0,0,0,0,0,1]],dtype=np.int64)
    for f in atoms:
        lo,hi = scaled_bounds(f)
        v = rows+np.array([psi(f%P,f%Q),LOG0(f),LOG1(f),lo,hi,0],
                          dtype=np.int64)
        v[:,0]%=MOD
        v[:,1]%=P-1
        v[:,2]%=Q-1
        v[:,5]=(rows[:,5]*(f%32))%32
        rows=np.concatenate((rows,v))
    return rows

left,right = half(fs[:18]),half(fs[18:])
assert len(left)*len(right)==2**32
sort = np.argsort(left[:,0],kind="stable")
keys = left[sort,0]
W = 2*V-2*S
dd = isqrt(W*W-4*A*A)
lo,hi = isqrt((W-dd+1)//2-1)+1,isqrt((W+dd)//2)
lb,hb = scaled_bounds(lo)[0],scaled_bounds(hi)[1]
bl,bh = scaled_bounds(fixed*base)
ct,ledger,physical = Counter(),sha256(),[]

def word(ix):
    d,n,s = 1,0,1
    for (p,cap),e in zip(pm,words[ix]["exponents"]):
        d*=p**e
        n+=s*e
        s*=cap+1
    return d,n

def expand(mask,seq):
    return prod(p for i,p in enumerate(seq) if mask>>i&1)

for j,row in enumerate(right):
    rk,r0,r1,rl,rh,rm = map(int,row)
    query = (targets-rk)%MOD
    l = np.searchsorted(keys,query)
    h = np.searchsorted(keys,query,side="right")
    for q in np.flatnonzero(h>l):
        ix,z0,z1 = table[int(targets[q])]
        for i0 in sort[l[q]:h[q]]:
            i = int(i0)
            _,l0,l1,ll,lh,lm = map(int,left[i])
            ct["address"]+=1
            w0 = (z0-b0-l0-r0)%(P-1)
            w1 = (z1-b1-l1-r1)%(Q-1)
            assert w0%C0==w1%C1==0
            k0,k1 = (w0//C0*53)%68,(w1//C1*27)%76
            assert (k1-k0)%4==0
            klass = (k0+68*(9*((k1-k0)//4)%19))%646
            low = max(1,-((bh+lh+rh-lb)//TICK))
            high = min(N-1,(hb-bl-ll-rl)//TICK)
            k = low+(klass-low)%646
            if k>high:
                continue
            assert k+646>high
            ct["log_phase"]+=1
            ledger.update(i.to_bytes(4,"little")+j.to_bytes(2,"little")+
                          k.to_bytes(2,"little")+ix.to_bytes(2,"little"))
            r = (P*Q*(base%32)*lm*rm*pow(3,k,32))%32
            if r*r%32!=1:
                continue
            ct["dyadic"]+=1
            a = fixed*base*expand(i,fs[:18])*expand(j,fs[18:])*3**k
            b,rem = divmod(A,a)
            assert rem==0
            d,w = word(ix)
            e,rem = divmod(S,d)
            assert rem==0
            U = (a*a+b*b+d*d+e*e)//2
            assert (U%64,U%3)==(27,2) and all(U%p in (1,p-1) for p in (P,Q))
            if not B<U<=V:
                print("HEIGHT_VETO",i,j,k,w,U%2**32)
                continue
            ct["height"]+=1
            x,y = (b-a)//2,(e-d)//2
            assert U==B+2*(x*x+y*y)
            assert 4*((x*(x+a)-y*(y+d))**2+
                      (x*(y+d)+y*(x+a))**2)==U*U-B*B
            assert 4*(((x+a)*x-y*(y+d))**2+
                      ((x+a)*(y+d)+y*x)**2)==U*U-C*C
            ok = []
            for jj,p in enumerate(PRIMES,1):
                vals = [(pow(U,2,p*p)-pow(3,E,p*p))%(p*p) for E in EXPONENTS]
                if all(z and (z%p==0)==bool((r&jj).bit_count()%2)
                       for r,z in enumerate(vals,1)):
                    ok.append(p)
            bad = [(p,r) for p in INERT for r,E in enumerate(EXPONENTS,1)
                   if (pow(U,2,p)-pow(3,E,p))%p==0]
            if not bad:
                ct["inert"]+=1
            assert len(ok)<7 or bad
            def full_valuation(v,p):
                assert v
                j=0
                while v%p==0:
                    v//=p
                    j+=1
                return j
            literal=[tuple(full_valuation(U*U-pow(3,E),p) for E in EXPONENTS) for p in PRIMES]
            assert literal==[(0,)*7]*5+[(0,1,1,1,1,0,0),(1,1,0,1,0,0,1)]
            if not bad:
                assert sha256(format(U,"x").encode()).hexdigest()=="b12d8cebb0a1c0a7f58381ff3ebfb9cfaa924ac118afe9ae5743b2477299fa6b"
            physical.append((i,j,k,w,U%2**32,tuple(ok),tuple(bad)))
            print("PHYSICAL",physical[-1],flush=True)

assert dict(ct)==dict(address=8734,log_phase=9,dyadic=3,height=2,inert=1)
assert ledger.hexdigest()==(
    "8a2fcbf385a400c69850253d8901d77c489f3bd722f72746747adab62da90bd3")
assert physical==[(90406,6276,21833,440478515,576206235,(P,Q),()),
                  (136898,11525,5470,427031480,3686512923,(P,Q),((23,1),))]
print("FINAL",dict(ct),ledger.hexdigest())
