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
def raw(q):
    return lp(q*q),lq(q*q),L13[q%13],L16[q%16]
def project(v):
    p,q,r,s=v
    return ((coef[0]*(p-16*q)+coef[1]*p+coef[2]*q)%M,r%4,(q-s)%2)
weights=[raw(q) for q,c in capstock]
split=D//2
def half(part,vals):
    keys=np.zeros(1,dtype=np.int64)
    for (_,cap),v in zip(part,vals):
        x,y,z=project(v)
        J=keys//8
        r=keys//2%4
        s=keys%2
        keys=np.concatenate([keys]+[(((J+e*x)%M)*4+(r+e*y)%4)*2+(s+e*z)%2 for e in range(1,cap+1)])
    return keys
def read(i,part,weights):
    A,B,C,D=0,0,0,0
    for (_,cap),(a,b,c,d) in zip(part,weights):
        i,e=divmod(i,cap+1)
        A+=e*a;B+=e*b;C+=e*c;D+=e*d
    assert not i
    return A,B,C,D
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
RJ=right//8
RE=right//2%4
RH=right%2
def test(d,ell,anchors):
    t=S//d
    lo,hi=band(A,H-(13*d-t)**2)
    plus=[(169*d*d+t*t)%p for p in (P,Q)]
    exacts=[]
    for anchor in anchors:
        h,e,f,g=anchor
        K=13*2**h*73**e*P**f*Q**g
        BAS=base*K
        bc=A0//BAS
        assert bc*BAS==A0
        sigP,sigQ=1-2*f,1-2*g
        off=(sigP*lp(((13*BAS) if not f else bc)**2),
             sigQ*lq(((13*BAS) if not g else bc)**2),
             L13[(BAS//13)%13],L16[(BAS//2**h)%16])
        loh,hih=scope(BAS,lo,hi)
        assert hih-loh<3876
        stats=[0,0,0,0]
        for sp,sq in product((1,-1),repeat=2):
            Mp,Mq=(26*sp-plus[0])%P,(26*sq-plus[1])%Q
            if not Mp or not Mq:continue
            goal=(sigP*lp(Mp),sigQ*lq(Mq),L13[d*pow(5,-1,13)%13],2 if h==1 else 0)
            X,Y,Z=project([a-b for a,b in zip(goal,off)])
            keys=(((X-RJ)%M)*4+(Y-RE)%4)*2+(RH^Z)
            for j,index in lookup(keys):
                i0=starts[index]
                i1=starts[index+1] if index+1<len(starts) else len(left)
                b1=read(j,capstock[split:],weights[split:])
                for i in order[i0:i1].tolist():
                    stats[0]+=1
                    b0=read(i,capstock[:split],weights[:split])
                    old=[a+b+c for a,b,c in zip(off,b0,b1)]
                    phase=hsolve(goal,old)
                    k=loh+(phase-loh)%3876
                    if k>hih:continue
                    stats[1]+=1
                    z=BAS*comp(i,capstock[:split])*comp(j,capstock[split:])*3**k
                    if not lo<=z<=hi:continue
                    stats[2]+=1
                    U,rows,bad=exact(z,d)
                    if P in rows and Q in rows:
                        stats[3]+=1
                    r=(ell,anchor,i,j,k,sp,sq,U%2**32,rows,bad,
                       sha256(format(U,"x").encode()).hexdigest())
                    print("HIT",r,flush=True)
                    if P in rows and Q in rows and not bad:
                        exacts.append(r)
            del keys
        expected={
            (0,0):(22435,22609,[6571,295,3,3]),
            (0,1):(22431,22609,[6666,350,3,3]),
            (m,0):(22435,22609,[6663,310,2,2]),
            (m,1):(22431,22609,[6619,321,3,3]),
        }
        assert (loh,hih,stats)==expected[ell,e]
        print("SCOPE",ell,anchor,loh,hih,stats,flush=True)

    return exacts

anchors=[(1,e,1,1) for e in (0,1)]
old=[
    (0,587364,139218,(3,1,0,0),815214,3496811,8,3846546331),
    (m,667361,110812,(3,0,0,0),1253513,1025819,24,1006844955),
]
for ell,d1,d2,anchor,i,j,k,tag in old:
    d=comp(d1,stock[:19])*comp(d2,stock[19:])*3**ell
    t,rem=divmod(S,d)
    assert not rem and pow(d,76,Q)==pow(S*pow(13,-1,Q),38,Q)
    h,e,f,g=anchor
    K=13*2**h*73**e*P**f*Q**g
    a=old_base*K*comp(i,capstock[:split])*comp(j,capstock[split:])*3**k
    U,rr,bad=exact(a,d)
    assert U%2**32==tag and rr==[P,Q] and not bad
    b,rem=divmod(A,a)
    assert not rem and b%13
    L,R=band(A,H-(13*d-t)**2)
    a_back,kb=13*b,0
    while a_back%3==0:
        a_back//=3
        kb+=1
    assert kb==m-k
    # The pure reflected line has just these exact ordinary-height slots.
    pure_slots=[]
    for j in range(max(1,kb-16),min(m,kb+16)):
        u=a_back*3**j
        if not L<=u<=R:continue
        v,r=divmod(A,u)
        assert r==0
        T=169*(u*u+d*d)+v*v+t*t
        pure_slots.append((j,j-kb,(3*v*d+2*S)%13,(T-26*27)%128,
                      T%P in (26,P-26),T%Q in (26,Q-26)))
    # The endpoints of the tested phase interval bracket the height band.
    assert a_back*3**(kb-16)<L and a_back*3**(kb+15)>R
    print("PURE_REFLECT",tag,pure_slots,flush=True)
    found=test(d,ell,anchors)
    assert sorted(r[7] for r in found)=={
        0:[1244307355,3338330203],m:[4023907163],
    }[ell]
    print("END",ell,found,flush=True)
