"""Exact full-power local Gram matrix on simultaneous axis-specific core periods."""
from collections import Counter
from functools import lru_cache
from fractions import Fraction as F
from itertools import combinations
from math import gcd,isqrt,prod

def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def val(n,p):
    assert n
    k=0
    while n%p==0:k+=1;n//=p
    return k

def ord_prime(u,p):
    assert u%p
    x,n=u%p,1
    while x!=1:x=x*u%p;n+=1
    assert (p-1)%n==0
    return n

def lift_depth(u,o,p):
    r,m=0,p
    while pow(u,o,m)==1:r+=1;m*=p
    return r

def depths(families,primes):
    assert all(len(f)==2 and all(u>1 and u%2 for u in f) for f in families)
    assert len(set(primes))==len(primes) and all(p%4==3 and prime(p) for p in primes)
    k=max(min(val(u*u-1,2) for u in f) for f in families)
    axes=sorted(set(u for f in families for u in f))
    O={(u,p):ord_prime(u,p) for u in axes for p in primes if u%p}
    D={}
    for p in primes:
        dep={}
        for u in axes:
            if u%p:
                e=max((val(O[u,q],p) for q in primes if q!=p and (u,q) in O),default=0)
                dep[u]=lift_depth(u,O[u,p],p)+e
        D[p]=max((min(dep[u] for u in f if u in dep) for f in families if any(u in dep for u in f)),default=1)
    return k,D

@lru_cache(None)
def cycle(u,m,budget):
    hit={}
    v=1%m
    while v not in hit:
        if len(hit)>=budget:raise ValueError("cycle exceeds declared budget")
        hit[v]=len(hit);v=v*u%m
    return list(hit)[hit[v]:]

def histogram(f,m,budget):
    A,B=(cycle(u,m,budget) for u in f)
    if len(A)*len(B)>budget:raise ValueError("label core exceeds declared budget")
    return Counter((a+b)%m for a in A for b in B)

def average(families,primes,budget=3_000_000,extra_odd=0,extra_2=0):
    """Exact folded answer; nonnegative extras refine rather than truncate.

    To get a literal truncated lower kernel instead, call literal below.
    """
    k,D=depths(families,primes)
    k+=extra_2
    D={p:d+extra_odd for p,d in D.items()}
    m=2**k*prod(p**d for p,d in D.items())
    if m>budget:raise ValueError("core modulus exceeds declared budget")
    H=[histogram(f,m,budget) for f in families]
    result=[]
    for i,A in enumerate(H):
        row=[]
        for j,B in enumerate(H[:i+1]):
            both={p for p in primes if all(u%p==0 for u in (*families[i],*families[j]))}
            weight=[]
            common=2**k*prod(p**(d+1) for p,d in D.items())
            for z in range(m):
                zz=z%2**k
                w=(F(1) if zz%2 else 2-F(3,2**val(zz,2))) if zz else 2-F(2,2**k)
                for p,d in D.items():
                    if p in both:w*=1+F(1,p)
                    elif z%p**d==0:w*=1+F(1,p)-F(1,p**(d+1))
                    else:w*=(1+F(1,p))*(1-F(1,p**(val(z,p)+1)))
                v=w*common;assert v.denominator==1
                weight.append(v.numerator)
            if len(A)*len(B)>4*budget:raise ValueError("pair convolution exceeds declared budget")
            total=sum(a*b*weight[(x-y)%m] for x,a in A.items() for y,b in B.items())
            row.append(F(total,common*sum(A.values())*sum(B.values())))
        result.append(row)
    return tuple(tuple(result[max(i,j)][min(i,j)] for j in range(len(families))) for i in range(len(families))),(m,k,D)

def det(A):
    if not A:return F(1)
    return sum((-1)**i*A[0][i]*det([r[:i]+r[i+1:] for r in A[1:]])
               for i in range(len(A)))

def psd(matrix):
    n=len(matrix)
    return all(det([[matrix[i][j] for j in inds] for i in inds])>=0
               for k in range(1,n+1) for inds in combinations(range(n),k))

def literal(families,primes,k,D,budget=3_000_000):
    m=2**k*prod(p**D for p in primes)
    H=[histogram(f,m,budget) for f in families]
    den=2**k*prod(p**(D+2) for p in primes)
    weight=[]
    for z in range(m):
        w=F(1,2)+sum(F(3,2**d) for d in range(2,k+1) if z%2**d==0)
        for p in primes:
            w*=(1-F(1,p*p))*sum(F(1,p**d) for d in range(D+1) if z%p**d==0)
        w*=den
        assert w.denominator==1
        weight.append(w.numerator)
    return tuple(tuple(F(sum(a*b*weight[(x-y)%m] for x,a in A.items() for y,b in B.items()),
                         den*sum(A.values())*sum(B.values())) for B in H) for A in H)

def main():
    Fams=((3,5),(7,13),(9,81))
    matrices=[]
    for P in ((),(3,),(7,),(3,7)):
        M,meta=average(Fams,P)
        assert psd(M)
        print(P,meta,M,flush=True)
        matrices.append(M)
    base,at3,at7,both=matrices
    for A,B in ((base,at3),(base,at7),(at3,both),(at7,both)):
        assert psd([[B[i][j]-A[i][j] for j in range(3)] for i in range(3)])
    assert base[0][1]==1 and at7[0][1]==F(1763,1764)
    assert at7[0][0]==F(21191,21168) and at7[1][1]==F(831,784)
    assert both[0][1]==F(267997,254016)
    assert both[0][0]==F(616297,571536)
    assert at3[2][2]==F(4,3)*base[2][2]  # both bases nonunits
    for P in ((3,),(7,),(3,7)):
        a,ma=average(Fams,P)
        b,mb=average(Fams,P,extra_odd=1,extra_2=1)
        assert a==b
    assert depths(((3,5),),(3,7))[1][3]==2
    assert depths(((7,13),),(3,7))[1][3]==1
    assert F(1,1296)-F(41,81648)==F(11,40824)
    hard,meta=average(((7,13),),(3,19))
    assert hard[0][0]==F(5147569,4210704) and meta[2]=={3:2,19:1}
    alt,meta=average(((9,81),(49,343)),(3,7))
    assert (alt,meta)==(((F(1331,567),F(48,49)),(F(48,49),F(209,126))),
                        (336,4,{3:1,7:1}))
    # Literal (unfolded) finite divisor-sum bounds at higher depths.
    L=literal(Fams[:2],(7,),5,2)
    M=at7
    eps=F(3,32)*(1+F(1,7))+2*F(1,7**3)*(1+F(1,7))
    assert all(0<=M[i][j]-L[i][j]<=eps for i in range(2) for j in range(2))
    print("PASS full-power transfer, PSD increments, dyadic holdout, depth invariance and literal bounds")
if __name__=='__main__':main()
