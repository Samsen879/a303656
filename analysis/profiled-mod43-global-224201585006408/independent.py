"""Full integer profile and physical target replay from literal native powers."""
from bisect import bisect_left
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, product, accumulate
from json import dumps, loads
from math import ceil, prod
from pathlib import Path

import numpy as np

G,Q=10**7,10**6
D=G*G
P=(43,127,883,211,631,271,379)
phases=list(product(range(2),range(18)))
M=3220063
U=ceil(G*prod(F(p,p-1) for p in P))
base=prod(F(p*(p-2),(p-1)**2) for p in P)
variance_complement=G-ceil(G*base)
constant=int(D*(1-base))
K7=F(5599846886281208898725427468173385767431556053,5417061162504744415522843213079608981933593750)
delta=F(2268000,M)
u=F(7,4)
C,D0,E=(F(x,10**24) for x in (
    271772074279126736580,759407019371064967,291803558458345998))
A=1/(1-E)
acap=K7*(1+F(926977884,10**12))
coef=np.zeros(1576,dtype=np.int64)
for k in range(1095,1576):
    r=(C-D0)*delta*1575/k
    coef[k]=int(10**12*K7*r*u*(u-1)**2/(A*(r+u)*(u-1+r*(u*acap-1))**2))

def label(p,c,d,w,h):
    lhs=np.array([pow(3,c+2*i,p) for i in range(w)],dtype=np.int64)
    rhs=np.array([pow(5,d+18*j,p) for j in range(h)],dtype=np.int64)
    return (lhs[:,None]+rhs)%p

def order(a,p):
    return next(k for k in range(1,p) if pow(a,k,p)==1)

axes=[(order(9,p),order(pow(5,18,p),p)) for p in P]
chosen={43,127,271}
weights=np.zeros(128,dtype=np.int64)
for mask in range(1,128):
    weights[mask]=ceil(F(G,prod(p-2 for j,p in enumerate(P) if mask>>j&1)))
assert int(weights.sum())<G
# Contract all supersets with a designated minimum-energy index.
min_weight=np.zeros((7,128),dtype=np.int64)
for j in range(7):
    for pool in range(128):
        if pool>>j&1: continue
        subset=pool
        while True:
            min_weight[j,pool]+=weights[subset|(1<<j)]
            if subset==0: break
            subset=(subset-1)&pool

def capacities(c,d):
    cap=np.zeros((1576,7,2),dtype=np.int64)
    channels={}
    for j,(p,(a,b)) in enumerate(zip(P,axes)):
        h=np.bincount(label(p,c,d,a,b).ravel(),minlength=p)
        if p in chosen:
            channels[j]=(a,b,np.eye(p,dtype=np.int64)[label(p,c,d,a,b)].sum(axis=1))
        else:
            h=sorted((int(x) for x in h if x),reverse=True)
            partial=list(accumulate(h,initial=0))
            squared=list(accumulate((v*v for v in h),initial=0))
            for k in range(1095,1576):
                rho=F(k*a*b,1575)
                i=bisect_left(partial,rho)-1
                cap[k,j]=(ceil(G*(squared[i]+(rho-partial[i])**2)/rho**2),int(G*h[0]/rho))
    return cap,channels

def refund(W,cap,channels):
    k=W.sum(axis=1)
    assert k.min()>=1095 and k.max()<=1575
    lookup=cap[k]
    for j,(a,b,channel) in channels.items():
        h=W.reshape(-1,315//a,a).sum(axis=1)@channel
        den=k*b
        assert np.array_equal(h.sum(axis=1),den)
        lookup[:,j,0]=(G*(h*h).sum(axis=1)+den**2-1)//den**2
        lookup[:,j,1]=G*h.max(axis=1)//den
        if P[j]==43:
            mu=(43*Q*(den[:,None]-h))//(42*den[:,None])
    assert mu.min()>0
    e=lookup[:,:,0]
    ell_raw=U*(G-lookup[:,:,1].sum(axis=1))
    bins=np.argsort(e,axis=1)
    mask=np.full(len(k),127,dtype=np.int64)
    h=np.zeros(len(k),dtype=np.int64)
    rows=np.arange(len(k))
    for turn in range(7):
        j=bins[:,turn]
        mask^=1<<j
        h+=min_weight[j,mask]*e[rows,j]
    assert int(h.max())*variance_complement<2**63
    v=h-h*variance_complement//G-constant
    assert 0<ell_raw.min()<=ell_raw.max()<D and v.min()>=0
    assert Q*int(v.max())+D<2**63
    ell=(ell_raw+D//Q-1)//(D//Q)
    b=Q+(Q*v+D-ell_raw-1)//(D-ell_raw)
    gap=np.maximum(mu-b[:,None],0)
    assert np.all((gap==0)|(mu>=ell[:,None]))
    assert 43*int(mu.max())*int(gap.max())**2<2**63
    J=((mu-ell[:,None])*gap**2//mu).sum(axis=1)
    assert int(ell.max())*int(b.max())**2+10**9<2**63
    div=43*((ell*b*b+10**9-1)//10**9)
    assert int(J.max())*10**9<2**63
    ticks=J*10**9//div
    assert int(ticks.max())*int(coef.max())<2**63
    return ticks,ticks*coef[k]//10**6

def phases_tables():
    phys=[]
    refunds=[]
    minima=[2**63]*2
    targets11=np.repeat(np.arange(11),71)
    targets71=np.tile(np.arange(71),11)
    for i,(c,d) in enumerate(phases):
        lhs=label(11,c,d,315,5)
        rhs=label(71,c,d,315,5)
        base=( (lhs[None,:,:]!=targets11[:,None,None])
               &(rhs[None,:,:]!=targets71[:,None,None])).sum(axis=2)
        read=lambda p:label(p,c,d,315,1).ravel()
        t7,t19,t31=map(read,(7,19,31))
        p7,p19,p31=(np.unique(t).tolist() for t in (t7,t19,t31))
        assert list(map(len,(p7,p19,p31)))==[3,9,15]
        assert all(np.all(t7[t7==v].size==105) and (np.where(t7==v)[0]%3==np.where(t7==v)[0][0]%3).all() for v in p7)
        cap,channels=capacities(c,d)
        counts=np.empty((7,19,31,781),dtype=np.uint16)
        prizes=np.zeros((19,31,781),dtype=np.int64)
        lo=2**63
        for a,b in product([-1]+p19,[-1]+p31):
            W=base*((t19!=a)&(t31!=b))
            sa=[a] if a>=0 else sorted(set(range(19))-set(p19))
            sb=[b] if b>=0 else sorted(set(range(31))-set(p31))
            c3=W.reshape(781,105,3).sum(axis=1)
            live=c3.sum(axis=1)
            part=np.broadcast_to(live,(7,781)).copy()
            for t in p7:
                part[t]-=c3[:,np.where(t7==t)[0][0]%3]
            ticks,prize=refund(W,cap,channels)
            lo=min(lo,int(ticks.min()))
            for j,k in product(sa,sb):
                counts[:,j,k,:]=part
                prizes[j,k,:]=prize
        parity=(c+d)%2
        minima[parity]=min(minima[parity],lo)
        assert counts.shape==(7,19,31,781) and counts.max()<=1575
        phys.append((counts*36+35-i).ravel())
        refunds.append((prizes.ravel(),p7))
        print("phase",i,"min inverse ticks",lo,flush=True)
    assert minima==[936661,1329073]
    return phys,refunds

def aggregate():
    phys,certificate=phases_tables()
    eligible=[tuple(i for i,(c,d) in enumerate(phases)
                    if (r-3**c-5**d)%8 in (0,1,2,4,5)
                    and ((r-5**d)%3 or (r-5**d)%27 in (9,18))) for r in range(216)]
    hist={}
    refund={}
    stride=19*31*781
    assert 7*stride==M
    for group in dict.fromkeys(eligible):
        best=phys[group[0]].copy()
        for i in group[1:]:
            np.maximum(best,phys[i],out=best)
        phase=35-best%36
        k=best//36
        assert len(best)==M and k.min()>=1095
        bins=np.bincount(phase.astype(np.int32)*1576+k,minlength=36*1576)
        hist[group]="".join(f"{i}:{bins[i]};" for i in np.flatnonzero(bins))+"\n"
        total=0
        for i in group:
            where=np.flatnonzero(phase==i)
            table,active=certificate[i]
            assert not np.isin(where//stride,active).any()
            selected=table[where%stride]
            if len(selected):
                assert int(selected.max())*len(selected)<2**63
            total+=int(selected.sum())
        refund[group]=total
    assert sha256("".join(hist[g] for g in eligible).encode()).hexdigest()==(
        "265555016f9e1546241563f1307c0c388a9a5d33f17f37914730942151e167f0")
    original=Path("sources/2057/slice-totals.json").read_bytes()
    assert sha256(original).hexdigest()=="7e588e3f8970a4279108586fc69b68e03690e377eec666512beba5e809665be8"
    old=loads(original)
    deductions=[refund[g] for g in eligible]
    assert all(r["slice"]==i and r["addresses"]==M for i,r in enumerate(old))
    assert sum(deductions)==307629486708650255
    digest=sha256(dumps(deductions).encode()).hexdigest()
    assert digest=="9ca70635a4c3d3daae37364f520b342550b4a87c570bdc90cecd35bdf7e1212e"
    refined=[1000*int(r["score"])-d for r,d in zip(old,deductions)]
    assert sum(refined)==155939737338825054521745
    assert [r for r,x in enumerate(refined) if x==max(refined)]==[71,179]
    print("refund total",sum(deductions),"sha",digest)
    for label,numerator,den,expected in [
        ("full",sum(refined),216*M,224201585006408),
        ("even",max(refined[::2]),M,225001345387602),
        ("odd",max(refined[1::2]),M,226886602299471),
    ]:
        cap=ceil(F(numerator,den))
        assert cap==expected and cap*den>numerator
        print(label,numerator,den,cap,cap*den-numerator)
    print("refund vector",dumps(deductions))

aggregate()
