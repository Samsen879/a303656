from ast import literal_eval
from bisect import bisect_left
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, log, prod
from pathlib import Path
from runpy import run_path
import sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
pins={
    "axes.json":"9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88",
    "verify_axes.py":"f3093ab854e955aa8bd15d6e84f62e4d6536efb47d0397fef4ffb6de5869b364",
    "compact_stock.txt":"5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6",
    "compact_origin_certificate.py":"5fb789fa3101032aae095e337273e8fd9b17a96d58893e0e86c961705c38d15d"}
for k,v in pins.items():
    assert sha256((root/k).read_bytes()).hexdigest()==v
src=run_path(str(root/"verify_axes.py"))
B,C,A,S,E,F,I=[src[k] for k in "B C A S E F I".split()]
atoms=run_path(str(root/"compact_origin_certificate.py"))["atoms"]
P,Q=F[-2:]
m=22610
V=isqrt(2*B*B+25)
H=26*(V-B)
N=69757
n=38*N
assert Q-1==2*n and gcd(38,N)==1
assert A%Q==0 and A%Q**2 and S%Q==Q-1
assert A%13==0 and A%13**2 and -2*S*pow(3*(A//13),-1,13)%13==5
def logs(g,n,p):
    out={}
    r=1
    for i in range(n):
        out[r]=i
        r=r*g%p
    assert len(out)==n and r==1
    return out
L=logs(pow(4,38,Q),N,Q)
L13=logs(2,12,13)
L16={s*3**i%16:i for i,s in product(range(4),(1,-1))}
trace={13*S*(pow(9,k,Q)+pow(9,-k,Q))%Q for k in range(38)}
cut={(26*s-r)%Q for s,r in product((1,-1),trace)}-{0}
orbit=Counter(pow(t,38,Q) for t in cut)
assert (len(trace),len(cut),len(orbit),set(orbit.values()))==(20,38,19,{2})
assert all(pow(t,(Q-1)//2,Q)==1 for t in cut)
for k,row in enumerate(src["axes"]):
    a=int(row["a_hex"],16)
    b,rem=divmod(A,a)
    assert not rem and (169*a*a+b*b)%Q==(4011147,1241798)[k] and (169*a*a+b*b)%Q not in cut
assert 16*13*73*P*Q*C*prod(q**c for q,c in atoms)==A
assert len(atoms)==168 and all(gcd(q,2*3*13*Q)==1 for q,c in atoms)
total=prod(c+1 for q,c in atoms)
assert total==3*2**167
def log_pair(x):
    x%=Q
    assert pow(x,(Q-1)//2,Q)==1
    return L[pow(x,38,Q)],int(pow(x,(Q-1)//4,Q)==Q-1)
def table(q):
    return L[pow(q,76,Q)], L13[q%13]%4, (int(pow(q,(Q-1)//2,Q)==Q-1)-L16[q%16])%2
def rotation(v,j,w,mask):
    step=176*j
    return ((v<<step)&mask)|(v>>(w-step)) if j else v

import numpy as np
from time import monotonic
D=44
capstock=atoms[:D]
extra=atoms[D:D+4]
assert len(extra)==4 and all(c==1 for q,c in extra)
extra_free=prod(q for q,c in extra)
free=prod(q**c for q,c in capstock)
stock=[(int(q,16),cap) for q,cap in literal_eval((root/"compact_stock.txt").read_text())]
def comp(i,part):
    z=1
    for q,c in part:
        i,e=divmod(i,c+1)
        z*=q**e
    assert not i
    return z
act_a=int(src["axes"][0]["a_hex"],16)
pivot=16*13*73*P*Q
old_base=act_a//gcd(act_a,pivot*free)
A0=A//C
base,rem=divmod(A0,pivot*free*old_base)
assert not rem and base*old_base*pivot*free==A0
reflected44=base
base//=gcd(base,extra_free)
assert A0%(pivot*free*extra_free*base)==0
M=32*879*69757
coef=[M//q*pow(M//q,-1,q) for q in (32,879,69757)]
def make_log(p,g,n):
    w=isqrt(n)+1
    tab={}
    u=1
    for i in range(w):
        tab[u]=i
        u=u*g%p
    step=pow(g,-w,p)
    def dlog(x):
        u=x%p
        for i in range(w):
            j=tab.get(u)
            if j is not None:
                k=(i*w+j)%n
                assert pow(g,k,p)==x%p
                return k
            u=u*step%p
        raise AssertionError(x%p)
    return dlog
np0,nq0=(P-1)//2,(Q-1)//2
lp,lq=make_log(P,49,np0),make_log(Q,4,nq0)
assert (lp(9),lq(9))==(126576,2162467)
W=53
W2=W*W
logW=logs(9,26,W)
def raw(q):
    return lp(q*q),lq(q*q),L13[q%13],L16[q%16],logW[q*q%W]
def project(v):
    p,q,r,s,w=v
    return ((coef[0]*(p-16*q)+coef[1]*p+coef[2]*q)%M,r%4,(q-s)%2,(w-s)%2)
weights=[raw(q) for q,c in capstock]
split=D//2
def half(part,vals):
    keys=np.zeros(1,dtype=np.int64)
    for (_,cap),v in zip(part,vals):
        x,y,z,w=project(v)
        J=keys//16
        r=keys//4%4
        s=keys//2%2
        t=keys%2
        keys=np.concatenate([keys]+[((((J+e*x)%M)*4+(r+e*y)%4)*2+(s+e*z)%2)*2+(t+e*w)%2 for e in range(1,cap+1)])
    return keys
def read(i,part,weights):
    A,B,C,D,W1=0,0,0,0,0
    for (_,cap),(a,b,c,d,w) in zip(part,weights):
        i,e=divmod(i,cap+1)
        A+=e*a
        B+=e*b
        C+=e*c
        D+=e*d
        W1+=e*w
    assert not i
    return A,B,C,D,W1
left=half(capstock[:split],weights[:split])
order=np.argsort(left)
left=left[order]
starts=np.flatnonzero(np.r_[True,left[1:]!=left[:-1]])
kvals=left[starts]
bits=(len(kvals)*2).bit_length()
size=1<<bits
slots=np.full(size,-1,dtype=np.int32)
knuth=np.uint64(11400714819323198485)
def hp(v):
    return ((v.astype(np.uint64)*knuth)>>(64-bits)).astype(np.int64)
ids=np.arange(len(starts),dtype=np.int32)
pos=hp(kvals)
while len(ids):
    empty=slots[pos]<0
    if np.any(empty):
        idx=np.flatnonzero(empty)
        _,take=np.unique(pos[idx],return_index=True)
        chosen=idx[take]
        slots[pos[chosen]]=ids[chosen]
        empty[:]=True
        empty[chosen]=False
        ids=ids[empty]
        pos=pos[empty]
    pos=(pos+1)&(size-1)
right=half(capstock[split:],weights[split:])
print("SPLIT",len(left),len(right),len(starts),flush=True)
def lookup(values):
    ii=np.arange(len(values),dtype=np.int32)
    pos=hp(values)
    matches=[]
    while len(ii):
        at=slots[pos]
        hit=(at>=0)&(kvals[at]==values[ii])
        matches.extend(zip(ii[hit].tolist(),at[hit].tolist()))
        remain=(at>=0)&~hit
        ii=ii[remain]
        pos=(pos[remain]+1)&(size-1)
    return sorted(matches)
def hsolve(goal,old):
    dP,dQ,dR,dS=[a-b for a,b in zip(goal,old)]
    assert dP%14064==0 and dQ%69757==0 and dR%4==0
    hP=(dP//14064)*pow(9,-1,34)%34
    hQ=(dQ//69757)*pow(31,-1,38)%38
    assert (hQ-hP)%2==0
    h=hP+34*((hQ-hP)//2*9%19)
    h+=646*((dR//4-h)%3)
    if h%4!=dS%4:
        h+=1938
    assert h%34==hP and h%38==hQ and h%4==dS%4 and h%3==(dR//4)%3
    return h
def band(D,budget):
    j=isqrt(budget)
    w=j*j+52*D
    r=isqrt(w)
    return (r+(r*r<w)-j+25)//26,(r+j)//26
def scope(BAS,lo,hi):
    # Middle k for which some core in [BAS,BAS*free] can meet the band.
    L,U=1,m
    while L<U:
        h=(L+U)//2
        if BAS*free*3**h<lo:L=h+1
        else:U=h
    loh=L
    L,U=1,m
    while L<U:
        h=(L+U)//2
        if BAS*3**h<=hi:L=h+1
        else:U=h
    return loh,L-1
def exact(a,d):
    b,rem=divmod(A,a)
    assert not rem
    t,rem=divmod(S,d)
    assert not rem
    L0,R0=b-13*a,t-13*d
    x,r=divmod(3*L0+2*R0,26)
    y,s=divmod(3*R0-2*L0,26)
    assert r==s==0
    U=B+2*(x*x+y*y)
    assert 26*U==169*(a*a+d*d)+b*b+t*t and (U%64,U%3)==(27,2) and B<U<=V
    rows=[]
    for j,p in enumerate(F,1):
        rr=[(pow(U,2,p*p)-pow(3,e,p*p))%(p*p) for e in E]
        if all(r and (r%p==0)==bool((i&j).bit_count()%2) for i,r in enumerate(rr,1)):
            rows.append(p)
    bad=[(i,p)for i,e in enumerate(E,1)for p in I if pow(U,2,p)==pow(3,e,p)]
    def mul(x,y,r,s):
        return 2*(x*r-y*s),2*(x*s+y*r)
    G=mul(x,y,x+3*a+2*d,y-2*a+3*d)
    K=mul(x+3*a,y-2*a,x+2*d,y+3*d)
    assert sum(w*w for w in G)==U*U-B*B and sum(w*w for w in K)==U*U-C*C
    assert tuple(v-u for u,v in zip(G,K))==(24*a*d,10*a*d)
    return U,rows,bad

RJ=right//16
RE=right//4%4
RH=right//2%2
RW=right%2
roots=(1,25,28,52)
ds=comp(667361,stock[:19])*comp(110812,stock[19:])*C
ts,rem=divmod(S,ds)
assert not rem and ds%3==0 and ds%(C*3)
R53=(169*ds*ds+ts*ts)%W2
assert R53==974 and W==F[4]
targets53=tuple(sorted({logW[u*u%W] for u in roots}))
assert targets53==(0,4)
assert H>(13*ds-ts)**2
L,R=band(A,H-(13*ds-ts)**2)
values={1:[],25:[],28:[],52:[]}
for u in range(1,W2):
    if u%W==0:
        continue
    v=A*pow(u,-1,W2)%W2
    U=((169*u*u+v*v+R53)*pow(26,-1,W2))%W2
    cells=[(pow(U,2,W2)-pow(3,e,W2))%W2 for e in E]
    if all(r and (r%W==0)==bool((j&5).bit_count()%2) for j,r in enumerate(cells,1)):
        values[u%W].append(u)
mask53=set().union(*values.values())
assert all(len(a)==49 for a in values.values()) and len(mask53)==196
print("53_TABLE",roots,targets53,len(mask53),[sorted(set(range(W))-set((x-r)//W for x in values[r])) for r in roots],flush=True)
assert pow(3,50388,W2)==1432
def component_mod(i,part,p):
    z=1
    for q,c in part:
        i,e=divmod(i,c+1)
        z=z*pow(q,e,p)%p
    assert not i
    return z

plus=[(169*ds*ds+ts*ts)%p for p in (P,Q)]
expected={
    (0,15):[6618,17,16,0,0,0],
    (1,15):[6508,22,19,0,0,0],
    (0,7):[6818,25,21,0,0,0],
    (1,7):[6512,25,22,0,0,0],
    (0,11):[7016,21,21,0,0,0],
    (1,11):[6794,20,20,0,0,0],
    (0,13):[6728,14,12,0,0,0],
    (1,13):[6736,18,16,0,0,0],
    (0,14):[6518,23,23,0,0,0],
    (1,14):[6864,26,23,0,0,0],
    (0,3):[6630,24,20,0,0,0],
    (1,3):[6480,21,19,0,0,0],
    (0,5):[6700,24,22,0,0,0],
    (1,5):[6618,25,23,0,0,0],
    (0,6):[6784,15,14,0,0,0],
    (1,6):[6684,27,26,0,0,0],
    (0,9):[6702,18,17,0,0,0],
    (1,9):[6748,22,21,1,1,0],
    (0,10):[6720,23,20,0,0,0],
    (1,10):[6806,25,23,0,0,0],
    (0,12):[6556,28,28,0,0,0],
    (1,12):[6600,25,24,0,0,0],
    (0,1):[6590,23,22,0,0,0],
    (1,1):[6836,21,20,0,0,0],
    (0,2):[6684,16,13,0,0,0],
    (1,2):[6774,21,18,0,0,0],
    (0,4):[6802,11,11,0,0,0],
    (1,4):[6660,17,17,0,0,0],
    (0,8):[7012,28,26,1,1,0],
    (1,8):[6566,17,16,0,0,0],
    (0,0):[6616,11,11,0,0,0],
    (1,0):[6820,16,15,0,0,0],
}
def test(e,pattern):
    K=13*2*73**e*P*Q
    BAS=base*K*prod(q for j,(q,_) in enumerate(extra) if (pattern>>j)&1)
    bc=A0//BAS
    assert bc*BAS==A0
    off=(-lp(bc*bc),-lq(bc*bc),L13[(BAS//13)%13],L16[(BAS//2)%16],logW[BAS*BAS%W])
    loh,hih=scope(BAS,L,R)
    assert 1<=loh<=hih<m
    stats=[0,0,0,0,0,0]
    terminal=[]
    for sp,sq in product((1,-1),repeat=2):
        Mp,Mq=(26*sp-plus[0])%P,(26*sq-plus[1])%Q
        if not Mp or not Mq:
            continue
        goal=(-lp(Mp),-lq(Mq),L13[ds*pow(5,-1,13)%13],2,targets53[0])
        X,Y,Z,W1=project([a-b for a,b in zip(goal,off)])
        assert project([a-b for a,b in zip((*goal[:4],targets53[1]),off)])==(X,Y,Z,W1)
        keys=((((X-RJ)%M)*4+(Y-RE)%4)*2+(RH^Z))*2+(RW^W1)
        for j,index in lookup(keys):
            i0=starts[index]
            i1=starts[index+1] if index+1<len(starts) else len(left)
            b1=read(j,capstock[split:],weights[split:])
            for i in order[i0:i1].tolist():
                b0=read(i,capstock[:split],weights[:split])
                local=[a+b+c for a,b,c in zip(off,b0,b1)]
                phase=hsolve(goal[:4],local[:4])
                for z in targets53:
                    stats[0]+=1
                    delta=z-local[4]-phase
                    assert delta%2==0
                    k=phase+3876*((delta//2)%13)
                    assert (local[4]+k)%26==z and k%3876==phase and 0<=k<50388
                    if not loh<=k<=hih:continue
                    stats[1]+=1
                    a_mod=BAS*component_mod(i,capstock[:split],W2)*component_mod(j,capstock[split:],W2)*pow(3,k,W2)%W2
                    if a_mod not in mask53:continue
                    stats[2]+=1
                    Anew=BAS*comp(i,capstock[:split])*comp(j,capstock[split:])*3**k
                    assert Anew%W2==a_mod
                    if not L<=Anew<=R:continue
                    stats[3]+=1
                    U,rows,bad=exact(Anew,ds)
                    assert U%W==1 and (U%P,U%Q)==(sp%P,sq%Q)
                    assert W in rows
                    if P in rows and Q in rows:
                        stats[4]+=1
                        if not bad:
                            stats[5]+=1
                    rec=(e,pattern,i,j,k,sp,sq,z,U%2**32,rows,bad,
                         sha256(format(U,"x").encode()).hexdigest())
                    print("TRIAL",rec,flush=True)
                    terminal.append(rec)
        del keys
    digest=sha256(repr(terminal).encode()).hexdigest()
    d0="4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945"
    terminal_digests={
        (1,9):"e8b925180a4b413de41bab646ff83938c8793cb23ee787f5aa49088f2b6caf42",
        (0,8):"64a7e1515acf4f059a7d256785b8b5d7e6511ffe60af25f5f4afc310c62631ef",
    }
    assert stats==expected[e,pattern] and digest==terminal_digests.get((e,pattern),d0)
    print("CASE",e,pattern,loh,hih,stats,digest,flush=True)
    return stats[-1]
oldmask=sum((1<<j) for j,(q,_) in enumerate(extra) if reflected44%q==0)
print("CHAMBER",[(44+j,q) for j,(q,_) in enumerate(extra)],oldmask,flush=True)
for pattern in sorted(range(16),key=lambda a:((a^oldmask).bit_count(),a)):
    for e in (0,1):
        assert test(e,pattern)==0
