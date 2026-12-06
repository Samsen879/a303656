#!/usr/bin/env python3
"""Independent native phase, exact matched volume, and real-start controls."""
from fractions import Fraction as F
from itertools import combinations
from math import ceil, floor, gcd, isqrt, prod

D=65
PS=(5,13)
V=128


def subsets(items):
    return [s for k in range(len(items)+1) for s in combinations(items,k)]


class Row:
    def __init__(self,s,t):
        assert s%2 and t%2==0 and gcd(s,t)==1
        b=6*pow(s,-1,2*t)%(2*t)
        c=(s*b-6)//t
        assert s*b-t*c==6 and c%2==b%2==0
        self.s,self.t,self.c,self.b=s,t,c,b
        self.A=s*s+t*t
        self.a0=self.A-12+F(36,self.A)

    def bottom(self,j):
        return self.c+self.s*j,self.b+self.t*j

    def m(self,j):
        c,b=self.bottom(j)
        return self.A+b*b+c*c-12

    def gate(self,p,j):
        m=self.m(j)
        return m*(m+24)%p==0

    def roots(self,p):
        return [j for j in range(p) if self.gate(p,j)]


def crt(a,q,b,p):
    assert gcd(q,p)==1
    return a+q*((b-a)*pow(q,-1,p)%p)


def phase_and_cuts(row,j,alpha):
    Q,u,sigma,n=row.t,row.s,1,-6
    assert Q>abs(u) and row.m(j)%216==alpha
    assert all(row.gate(p,j) for p in PS)
    c,z=row.bottom(j)
    assert sigma*Q*c-u*z==n
    period=216*D
    d,e=1080,13
    assert d*e==period and gcd(d*Q,e)==1 and gcd(u,d*Q)==1
    assert all(Q%p==0 for p in (2,3,5)) and Q%13
    t0,z0=c%d,z%e
    M=d*Q
    inverse=(pow(e,-1,M)*((sigma*Q*t0-n)*pow(u,-1,M)-z0))%M
    assert (z-z0)//e%M==inverse
    coef=pow(e,-1,M)*(sigma*Q*t0-n)
    assert gcd(coef,M)<=2**4*3**4
    for delta in [-1,0,1]:
        new_z=z+delta*e*M
        new_c=(u*new_z+n)//(sigma*Q)
        assert sigma*Q*new_c-u*new_z==n and new_c%d==t0
        assert (new_c,new_z)==row.bottom(j+delta*period)
        assert row.m(j+delta*period)%216==alpha
    # Mutation passes integrality and both split-prime gates, but changes phase.
    for bad_d,kind in ((d//4,"2-adic"),(d//9,"3-adic")):
        bad_j=j+e*bad_d
        assert row.bottom(bad_j)[1]%e==z0
        assert row.bottom(bad_j)[0]%bad_d==t0%bad_d
        assert all(row.gate(p,bad_j) for p in PS)
        assert row.m(bad_j)%216!=alpha
        print("Shortened",kind,"Q",Q,"phase",alpha,"becomes",row.m(bad_j)%216)
    if gcd(period,Q)!=d:
        bad_j=j+e*gcd(period,Q)
        assert all(row.gate(p,bad_j) for p in PS) and row.m(bad_j)%216!=alpha
        print("Gcd-only modulus Q",Q,"phase",alpha,"becomes",row.m(bad_j)%216)

    # Use the z coordinate in the smallest top-pivot chart. Hold the phase
    # and all determinant residues fixed while changing one cut.
    marks=[a for a in range(216) if row.m(a)%216==alpha]
    assert len(marks)==2*sum(a<108 for a in marks)
    base=F(0)
    defect=F(0)
    signed=F(0)
    shortened=F(0)
    lo,hi=z-F(Q,7),F(z)
    for kept in subsets(PS):
        r=prod(kept)
        a=marks[:]
        m=216
        for p in kept:
            rr=row.roots(p)
            a=[crt(x,m,k,p) for x in a for k in rr]
            m*=p
        assert m==216*r
        zset={(row.b+Q*k)%(m*Q) for k in a}
        assert len(zset)==len(marks)*prod(len(row.roots(p)) for p in kept)
        for v in zset:
            k=(v-row.b)//Q
            assert row.m(k)%216==alpha and all(row.gate(p,k) for p in kept)
        omitted=set(PS)-set(kept)
        scale=prod(-F(len(row.roots(p)),p) for p in omitted)
        current=hi-F(1,5) if r==D else hi
        base+=scale*len(zset)*(hi-lo)/(m*Q)
        defect+=scale*len(zset)*(current-lo)/(m*Q)
        def count(high):
            return sum(max(0,floor((high-v)/(m*Q))-ceil((lo-v)/(m*Q))+1)
                       for v in zset)
        signed+=scale*count(hi)
        shortened+=scale*count(current)
    value=prod(1-F(len(row.roots(p)),p) for p in PS)
    assert base==0 and signed==value and shortened==value-1
    assert defect==-F(len(marks)*prod(len(row.roots(p)) for p in PS),5*period*Q)
    print("Matched volume",base,"unequal",defect,"native count",signed,
          "mutant",shortened,"Q",Q,"phase",alpha)


def elementary(items,degree):
    coef=[F(1)]+[F(0)]*degree
    for t in items:
        for n in range(degree,0,-1):
            coef[n]+=coef[n-1]*t
    return coef


PANEL=[p for p in range(5,V+1,4) if all(p%d for d in range(2,isqrt(p)+1))]
BINS={}
for p in PANEL:
    i=0
    while p**(2**(i+1))<=V:
        i+=1
    BINS.setdefault(i,[]).append(p)


def brun_coefficient(t,marks):
    parts=[]
    for j,panel in BINS.items():
        S=set(panel)&set(marks)
        cap=13+2*j-len(S)
        E=elementary([t[p] for p in panel if p not in S],cap)
        parts.append(((-1)**len(S)*sum((-1)**a*E[a] for a in range(cap)),E[cap]))
    return (prod(U for U,W in parts) -
            sum(W*prod(U for k,(U,_) in enumerate(parts) if k!=i)
                for i,(_,W) in enumerate(parts)))


def optional(row):
    y={p:F(p+1,2*p-1) for p in PANEL}
    counts={p:len(row.roots(p)) for p in PANEL}
    assert all(counts[p]==4-2*(row.A%p==0)-((row.A-6)%p==0)-((row.A+6)%p==0) for p in PANEL)
    t={p:y[p]*counts[p]/p for p in PANEL}
    T=t.copy()
    changes=[p for p in PANEL if p>19 and t[p]!=4*y[p]/p and p not in PS]
    for p in changes:
        T[p]=4*y[p]/p
    frozen=brun_coefficient(T,PS)
    total=F(0)
    for p in reversed(changes):
        total+=(t[p]-T[p])*brun_coefficient(T,PS+(p,))
        T[p]=t[p]
    actual=brun_coefficient(t,PS)
    assert actual-frozen==total and actual>0
    return actual,changes


def chosen_pair(alpha):
    data=[]
    Q=180
    for s in range(1,Q,2):
        if gcd(s,Q)!=1:
            continue
        row=Row(s,Q)
        for j in range(-15,16):
            m=row.m(j)
            if row.m(j)%216==alpha and 100_000<m<5_000_000:
                data.append((m,s,j,row))
    data.sort(key=lambda x:x[:3])
    for A,B in zip(data,data[1:]):
        gap=B[0]-A[0]
        h=2*gap+1
        if gap>0 and A[1]!=B[1] and h>1 and min(A[0]-A[3].a0,B[0]-B[3].a0)>2*h:
            return A,B,F(h)
    assert False


def measure_interval(row,j,U,V0,H):
    m=row.m(j)
    return max(U,m-H,row.a0+H), min(V0,m)


def exact_weight(row,j):
    P,_=optional(row)
    return P*prod(F(p+1,2*p-1)*(int(row.gate(p,j))-F(len(row.roots(p)),p)) for p in PS)


def integrations(alpha):
    A,B,H=chosen_pair(alpha)
    U=F(A[0])-H+F(1,7)
    V0=F(B[0])-F(1,11)
    records=[(x[3],x[2],exact_weight(x[3],x[2])) for x in (A,B)]
    def active(r,j,Z,h):
        m=r.m(j)
        return r.a0<=Z-h and int(m<=Z+h)-int(m<=Z)==1
    for r,j,value in records:
        assert value
        assert active(r,j,r.m(j)-H,H) and not active(r,j,F(r.m(j)),H)

    def test(RR,l,r,h):
        spans=[measure_interval(row,j,l,r,h) for row,j,w in RR]
        measures=[max(F(0),b-a) for a,b in spans]
        signed=sum(v[2]*m for v,m in zip(RR,measures))
        square=sum(v[2]*w[2]*max(F(0),min(b,d)-max(a,c))
                   for v,(a,b) in zip(RR,spans) for w,(c,d) in zip(RR,spans))
        breaks=sorted({l,r}|{min(r,max(l,x)) for row,j,w in RR
             for x in (F(row.m(j))-h,F(row.m(j)),row.a0+h)})
        atomic=[]
        for a,b in zip(breaks,breaks[1:]):
            z=(a+b)/2
            n=sum(w for row,j,w in RR if active(row,j,z,h))
            atomic.append((b-a,n))
        assert signed==sum(t*w for t,w in atomic)
        assert square==sum(t*w*w for t,w in atomic)>0
        return spans,measures
    spans,measures=test(records,U,V0,H)
    assert min(b for a,b in spans)>max(a for a,b in spans)
    r,j,w=records[0]
    m=r.m(j)
    depth=m-r.a0
    turning=2*depth/3
    spans2,measures2=test([(r,j,w)],m-turning,m+turning,turning)
    assert spans2[0][0]==r.a0+turning and measures2==[turning/2]
    print("Real overlap and both atoms",alpha,"m pairs",A[0],B[0],
          "H",H,"lengths",*(str(v) for v in measures),"turning clipped to H/2")


def main():
    for Q,s,js in [(30,11,(152,314)),(6480,7,(86,320))]:
        r=Row(s,Q)
        for j,alpha in zip(js,(73,181)):
            phase_and_cuts(r,j,alpha)
    _,changes=optional(Row(119,180))
    assert 101 in changes
    print("Independent native exceptional freeze changes",changes)
    for p in (73,181):
        integrations(p)
    expo=F(3,4)+F(1,16)+F(1,64)+F(7,2*87)+F(1,1024)
    assert expo==F(77447,89088) and expo<F(9,10)
    print("Upper total completion exponent before o(1)",expo)
    print("PASS: shared digits, matched and unequal cuts, optional freeze, exact real integration")


if __name__=="__main__":
    main()
