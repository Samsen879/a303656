from collections import Counter
from hashlib import sha256
from itertools import product
from math import gcd, prod
from pathlib import Path
import sys
import numpy as np

raw = Path(sys.argv[1]).read_bytes()
assert sha256(raw).hexdigest() == (
    "ed24fce486e16634b514d7aae09830b81285b24501cab1c828f1a62e987948e1")
ns = {}
exec(raw.decode().split("# Global common-address classes",1)[0],ns)
LL,RR,PH,prep,tag,oldscore = (
    ns[q] for q in ("LL","RR","phases","prepared","label","score"))
phi = (0,0)
B = (7,19,31,11,71)
P = (43,127,271)

def order(g,p):
    return next(i for i in range(1,p) if pow(g,i,p)==1)

axes = {p:(order(9,p),order(pow(5,18,p),p)) for p in P}
assert axes == {43:(21,7),127:(63,7),271:(15,3)}
reads = [{tag(phi,u,0,p):u for u in range(d)}
         for p,d in zip(B,(3,9,15))]
assert list(map(len,reads))==[3,9,15]

L = np.array([[tag(phi,u,0,7)!=a and tag(phi,u,0,19)!=b
               for u in range(9)] for a,b in LL],dtype=np.int64)
L9,LID = np.unique(L,axis=0,return_inverse=True)
L3 = np.array([[sum(row[i::3]) for i in range(3)] for row in L9],
              dtype=np.int64)
V3,V3ID = np.unique(L3,axis=0,return_inverse=True)
assert (len(L9),len(V3))==(31,13)

uv = tuple(product(range(35),range(5)))
bc = np.array(list(product(range(11),range(71))))
N = ((bc[:,0,None]!=[tag(phi,u,v,11) for u,v in uv]) &
     (bc[:,1,None]!=[tag(phi,u,v,71) for u,v in uv]))
N = N.reshape(-1,35,5).sum(axis=2,dtype=np.int64)
T = np.stack([N[:,[(15*j+21*f)%35 for j in range(7)]]
              for f in range(5)],axis=1)
A,D = T.sum(axis=1),T.sum(axis=2)

lift = {}
for p,(a,b) in axes.items():
    H = np.zeros((a,p),dtype=np.int64)
    for u,v in product(range(a),range(b)):
        H[u,tag(phi,u,v,p)] += 1
    lift[p] = H

def counts(p,Z,r):
    i,f = r%3,r%5
    if p==271:
        C = Z[None,:,None]*D[:,None,:]
        if r>=0:
            C[:,i,f] = 0
        u = np.arange(15)
        return C[:,u%3,u%5]
    m = len(Z)
    C = Z[None,:,None]*A[:,None,:]
    if r>=0:
        C[:,i::3,:] -= Z[None,i::3,None]*T[:,None,f,:]
    u = np.arange(m*7)
    return C[:,u%m,u%7]

tables = {}
for p in P:
    left = L9 if p==127 else V3
    tab = np.empty((len(left),16,781,3),dtype=np.int64)
    b = axes[p][1]
    for l,Z in enumerate(left):
        for q,r in enumerate(range(-1,15)):
            H = counts(p,Z,r)@lift[p]
            n = H.sum(axis=1)
            assert np.all(n%b==0) and int(n.max())**2<2**63
            tab[l,q] = np.column_stack((n//b,(H*H).sum(axis=1),H.max(axis=1)))
    tables[p] = tab

combined = np.empty((len(L9),16,781,7),dtype=np.int64)
combined[:,:,:,0] = tables[127][:,:,:,0]
for j,p in enumerate(P):
    tab = tables[p] if p==127 else tables[p][V3ID]
    assert np.array_equal(tab[:,:,:,0],combined[:,:,:,0])
    combined[:,:,:,1+2*j:3+2*j] = tab[:,:,:,1:]

# Independent literal reference on all physical addresses of this phase.
u = np.arange(315)
labels = {p:np.array([tag(phi,int(x),0,p) for x in u]) for p in B[:3]}
Lref = np.array([(labels[7]!=a)&(labels[19]!=b) for a,b in LL],
                dtype=np.int16)
ri = np.array([reads[2].get(a,-1)+1 for a,_,_ in RR])
bi = np.array([b*71+c for _,b,c in RR])
Rref = N[bi][:,u%35].astype(np.int16)*(
    np.array([a for a,_,_ in RR])[:,None]!=labels[31][None,:])
Kref = Lref@Rref.T
K = combined[LID[:,None],ri[None,:],bi[None,:],0]
l0,r0 = prep[PH.index(phi)]
old = np.array(l0,dtype=np.int16)@np.array(
    [oldscore(r0(*t)) for t in RR],dtype=np.int16).T
assert Kref.size==prod(B)==3220063
assert np.array_equal(Kref,K) and np.array_equal(Kref,old)
assert (int(K.min()),int(K.max()))==(645,1575)
assert len(np.unique(combined.reshape(-1,7),axis=0))==173004

silent7 = np.array([a not in reads[0] for a,_ in LL])
assert int(K[~silent7].max())<=1050
left = np.unique(LID[silent7])
assert (len(left),len(np.unique(V3ID[left])))==(10,4)
assert len(np.unique(combined[left].reshape(-1,7),axis=0))==70624

def literal_control(addr):
    l = LID[LL.index(addr[:2])]
    r = reads[2].get(addr[2],-1)
    q = addr[3]*71+addr[4]
    W = [(u,v) for u,v in product(range(315),range(5))
         if all(tag(phi,u,v,p)!=t for p,t in zip(B,addr))]
    out = []
    for p,(a,b) in axes.items():
        Z = L9[l] if p==127 else V3[V3ID[l]]
        H = (counts(p,Z,r)@lift[p])[q]
        literal = Counter(tag(phi,u+315*j,v+5*f,p) for u,v in W
                          for j,f in product(range(a//gcd(a,315)),
                                             range(b//gcd(b,5))))
        assert all(literal[y]==H[y] for y in range(p))
        out.append((p,sum(literal.values()),sum(w*w for w in literal.values()),
                    max(literal.values())))
    return len(W),out

assert literal_control((2,10,20,0,0)) == (770,[
    (43,5390,763700,170),(127,5390,288400,95),(271,2310,252350,210)])

# Test phase (0,0) against all eligible phases in slice 23.
J = tuple(ns["eligible"](23))
assert PH[J[0]]==phi
rows = np.flatnonzero(silent7 & np.array([b in reads[1] for _,b in LL]))
cols = np.flatnonzero(ri>0)
best = K[np.ix_(rows,cols)]
wins = np.ones(best.shape,dtype=bool)
for i in J[1:]:
    l,r = prep[i]
    other = np.array(l,dtype=np.int16)[rows]@np.array(
        [oldscore(r(*RR[c])) for c in cols],dtype=np.int16).T
    wins &= best>=other
assert int(wins.sum())==23430
l,r = map(int,np.argwhere(wins)[0])
addr = LL[int(rows[l])]+RR[int(cols[r])]
assert addr==(6,8,2,0,0)
result = literal_control(addr)
assert result==(1330,[
    (43,9310,2195900,305),(127,9310,821800,125),(271,3990,465500,210)])
for i in J:
    n = sum(all(tag(PH[i],u,v,p)!=t for p,t in zip(B,addr))
            for u,v in product(range(315),range(5)))
    assert n<=result[0]
print("complete phase",Kref.size,"signatures",173004,70624)
print("active winner",int(wins.sum()),addr,result)
