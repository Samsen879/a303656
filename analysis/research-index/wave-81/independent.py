from fractions import Fraction as F
from itertools import product
from math import gcd, prod

def factors(n):
    p=2
    out=[]
    while p*p<=n:
        exponent=0
        while n%p==0:
            n//=p
            exponent+=1
        if exponent:
            out.append((p,exponent))
        p+=1 if p==2 else 2
    if n>1:
        out.append((n,1))
    return out

def divisors(fs):
    return ((prod(p**j for (p,_),j in zip(fs,indices)),sum(indices))
            for indices in product(*(range(a+1) for _,a in fs)))

def valuation(n,p):
    v=0
    while n%p==0:
        n//=p
        v+=1
    return v

def verify_local():
    count=0
    for p in (11,19,23):
        unit_sets={j:[a for a in range(p**j) if gcd(a,p)==1] for j in (1,2,3)}
        for c,d in product(range(4),repeat=2):
            C,h=2*p**c,3*p**d
            for j,units in unit_sets.items():
                hits=sum((C*a+h)%p**j==0 for a in units)
                base=min(c,d)
                expected=F(1) if j<=base else F(0) if c!=d else F(1,(p-1)*p**(j-base-1))
                assert F(hits,len(units))==expected
                assert hits<=p**c
                count+=1
        generic=1-F(p,p*p-1)
        finite=sum((F((-1)**j,(p-1)*p**(j-1)) for j in range(1,7)),F(1))
        tail=F(-1,(p-1)*p**6)/(1+F(1,p))
        assert finite+tail==generic
        for c in range(5):
            shifted=int(c%2==0)+(-1)**c*(generic-1)
            assert shifted==(generic if c%2==0 else 1-generic)
        # For all unit residues, an affine pair with lower fixed odd exponent
        # has identically zero full alternating valuation sum.
        assert all(valuation(2*p*a+3*p*p,p)==1 for a in unit_sets[1])
    print("unit local densities and geometric factors",count)

def verify_windows():
    X=2**48
    A,q,s,t=557,1087,3206,62174
    C=A*q
    h=(s-t)//9
    D=2936
    assert D**25<=X**6<(D+1)**25
    expected={88223983:(True,[]),88196263:(False,[]),
              88202479:(False,[(3571,14954630279,-1)]),
              88256071:(False,[(3173,16840665769,1)])}
    for p,(hit_expected,slice_expected) in expected.items():
        n=s+9*C*p
        m=C*p+h
        assert X<n<=2*X and n%1512==443 and p%168==127
        assert factors(p)==[(p,1)] and factors(q)==[(q,1)] and factors(A)==[(A,1)]
        assert p%4==q%4==3 and A%4==1 and m%24==5 and m%7
        assert X**501<=p**1000<=X**990 and X<=q**1000 and (p*q)**100000<=X**99999
        fs=factors(m)
        inert=[(l,a) for l,a in fs if l%4==3]
        ds=dict(divisors(inert))
        short=sum((-1)**j for d,j in ds.items() if d<=D)
        hit=all(a%2==0 for _,a in inert)
        assert hit==hit_expected
        # Replay in the complementary variable first, including all long terms.
        long=0
        got=[]
        bound=X**3
        for e,_ in divisors(fs):
            d=m//e
            if d in ds and d>D:
                sign=1 if e%4==1 else -1
                assert sign==(-1)**ds[d]
                long+=sign
                if (9*e)**4>=bound:
                    got.append((d,e,sign))
        assert short+long==int(hit)
        # Independent p lower gate at theta=1/4, X^(1-theta)=2^36.
        threshold=2**36
        from_moving=[(d,m//d,(-1)**j) for d,j in ds.items() if d>D and
                     p>=F(d*threshold-9*h,9*C)]
        assert sorted(got)==sorted(from_moving)==slice_expected
        if p in (88223983,88196263):
            assert short==1 and all(d==1 or d>D for d in ds)
        print("physical",p,m,short,hit,sorted(got))

def verify_limits():
    level=F(501,2000)
    theta,hard,above=F(1,4),F(6,25),F(1001,4000)
    assert 0<hard<theta<above<level
    # k(theta)^2=1/(4 theta). At theta=1/4 the canceller leaves coefficient 1.
    assert 1/(4*hard)==F(25,24)>1
    assert 1/(4*theta)==1
    assert 1/(4*above)==F(1000,1001)<1
    print("BV logarithmic-margin exponents",level-hard,level-theta,level-above)
    print("squared normalization coefficients",F(25,24),1,F(1000,1001))

if __name__=="__main__":
    verify_local()
    verify_windows()
    verify_limits()
