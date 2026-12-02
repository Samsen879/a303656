"""Independent true-integer moments, accepted-support defects, and signed CRT controls."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd,isqrt,lcm,prod
import json

MASKS={10:{0,2,8,10},14:{4,6,12,14}}

def emit(name,value):
    print(name,json.dumps(value,default=str,sort_keys=True))

def powers(a,M):
    x=1
    while x<=M:
        yield x
        x*=a

def shifts(X):
    return [(c,d,a+b) for c,a in enumerate(powers(3,X//2))
            for d,b in enumerate(powers(5,X//2)) if a+b<=X//2]

def primes(N):
    s=bytearray(b'\1')*(N+1)
    s[:2]=b'\0\0'
    for p in range(2,isqrt(N)+1):
        if s[p]:
            s[p*p::p]=b'\0'*((N-p*p)//p+1)
    return [p for p in range(2,N+1) if s[p]]

def norms(N):
    odd_at_any=bytearray(N+1)
    parity=bytearray(N+1)
    for p in (q for q in primes(N) if q%4==3):
        m=p
        while m<=N:
            for i in range(m,N+1,m):
                parity[i]^=1
            m*=p
        for i in range(p,N+1,p):
            odd_at_any[i]|=parity[i]
            parity[i]=0
    return [not x for x in odd_at_any]

def mean(v):
    return sum(v,F(0))/len(v)

def ord_(a,m):
    x=a%m
    k=1
    while x!=1:
        k+=1
        x=x*a%m
    return k

def vp(n,p):
    k=0
    while n%p==0:
        n//=p
        k+=1
    return k

def beta2(a,m=16):
    if m<=2:
        return 1
    if a%2:
        return 2*int(a%4==1)
    return beta2(a//2,m//2)

def finite_counts(B,X,r,H,Q):
    ns=list(range(X+(r-X)%24,2*X+1,24))
    hits=Counter()
    sizes=Counter()
    raw=0
    for n in ns:
        v=sum(B[n-h] for c,d,h in H)
        sizes[n%Q]+=1
        hits[n%Q]+=v
        raw+=v*v
    energy=sum(F(hits[a]**2,m) for a,m in sizes.items())/len(ns)
    return ns,sizes,hits,energy,F(raw,len(ns))-energy

def endpoint_check(B,X,H,Q,sizes,hits,hist):
    copied=Counter()
    for c,d,h in H:
        for a in sizes:
            # Shift the labels, hold the target track a fixed.
            a0=(a-h)%Q
            hi=2*X-h
            lo=X-h
            v=sum(B[m] for m in range(lo+(a0-lo)%Q,hi+1,Q))
            assert abs(v-hist[a0])<=2*(h//Q+1)
            copied[a]+=v
    assert copied==hits
    err=max(abs(F(hits[a]-sum(hist[(a-h)%Q] for c,d,h in H),m)) for a,m in sizes.items())
    return err

def growing_3():
    for M,t in ((1,1),(7,2),(11,1)):
        Q0=16*M*3**t
        s=ord_(5,Q0)
        assert t>=1+vp(ord_(5,16*M),3) and vp(5**s-1,3)==t
        for k in range(t,t+4):
            Q=16*M*3**k
            J=3**(k-t)
            for c,d,D in ((0,0,3*J+5),(1,1,2*J+1),(3,2,max(1,J//2))):
                value=pow(3,c,Q)
                old=(value+pow(5,d,Q))%Q0
                y=pow(5,d,Q)
                ratio=pow(5,s,Q)
                residues=[]
                for _ in range(D):
                    residues.append((value+y)%Q)
                    y=y*ratio%Q
                hist=Counter(residues)
                assert set(hist)<=set(range(old,Q,Q0))
                assert {hist[i] for i in range(old,Q,Q0)}<={D//J,(D+J-1)//J}
    X=2**16
    B=norms(2*X)
    H=shifts(X)
    expected={10:[F(199022,621075),F(1162812961,2850982680)],
              14:[F(1237,1863225),F(4603630847,42764740200)]}
    for r in (10,14):
        G=[z for z in H if z[-1]%16 in MASKS[r]]
        for base,ref in ((48,[144,432]),(1008,[3024])):
            n,sz0,h0,E0,_=finite_counts(B,X,r,G,base)
            energies=[]
            maxima=[]
            for q in ref:
                n,sz,hits,E,_=finite_counts(B,X,r,G,q)
                hist=Counter(n%q for n in range(X,2*X+1) if B[n])
                err=endpoint_check(B,X,G,q,sz,hits,hist)
                changed=[F(hits[x],sz[x])-F(h0[x%base],sz0[x%base]) for x in sorted(sz)]
                en=F(sum(sz[x]*v*v for x,v in zip(sorted(sz),changed)),len(n))
                assert en==E-E0
                energies.append(en)
                maxima.append(max(map(abs,changed)))
                emit('3adic errors',dict(slice=r,base=base,Q=q,labels=len(G),targets=len(n),
                                        actual_endpoint_max=err,center_energy=en,
                                        center_max=maxima[-1]))
            if base==48:
                assert energies==expected[r]

def combine(a,m,b,q):
    g=gcd(m,q)
    if (b-a)%g:
        return None
    v=q//g
    step=m*v
    k=0 if v==1 else ((b-a)//g)*pow(m//g,-1,v)%v
    return (a+m*k)%step,step

def count(phase,X):
    if phase is None:
        return 0
    a,m=phase
    return (2*X-a)//m-(X-1-a)//m

def inert_divisors(N):
    """Return (divisor, (-1)^Omega(divisor)) with inert prime support."""
    ds=[(1,1)]
    for p in primes(N):
        if p%4!=3:
            continue
        added=[]
        for d,s in ds:
            u=d*p
            sign=-s
            while u<=N:
                added.append((u,sign))
                u*=p
                sign=-sign
        ds+=added
    return ds

def signed_control(B,X,Q,a,h,h2,ds):
    def setup(h):
        return [(phase,sign) for d,sign in ds if count(phase:=combine(a,Q,h,d),X)]
    L=setup(h)
    R=setup(h2)
    first=sum(s*count(i,X) for i,s in L)
    second=sum(s*count(i,X) for i,s in R)
    both=sum(sl*sr*count(combine(*l,*r),X) for l,sl in L for r,sr in R)
    fiber=list(range(X+(a-X)%Q,2*X+1,Q))
    assert [first,second,both]==[sum(B[n-h] for n in fiber),sum(B[n-h2] for n in fiber),
                                sum(B[n-h] and B[n-h2] for n in fiber)]
    # A local term of (3), before averaging over the full r-slice.
    return [first,second,both,F(both)-F(first*second,len(fiber))]

def periodic_beta(a,q,ps):
    return beta2(a%16)*prod(F(1,p) if a%p==0 else F(p+1,p) for p in ps)

def full_depth_beta(a,p,k):
    if a%(p**k)==0:
        return F(1,p) if k%2 else F(1)
    return F(p+1,p) if vp(a,p)%2==0 else F(0)

def accepted_controls():
    X=4096
    B=norms(2*X)
    H=shifts(X)
    Btotal=sum(B[X:2*X+1])
    assert Btotal==1084 and sum(h==28 for c,d,h in H)==2
    controls={
        48:(F(248,813),[F(13858,7225),F(19246,7225)]),
        336:(F(5440,5691),[F(5632,3315),F(57361,26520)]),
        3696:(F(107608,20867),[F(21,85),F(21,85)])}
    primesets=((3,), (3,7), (3,7,11))
    ds=inert_divisors(2*X)
    for pset in primesets:
        q=16*prod(pset)
        hist=Counter(m%q for m in range(X,2*X+1) if B[m])
        betas=[periodic_beta(a,q,pset) for a in range(q)]
        assert sum(betas)==q
        delta=max(abs(F(q*hist[a],Btotal)-betas[a]) for a in range(q))
        assert delta==controls[q][0]
        t3=ord_(3,q//3)
        t5=ord_(5,q)
        co=[];ma=[]
        for r in (10,14):
            G=[z for z in H if z[-1]%16 in MASKS[r]]
            n,sz,hits,_,res=finite_counts(B,X,r,G,q)
            co.append(res)
            end=endpoint_check(B,X,G,q,sz,hits,hist)
            counts=Counter(z[-1]%q for z in G)
            stable=Counter()
            for c,d in product(range(1,t3+1),range(t5)):
                h=(pow(3,c,q)+pow(5,d,q))%q
                if h%16 in MASKS[r]:
                    stable[h]+=1
            # On the fixed exponent rectangle, compare TV mass to its exact common-period law.
            # Normalize by the full rectangle since this is a subprobability box.
            cf=len(list(powers(3,X//2)))
            df=len(list(powers(5,X//2)))
            box=cf*df
            discrepancy=sum(abs(F(counts[a],box)-F(stable[a],t3*t5)) for a in range(q))
            h1=next(z[-1] for z in G if z[-1]%16==r-8)
            h2=next(z[-1] for z in G if z[-1]!=h1)
            a=n[0]%q
            signed=signed_control(B,X,q,a,h1,h2,ds)
            ma.append(dict(slice=r,endpoint_max=end,residue_L1_error=discrepancy,
                           same_fiber_covariance_example=signed,covariance_cell=a,
                           example_h=[h1,h2]))
        assert co==controls[q][1]
        assert not q**3<=X.bit_length()-1
        emit('diagonal pilot',dict(Q=q,B=Btotal,defect=delta,residual_square=co,control=ma,
                                   accepts_here=False))
    for p in (3,7,11):
        for k in (1,2,3):
            values=[full_depth_beta(a,p,k) for a in range(p**k)]
            assert mean(values)==1
            if k>1:
                assert all(mean(values[a::p**(k-1)])==full_depth_beta(a,p,k-1) for a in range(p**(k-1)))
    emit('power option',dict(primes=[3,7,11],depths=[1,2,3],true_local_tower=True))

def main():
    growing_3()
    accepted_controls()

if __name__=='__main__':
    main()
