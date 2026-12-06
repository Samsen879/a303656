from ast import literal_eval
from collections import Counter
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, lcm, prod
from pathlib import Path
from runpy import run_path
import sys

root = Path(sys.argv[1])
pins = {
    "axes.json": "9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88",
    "verify_axes.py": "f3093ab854e955aa8bd15d6e84f62e4d6536efb47d0397fef4ffb6de5869b364",
    "compact_stock.txt": "5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6",
    "compact_origin_certificate.py": "5fb789fa3101032aae095e337273e8fd9b17a96d58893e0e86c961705c38d15d",
}
for name,digest in pins.items():
    assert sha256((root/name).read_bytes()).hexdigest()==digest
src = run_path(str(root/"verify_axes.py"))
B,C,A,S,E,F,I = [src[k] for k in "B C A S E F I".split()]
atoms = run_path(str(root/"compact_origin_certificate.py"))["atoms"]
P,Q = F[-2:]
m = 22610
H = 26*(isqrt(2*B*B+25)-B)
N = 69757
n = 38*N
assert Q-1==2*n and gcd(38,N)==1
assert A%Q==0 and A%Q**2 and S%Q==Q-1
assert A%13==0 and A%13**2 and -2*S*pow(3*(A//13),-1,13)%13==5
assert 16*13*73*P*Q*C*prod(q**c for q,c in atoms)==A
assert len(atoms)==168 and all(gcd(q,2*3*13*Q)==1 for q,c in atoms)
total = prod(c+1 for q,c in atoms)
assert total==3*2**167

def logs(g,n,p):
    out = {}
    r = 1
    for i in range(n):
        out[r] = i
        r = r*g%p
    assert len(out)==n and r==1
    return out

L = logs(pow(4,38,Q),N,Q)
L13 = logs(2,12,13)
L16 = {s*3**i%16:i for i,s in product(range(4),(1,-1))}
traces = {13*S*(pow(9,k,Q)+pow(9,-k,Q))%Q for k in range(38)}
cut = {(26*s-r)%Q for s,r in product((1,-1),traces)}-{0}
orbit = Counter(pow(t,38,Q) for t in cut)
assert (len(traces),len(cut),len(orbit),set(orbit.values()))==(20,38,19,{2})
assert all(pow(t,(Q-1)//2,Q)==1 for t in cut)
for k,row in enumerate(src["axes"]):
    a = int(row["a_hex"],16)
    b,rem = divmod(A,a)
    M = (169*a*a+b*b)%Q
    assert not rem and M==(4011147,1241798)[k] and M not in cut

def log_pair(x):
    x %= Q
    assert pow(x,(Q-1)//2,Q)==1
    return L[pow(x,38,Q)],int(pow(x,(Q-1)//4,Q)==Q-1)

def table(q):
    return (L[pow(q,76,Q)],L13[q%13]%4,
            (int(pow(q,(Q-1)//2,Q)==Q-1)-L16[q%16])%2)

def packed(size,rows,labels):
    width = 176*size
    mask = (1<<width)-1
    D = [1]+[0]*(rows-1)
    for a,b,c,cap in labels:
        T = D.copy()
        for e in range(1,cap+1):
            j = 176*(e*a%size)
            for k,value in enumerate(D):
                r = 2*((k//2+e*b)%4)+(k+e*c)%2
                shifted = (((value<<j)&mask)|(value>>(width-j))) if j else value
                T[r] += shifted
        D = T
    assert sum(v%((1<<176)-1) for v in D)==total
    return [v.to_bytes(width//8,"little") for v in D]

def get(row,j):
    return int.from_bytes(row[22*j:22*(j+1)],"little")

assert lcm(38,3,4)==228 and m%38==0 and m%4==2
assert len(logs(9,38,Q))==38 and L13[3]==4
assert all((169*d*d+(S*pow(d,-1,128))**2)%128==26 for d in range(1,128,2))
for h,u in product((1,3),range(1,16,2)):
    v = (A//16)*pow(u,-1,16)%16
    a,b = 2**h*u,2**(4-h)*v
    assert ((169*a*a+b*b)%128==36)==(L16[u]==(2 if h==1 else 0))

D = packed(N,8,[(*table(q),c) for q,c in atoms])
assert sha256(b"".join(D)).hexdigest()==(
    "aec3dd52a38a6a1bba0e1b076490f506d105b330905b5b9ae1e7af3cb5c51538")
assert all(get(row,j)>0 for row in D for j in range(N))
A0 = A//C
anchors = [(h,e,f,g,13*2**h*73**e*P**f*Q**g)
           for h,e,f,g in product((1,3),(0,1),(0,1),(0,1))]

def target_count(K,h,g,d,M):
    want,wp = log_pair(M)
    active = (A0//K if g else 13*K)%Q
    old,op = log_pair(active*active)
    orient = L13[d*pow(5,-1,13)%13]-L13[(K//13)%13]
    dyad = (2 if h==1 else 0)-L16[(K//2**h)%16]
    row = 2*(orient%4)+(wp-op-dyad)%2
    return get(D[row],(-1 if g else 1)*(want-old)%N)

def component(i,part):
    out = 1
    for q,c in part:
        i,e = divmod(i,c+1)
        out *= q**e
    assert not i
    return out

stock = [(int(q,16),c) for q,c in literal_eval((root/"compact_stock.txt").read_text())]
assert prod(q**c for q,c in stock)*C==S
menu = atoms[:34]
a_ref = int(src["axes"][0]["a_hex"],16)
base = a_ref//gcd(a_ref,prod(q**c for q,c in menu))
controls = [
    (0,587364,139218,84681,1057,17,2248739291,1084720398823896034,
     "eaab07dea06bdba2479f7d63cca35756fd1905f50e633ebaee35fa15e0b9da10",
     "da2a5015070897a2f40774fa8445b19c362e8799c8c19bfcaa8d4384b63c729f"),
    (m,667361,110812,117915,4678,8,1555109659,1110222034229750514,
     "d5c0cfe47502d1d1087b422756a7eeb6476a655eaa694546e04bab152f5cbf2a",
     "857ebf4b1b4e82b279d1b3c156abec4228d72ba89011e4c198575e7cc971b8b0"),
]
for ell,d1,d2,a1,a2,k,tag,height,digest,counts_digest in controls:
    d = component(d1,stock[:19])*component(d2,stock[19:])*3**ell
    t,rem = divmod(S,d)
    assert not rem and 16*(13*d-t)**2<=H
    assert pow(d,76,Q)==pow(S*pow(13,-1,Q),38,Q)
    R = (169*d*d+t*t)%Q
    counts = [target_count(K,h,g,d,M) for h,e,f,g,K in anchors
              for sign in (1,-1) if (M:=(26*sign-R)%Q)]
    assert len(counts)==32 and sha256(repr(counts).encode()).hexdigest()==counts_digest
    print("MOVING",ell,sum(counts),flush=True)

    a = base*component(a1,menu[:17])*component(a2,menu[17:])*3**k
    b,rem = divmod(A,a)
    assert not rem and 0<k<m and (169*a*a+b*b)%Q==(26-R)%Q
    L0,R0 = b-13*a,t-13*d
    x,r = divmod(3*L0+2*R0,26)
    y,s = divmod(3*R0-2*L0,26)
    assert r==s==0
    U = B+2*(x*x+y*y)
    assert 26*U==169*(a*a+d*d)+b*b+t*t and (U%3,U%64)==(2,27)

    def mul(x,y,r,s):
        return 2*(x*r-y*s),2*(x*s+y*r)

    G = mul(x,y,x+3*a+2*d,y-2*a+3*d)
    K = mul(x+3*a,y-2*a,x+2*d,y+3*d)
    assert sum(w*w for w in G)==U*U-B*B and sum(w*w for w in K)==U*U-C*C
    assert tuple(v-u for u,v in zip(G,K))==(24*a*d,10*a*d)
    nn,bb = 25+U*U,25+B*B
    assert bb<nn<=2*bb and 10**18*nn//bb==height
    rows = []
    for j,p in enumerate(F,1):
        rr = [(pow(U,2,p*p)-pow(3,e,p*p))%(p*p) for e in E]
        if all(r and (r%p==0)==bool((i&j).bit_count()%2) for i,r in enumerate(rr,1)):
            rows.append(p)
    assert rows==[Q] and all(pow(U,2,p)!=pow(3,e,p) for e,p in product(E,I))
    assert U%2**32==tag and sha256(format(U,"x").encode()).hexdigest()==digest
    print("CONTROL",ell,k,tag,U%P,U%Q,flush=True)

# Full square-group histogram for fixed minus endpoints.
B0 = isqrt(n)+1
baby = {}
r = 1
for i in range(B0):
    baby[r] = i
    r = r*4%Q
jump = pow(4,-B0,Q)

def dlog(v):
    w = v%Q
    for i in range(B0):
        j = baby.get(w)
        if j is not None:
            x = (i*B0+j)%n
            assert pow(4,x,Q)==v%Q
            return x
        w = w*jump%Q
    raise AssertionError(v)

raw = packed(n,1,[(dlog(q*q),0,0,c) for q,c in atoms])[0]
assert sha256(raw).hexdigest()==(
    "557e47650152bcada2e73b9304de40886fba63a6fef9cfebb4e26aae932b6fca")
target_logs = [dlog(t) for t in cut]
records = []
for h,e,f,g,K in anchors:
    for k in (0,m):
        z = K*3**k
        active = (A//z if g else 13*z)%Q
        offset = dlog(active*active)
        indices = [(-1 if g else 1)*(v-offset)%n for v in target_logs]
        records.append((h,e,f,g,k,sum(get(raw,i) for i in indices)))
assert sha256(repr(records).encode()).hexdigest()==(
    "e15fdc4c1a1b1fe45ff67b0bd4f5b663c67b2fcc822e4e50dc1b6428b5edafbc")
print("ENDPOINT",sum(t[-1] for t in records))
