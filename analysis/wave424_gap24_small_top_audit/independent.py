#!/usr/bin/env python3
"""Independent exact half-open overlap, labelled CRT and sector controls."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import ceil, floor, gcd, isqrt, prod

v=192
X,H,DELTA=v**96,v**64,v**82
INNER,OUTER=(5,17),(13,29)
s0,t0=17,14
PANEL=tuple(p for p in range(5,v+1,4) if all(p%d for d in range(2,isqrt(p)+1)))
BINS=defaultdict(list)
for p in PANEL:
    k=0
    while p**(2**(k+1))<=v:
        k+=1
    BINS[k].append(p)


def subsets(xs):
    return [S for i in range(len(xs)+1) for S in combinations(xs,i)]


class Row:
    def __init__(self,z):
        self.s,self.t=s0+216*z,t0+216*z
        self.A=self.s**2+self.t**2
        self.C=4*(self.s+self.t)
        self.E=self.A-4
        self.a0=F(self.A-12)+F(36,self.A)
        assert gcd(self.s,self.t)==1 and 2*(self.s-self.t)==6

    def norm(self,j):
        return (self.A*j+self.C)*j+self.E

    def atoms(self,j):
        a=self.A
        c,b=2+j*self.s,2+j*self.t
        m=self.norm(j)
        assert self.s*b-self.t*c==6
        assert (self.s-b)**2+(self.t+c)**2==m
        assert (self.s+b)**2+(self.t-c)**2==m+24
        assert m-self.a0==F((self.s*c+self.t*b)**2,a)
        return m


def rooted(p,m):
    return m*(m+24)%p==0


def roots(r,p):
    return sum(rooted(p,r.norm(j)) for j in range(p))


def label_primes(r,phase,markers):
    P=108*prod(markers)
    hits={p:roots(r,p) for p in markers}
    denom=prod(markers)
    mphase=sum(r.norm(j)%216==phase for j in range(108))
    labels=[]
    for j in range(P):
        m=r.norm(j)
        assert (r.norm(j+108)-m)%216==0
        if m%216==phase:
            r0=[int(rooted(p,m)) for p in markers]
            signed=prod(p*hit-hits[p] for p,hit in zip(markers,r0))
            labels.append((j,signed,abs(signed),denom*prod(r0)))
    assert mphase and len(labels)==mphase*denom
    assert sum(b for _,b,_,_ in labels)==0
    assert sum(c for _,_,c,_ in labels)==mphase*prod(2*hits[p]*(p-hits[p]) for p in markers)
    return P,denom,labels


def norm_at(z,j):
    return Row(z).norm(j)


def congruence(j,D):
    a,m=0,1
    for p in D:
        b=next(z for z in range(p) if rooted(p,norm_at(z,j)))
        a+=m*((b-a)*pow(m,-1,p)%p)
        m*=p
    return a,m


def plant(j,D,Y):
    b,m=congruence(j,D)
    A=2*216**2*(1+j*j)
    C=2*(s0+t0)*216*(1+j*j)+4*j*432
    E=(s0*s0+t0*t0)*(1+j*j)+4*j*(s0+t0)-4
    z0=(isqrt(C*C+4*A*(Y-E))-C)//(2*A)
    z=z0-(z0-b)%m
    r=Row(z)
    assert z>=0 and r.norm(j)<=Y<Row(z+m).norm(j)
    assert all(rooted(p,r.norm(j)) for p in D)
    return r


def ordinary_bruns(t):
    bins=[]
    for k,P in BINS.items():
        cap=13+2*k
        e=[F(1)]+[F(0)]*cap
        for p in P:
            for j in range(cap,0,-1):
                e[j]+=e[j-1]*t[p]
        bins.append((sum((-1)**j*e[j] for j in range(cap)),e[cap]))
    return prod(U for U,_ in bins)-sum(
        W*prod(U for i,(U,_) in enumerate(bins) if i!=k)
        for k,(_,W) in enumerate(bins))


def optional(r,markers):
    y={p:F(p+1,2*p-1) for p in PANEL}
    t={p:y[p]*F(roots(r,p),p) for p in PANEL}
    out=F(0)
    for S in subsets(markers):
        out+=(-1)**(len(markers)-len(S))*ordinary_bruns(
                    {**t,**{p:F(int(p in S)) for p in markers}})
    assert out*(-1)**len(markers)>0
    return out*prod(y[p] for p in markers)


def disk(r,n):
    delta=4*r.A*(n-r.E)+r.C*r.C
    if delta<0:
        return None
    q=isqrt(delta)
    a=-(q+r.C)//(2*r.A)
    if r.norm(a)>n:
        a+=1
    b=(q-r.C)//(2*r.A)
    return (a,b) if a<=b else None


def pull(r,a,b):
    if a>b:
        return ()
    high=disk(r,b)
    if high is None:
        return ()
    low=disk(r,a-1)
    if low is None:
        return (high,)
    return tuple((s,t) for s,t in [(high[0],low[0]-1),(low[1]+1,high[1])] if s<=t)


def moments(r,l,u,a,P):
    first=l+(a-l)%P
    count=(u-first)//P+1
    if count<=0:
        return 0,0
    t=count*(count-1)//2
    s=count*(count-1)*(2*count-1)//6
    return count,count*r.norm(first)+P*(2*r.A*first+r.C)*t+P*P*r.A*s


def bands(m0,lower,upper):
    return ((m0-upper,m0-lower),(m0+lower,m0+upper))


def length(left,right,m,H0):
    return max(F(0),min(right,m)-max(left,m-H0))


def inner_masses(r,phase,D,m0,left,right,H0,lower,upper):
    assert left<right
    P,d,labels=label_primes(r,phase,D)
    totals=[F(0)]*3
    labels_seen=0
    for A,B in bands(m0,lower,upper):
        knots=sorted({A,B}|{k for k in (left,right,left+H0,right+H0) if A<k<B})
        for u,v0 in zip(knots,knots[1:]):
            start=max(ceil(u),floor(A)+1)
            end=ceil(v0)-1
            first,last=length(left,right,u,H0),length(left,right,v0,H0)
            if first==last==0:
                continue
            slope=(last-first)/(v0-u)
            offset=first-slope*u
            for l,h in pull(r,start,end):
                for j,*weights in labels:
                    n,M=moments(r,l,h,j,P)
                    contribution=offset*n+slope*M
                    labels_seen+=n
                    for t,w in enumerate(weights):
                        totals[t]+=w*contribution
    return tuple(k/d for k in totals),labels_seen


def sharp_bulk(r,j,m,H0,Z):
    assert m==r.norm(j)
    return (int(m<=Z+H0)-int(m<=Z))*int(r.a0+H0<=Z)


def huge_case(phase):
    j=next(k for k in range(0,108,2) if norm_at(0,k)%216==phase)
    r0=plant(j,OUTER,X//2)
    m0=r0.atoms(j)
    assert m0%216==phase
    if phase==73:
        U=F(m0)-F(2,5)*H+F(1,17)
        V=U+DELTA
        side=1
    else:
        V=F(m0)-F(3,10)*H+F(1,23)
        U=V-DELTA
        side=-1
    assert X//3<U<V<X and DELTA**20>X**17 and v**2>7**5
    I=(max(U,F(m0-H),r0.a0+H),min(V,F(m0)))
    assert 0<I[1]-I[0]<H
    assert sharp_bulk(r0,j,m0,H,m0-H)==1 and sharp_bulk(r0,j,m0,H,m0)==0
    # A genuinely low top near the advertised cutoff and a genuinely
    # large top with a single contributing phase address.
    a=Row(v**12//500)
    b=plant(j,INNER,m0+side*(H//2))
    assert a.A**4<X and a.A**4*100>X and b.A**4>X and b.A!=r0.A
    assert abs(b.atoms(j)-m0)>H//5 and abs(b.norm(j)-m0)<4*H//5
    assert b.norm(j)%216==phase
    assert sharp_bulk(b,j,b.norm(j),H,b.norm(j)-H)==1
    assert sharp_bulk(b,j,b.norm(j),H,b.norm(j))==0
    for kind,r in (("low",a),("large",b)):
        left,right=max(I[0],r.a0+H),I[1]
        assert left<right
        (signed,mass,survivor),sites=inner_masses(r,phase,INNER,m0,left,right,H,F(H,5),F(4*H,5))
        coeff=optional(r,INNER)*optional(r0,OUTER)*prod(
                1-F(roots(r0,p),p) for p in OUTER)
        assert coeff>0 and mass>0
        if kind=="low":
            assert 10**6*abs(signed)<mass and survivor>=mass/8 and sites>10**6
            print("Native",phase,j,kind,"labelled shifts",sites,
                  "signed sign",(signed>0)-(signed<0),
                  "|signed|/absolute < 1e-6; survivor/absolute >= 1/8")
        else:
            assert sites==1 and signed==mass>0 and survivor>mass
            print("Native",phase,j,kind,"labelled shifts",sites,
                  "signed/absolute = 1")


def small_fubini(phase):
    r0,r=Row(0),Row(1)
    ji=next(j for j in range(0,108,2) if r0.norm(j)%216==phase)+108*(9 if phase==73 else 3)
    m0=r0.atoms(ji)
    H0=m0-r.a0-F(100)
    assert H0>0 and r.a0>r0.a0+100
    U,V=F(m0)-F(200),F(m0)+F(13,17)
    I=(max(U,F(m0)-H0,r0.a0+H0),min(V,F(m0)))
    left,right=max(I[0],r.a0+H0),I[1]
    assert left==m0-100>I[0] and right==m0
    lower,upper=H0/5,4*H0/5
    expected,nn=inner_masses(r,phase,INNER,m0,left,right,H0,lower,upper)
    P,d,L=label_primes(r,phase,INNER)
    lookup={j:tuple(F(w,d) for w in weights) for j,*weights in L}
    js=set()
    for a,b in bands(m0,lower,upper):
        for l,h in pull(r,floor(a)+1,ceil(b)-1):
            js.update(j for j in range(l,h+1) if r.norm(j)%216==phase)
    assert js
    cuts=sorted({left,right}|{k for j in js for k in (r.norm(j)-H0,r.norm(j)) if left<k<right})
    totals=[F(0)]*3
    overlap_sites=0
    for j in js:
        if length(left,right,r.norm(j),H0):
            overlap_sites+=1
    assert overlap_sites==nn
    for l,h in zip(cuts,cuts[1:]):
        Z=(l+h)/2
        assert sharp_bulk(r0,ji,m0,H0,Z)==1
        for j in js:
            m=r.norm(j)
            if Z<m<=Z+H0 and r.a0+H0<=Z:
                for k,w in enumerate(lookup[j%P]):
                    totals[k]+=w*(h-l)
    assert tuple(totals)==expected and totals[1]>0
    assert length(I[0],I[1],m0,H0)>length(left,right,m0,H0)
    print("Exact Fubini with active inner bulk cut",phase,
          "outer length",I[1]-I[0],"inner length",right-left,"shifts",nn)


def shared_labels():
    anchors=(17,29)
    late=(5,13)
    families=[(q,S,F(1,q*prod(S))) for q in anchors for S in subsets(late)]
    product_mass=prod(1+F(1,p) for p in late)
    square=sum(F(1,q*q)*product_mass**2 for q in anchors)
    direct=sum(a*b for q,S,a in families for t,T,b in families if q==t)
    assert direct==square
    union=sum(a*b for q,S,a in families for t,T,b in families if q!=t and set(S)&set(T))
    union_bound=sum(a*b*len(set(S)&set(T)) for q,S,a in families
                    for t,T,b in families if q!=t)
    assert union_bound>union and union_bound-union==F(2,17*29*65**2)
    print("Native-prime label mass: shared anchor",square,
          "distinct-anchor shared-late union",union,"multiplicity excess",union_bound-union)


def main():
    assert F(1,24)-F(1,87)==F(7,232)
    assert F(7,232)-F(1,40)==F(3,580)
    for phase in (73,181):
        small_fubini(phase)
        huge_case(phase)
    shared_labels()
    print("PASS: actual Fubini, positive and adverse sectors, overlap and sharing")


if __name__=="__main__":
    main()
