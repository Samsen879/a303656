import json, sys
from hashlib import sha256
from itertools import combinations
from math import gcd, isqrt, prod
from pathlib import Path
import numpy as np

sys.path[:0] = ["independent", "root"]
from rebuild import A,B,C,S,PRIMES,INERT,EXPONENTS,reconstructed
from plus_stock import stock
from exactlogs import scaled_bounds
from plus_joint_certificate import P0 as P,P1 as Q
from phase_quotient import C0,C1,LOG0,LOG1,MOD,PERIOD,psi

N,V,SCALE = 22610,isqrt(2*B*B+25),10**6
M = P*Q
assert PERIOD==1292 and all(pow(3,646,p)==p-1 for p in (P,Q))
assert 4*(2*V-2*S)<17*A
raw = Path("chart_audit/menu.json").read_bytes()
assert sha256(raw).hexdigest()==(
    "f1775cb066a8ebd7f45f2f8e89829ea5ee84fd364ad800917219d00cc947b648")
menu = [(int(r["hex"],16),r["e"]) for r in json.loads(raw)["menu"]]
assert prod(p**e for p,e in menu)==A//C
assert all(gcd(p,q)==1 for (p,_),(q,_) in combinations(menu,2))
fs = [(p,e) for p,e in menu[:44] if p not in (2,P,Q)]
hs = [p for p,e in menu[44:]]
assert len(fs)==41 and len(hs)==32
assert all(e==1 for p,e in menu[44:])
assert prod(e+1 for p,e in fs)==3*2**40
assert 5*prod(p**e for p,e in fs[:7])<2*M

r,(a,_,_,_) = next(reconstructed())
assert r["tag"]==1462114907
home = a//3**r["phase"]
for p in (2,P,Q,*hs):
    while home%p==0:
        home//=p
rem = home
for p,e in fs:
    k=0
    while rem%p==0:
        rem//=p
        k+=1
    assert k<=e
assert rem==1

def sig(d):
    return psi(d%P,d%Q)

sig0 = sig(home)
assert sig0==1991167560
b0,b1 = LOG0(home),LOG1(home)

def half(atoms):
    table = np.array([[0,0,0,0,0]],dtype=np.int64)
    for p,e in atoms:
        lo,hi = scaled_bounds(p)
        step = np.array([sig(p),LOG0(p),LOG1(p),lo,hi],dtype=np.int64)
        blocks = []
        for j in range(e+1):
            v = table+j*step
            v[:,0]%=MOD
            v[:,1]%=P-1
            v[:,2]%=Q-1
            blocks.append(v)
        table=np.concatenate(blocks)
    return table

L,R = half(fs[:20]),half(fs[20:])
assert (len(L),len(R))==(1572864,2097152)
idx = np.argsort(L[:,0],kind="stable")
ls = L[idx,0]
want = (sig0-R[:,0])%MOD
edges0 = np.searchsorted(ls,want)
edges1 = np.searchsorted(ls,want,side="right")
ledger,fiber = sha256(),[]
for j in np.flatnonzero(edges1>edges0):
    for i in idx[edges0[j]:edges1[j]]:
        x,y = int(i),int(j)
        ledger.update(x.to_bytes(4,"little")+y.to_bytes(4,"little"))
        fiber.append((x,y))
assert len(fiber)==863 and ledger.hexdigest()==(
    "180a65f99fdfd7dbc4c9923433d555c6f93501aee249ba9065b5e6d6f640f039")

def body(code,atoms):
    out = 1
    for p,e in atoms:
        code,k = divmod(code,e+1)
        out *= p**k
    assert code==0
    return out

def delta_class(i,j):
    _,x,y,_,_ = map(int,L[i])
    _,u,v,_,_ = map(int,R[j])
    n0,n1 = (b0-x-u)%(P-1),(b1-y-v)%(Q-1)
    assert n0%C0==n1%C1==0
    k0,k1 = (n0//C0*53)%68,(n1//C1*27)%76
    assert (k1-k0)%4==0
    return (k0+68*(9*((k1-k0)//4)%19))%646

W = 2*V-2*S
dd = isqrt(W*W-4*A*A)
amin,amax = isqrt((W-dd+1)//2-1)+1,isqrt((W+dd)//2)
blo,bhi = scaled_bounds(home)
lower = scaled_bounds(amin)[0]-scaled_bounds(amax)[1]
upper = -lower
window,univ = [],{}
for i,j in fiber:
    xlo,xhi = map(int,L[i,3:5])
    ylo,yhi = map(int,R[j,3:5])
    low = -((xhi+yhi-blo-lower)//SCALE)
    high = (upper-xlo-ylo+bhi)//SCALE
    k = low+(delta_class(i,j)-low)%646
    if k>high:
        continue
    assert k+646>high
    D = body(i,fs[:20])*body(j,fs[20:])
    u,v = D*3**max(k,0),home*3**max(-k,0)
    if not (u*amax>=v*amin and u*amin<=v*amax):
        continue
    assert u*pow(v,-1,M)%M in (1,M-1)
    ratio = u*pow(v,-1,32)%32
    window.append((i,j,k,ratio))
    if ratio*ratio%32==1:
        univ[i,j]=k
assert window==[(860207,341996,-140,17),(1218771,608311,0,1),
                (433422,678056,-32,25),(1562061,1334889,-247,31)]
assert univ=={(860207,341996):-140,(1218771,608311):0,(1562061,1334889):-247}
print("FIBER",len(fiber),ledger.hexdigest(),"RELATIVE WINDOW",window)

pm=stock()
def check(a,b,d,e):
    assert a*b==A and d*e==S
    U = (a*a+b*b+d*d+e*e)//2
    assert B<U<=V and (U%64,U%3)==(27,2)
    x,y = (b-a)//2,(e-d)//2
    assert U==B+2*(x*x+y*y)
    assert 4*((x*(x+a)-y*(y+d))**2+
              (x*(y+d)+y*(x+a))**2)==U*U-B*B
    assert 4*(((x+a)*x-y*(y+d))**2+
              ((x+a)*(y+d)+y*x)**2)==U*U-C*C
    rows = []
    for j,p in enumerate(PRIMES,1):
        vals = [(pow(U,2,p*p)-pow(3,E,p*p))%(p*p) for E in EXPONENTS]
        if all(v and (v%p==0)==bool((i&j).bit_count()%2)
               for i,v in enumerate(vals,1)):
            rows.append(p)
    bad = [(p,i) for p in INERT for i,E in enumerate(EXPONENTS,1)
           if (pow(U,2,p)-pow(3,E,p))%p==0]
    minor = tuple(U%p for p in PRIMES[:5])
    assert all(z not in (1,p-1) for p,z in zip(PRIMES[:5],minor))
    return U,rows,bad,minor

for j,p in enumerate(PRIMES[:5],1):
    assert all(pow(3,E,p)==1 for i,E in enumerate(EXPONENTS,1)
               if (i&j).bit_count()%2)

for hi0,hi1,kref,w,tag,key,passes in (
    (90406,6276,21833,440478515,576206235,3437747812,[576206235]),
    (136898,11525,5470,427031480,3686512923,1868026526,[872489051])):
    mask = hi0+(hi1<<18)
    f = 2*P*Q*prod(p for j,p in enumerate(hs) if mask>>j&1)
    d = body(w,pm)
    e,rem = divmod(S,d)
    assert rem==0
    ar = f*home*3**kref
    br,rem = divmod(A,ar)
    assert rem==0 and psi(pow(br,-1,P),pow(br,-1,Q))==key
    assert check(ar,br,d,e)[0]%2**32==tag
    found=[]
    for (i,j),dk in univ.items():
        k = kref+dk
        assert 0<k<N
        a = f*body(i,fs[:20])*body(j,fs[20:])*3**k
        b,rem = divmod(A,a)
        assert rem==0 and psi(pow(b,-1,P),pow(b,-1,Q))==key
        x,y = b*pow(br,-1,P)%P,b*pow(br,-1,Q)%Q
        assert (x,y) in ((1,1),(P-1,Q-1))
        U,rows,bad,minor = check(a,b,d,e)
        assert rows==[P,Q]
        u = U%2**32
        if not bad:
            found.append(u)
        if u==872489051:
            assert U%23==14
            assert sha256(format(U,"x").encode()).hexdigest()==(
                "ad89dd48725d927bb3491a9d02cc05415a70b5a7ceed89387741cc0f76fe9408")
        print("INTEGER",tag,(i,j,k),u,rows,bad,minor)
    assert found==passes
