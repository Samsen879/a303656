def factor(n):
    out=[]
    r=2
    while r*r<=n:
        e=0
        while n%r==0:
            n//=r
            e+=1
        if e:
            out.append((r,e))
        r+=1 if r==2 else 2
    if n>1:
        out.append((n,1))
    return out

from fractions import Fraction as F
from itertools import product
from math import prod

def signed(fs):
    for es in product(*(range(e+1) for _,e in fs)):
        yield prod(p**i for (p,_),i in zip(fs,es)),(-1)**sum(es)

def identity(S,small,rough,K):
    D=prod(p**e for p,e in small)
    J=prod(p**e for p,e in rough)
    m=S*D*J
    original=sum(sign for d,sign in signed(small+rough) if S*d<K)
    reduced=sum(sign for d,sign in signed(rough) if D*S*d<K)
    unified=sum(sign for d,sign in signed(rough) if S*d<K)
    band=[(k,sign) for k,sign in signed(rough) if F(m,D*K)<k<=F(m,K)]
    assert original-reduced==sum(sign*((-1)**sum(e for _,e in rough))*sum(v for a,v in signed(small) if a<F(D*K*k,m)) for k,sign in band)
    assert unified-reduced==sum(sign*((-1)**sum(e for _,e in rough)) for k,sign in band)
    return original,reduced,unified

def verify_square():
    X=2**48
    for p,split,rough,want in ((87882943,(5,89),(23687,41719),(-1,1)),(88838359,(29,15889),(727,1327),(1,1))):
        A,q,s,t=557,1087,3206,62174
        K=2**26
        S,J=prod(split),prod(rough)
        n=s+9*A*q*p
        m=121*S*J
        assert n-t==9*m and X<n<=2*X and n%1512==443 and p%168==127
        assert X**501<=p**1000<=X**990 and X<=q**1000 and (p*q)**100000<=X**99999
        assert all(factor(v)==[(v,1)] for v in (A,q,p,11,*split,*rough))
        assert S<K and K*max(rough)<=m and 11<64<min(rough)
        vals=identity(S,[(11,2)],[(r,1) for r in rough],K)
        assert vals[:2]==want
        print("native square",n,m//121,vals)
    tests=0
    for S,small,rough in product((1,5,65), ([],[(11,2)],[(11,4),(19,2)]),
                             ([],[(23,1)],[(23,2)],[(23,1),(31,1)])):
        # Exact lower and upper endpoint equalities with nearby rational cuts.
        for d,_ in signed(small+rough):
            edge=S*d
            for K in (F(2*edge-1,2),F(edge),F(2*edge+1,2)):
                identity(S,small,rough,K)
                tests+=1
    print("strict endpoint and parity-independent controls",tests)

if __name__=="__main__":
    verify_square()
