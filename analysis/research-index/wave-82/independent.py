from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod

def factor(n):
    p=2
    out=[]
    while p*p<=n:
        k=0
        while n%p==0:
            n//=p
            k+=1
        if k:
            out.append((p,k))
        p+=1 if p==2 else 2
    if n>1:
        out.append((n,1))
    return out

def divisors(fs):
    return ((prod(p**k for (p,_),k in zip(fs,ks)),sum(ks))
            for ks in product(*(range(k+1) for _,k in fs)))

def phi(n):
    value=n
    for p,_ in factor(n):
        value-=value//p
    return value

def arithmetic():
    cases=0
    for modulus in (11,19,77,121,209,529):
        for C in (6,80,200,600):
            for h in (13,77):
                units=[c for c in range(C,2*C) if gcd(c,modulus)==1]
                if gcd(h,modulus)!=1:
                    assert all(gcd(-h*pow(c,-1,modulus),modulus)>1 for c in units)
                    continue
                counts=Counter()
                weights={}
                for c in units:
                    w=prod(k+1 for _,k in factor(c))
                    weights[c]=w
                    counts[-h*pow(c,-1,modulus)%modulus]+=w
                assert sum(w*w for w in counts.values()) <= ((C+modulus-1)//modulus)*sum(w*w for w in weights.values())
                cases+=1
    for f in (1,11,19,77,121,209,529):
        for K in (1,7,40,100):
            assert sum((F(phi(f),phi(f*k)) for k in range(1,K+1)),F()) <= sum((F(1,phi(k)) for k in range(1,K+1)),F())
            cases+=1
    for d,C,h in product((11,121,209,1331,2299),(22,121,209,300),(11,55,242,418)):
        g=gcd(d,C)
        for p in (5639,5693,5711):
            if h%g:
                assert (C*p+h)%d
            else:
                a=-(h//g)*pow(C//g,-1,d//g)%(d//g)
                assert ((C*p+h)%d==0)==(p%(d//g)==a)
            cases+=1
    print("address, reduced-root, lifting controls",cases)

def shell():
    X=2**48
    A,q,s,t=557,1087,3206,62174
    C=A*q
    h=(s-t)//9
    controls=(
        (88221127,"fixed",[(8657,6170067613,1)]),
        (88224823,"fixed",[(180623,295734835,-1)]),
        (88211047,"moving",[(1049683,50880287,-1)]),
        (88218103,"moving",[(2556289,20894525,1)]),
    )
    for p,box,expected in controls:
        m=C*p+h
        n=t+9*m
        assert X<n<=2*X and n%1512==443 and p%168==127
        assert all(factor(z)==[(z,1)] for z in (A,q,p))
        assert p%4==q%4==3 and A%4==1 and m%24==5 and m%7
        assert X**51<=p**100<=X**58 and X<=q**1000 and (p*q)**100000<=X**99999
        fs=factor(m)
        ds=dict(divisors([(l,k) for l,k in fs if l%4==3]))
        got=[]
        full_unpadded=[]
        for e,_ in divisors(fs):
            d=m//e
            if d not in ds:
                continue
            sign=1 if e%4==1 else -1
            assert sign==(-1)**ds[d]
            fixed=X**3<=(9*e)**5 and (9*e)**4<X**3
            moving=(9*e*p)**10>=X**11
            # The finite moving gate is the unpadded theta(v)=v-.1 case,
            # equivalent to raising d <= 9m p / X^(11/10) to the 10th power.
            assert moving==(d**10*X**11<=(9*m*p)**10)
            if d**25>X**6 and moving:
                full_unpadded.append((d,e,sign))
            if (box=="fixed" and fixed) or (box=="moving" and moving and (9*e)**5<X**3):
                got.append((d,e,sign))
        assert got==expected
        print("physical",p,m,box,got,"full unpadded" if box=="moving" else "",sorted(full_unpadded) if box=="moving" else "")

def exponents():
    assert F(42,100)>F(2,5) and F(51,100)>F(2,5)
    assert F(51,200)<F(29,100) and F(501,1000)>F(1,2)
    assert F(1)/(4*F(2,5))==F(5,8)
    assert F(1)/(4*F(1,2))==F(1,2)
    assert F(1)/(4*F(6,25))==F(25,24)
    print("squared hard coefficients",F(5,8),F(1,2),F(25,24))

if __name__=="__main__":
    arithmetic()
    shell()
    exponents()
