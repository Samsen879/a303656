from fractions import Fraction as F
from itertools import product
from math import isqrt, prod

def norm(a):
    return a[0]**2+a[1]**2

def cubic_controls():
    for x,u,v,y,z,w in product(range(-2,3), repeat=6):
        h,h1,h2=x*x+y*y,u*u+z*z,v*v+w*w
        negative=((z*x,z*y),(z*u,z*z),(z*v,z*w))
        l=4*z
        a,b=h-h1-l*l,h-h2-l*l
        positive=((a,b),(a+2*l*l,b),(a,b+2*l*l))
        for rows,d in [(negative,-z*z),(positive,4*l*l)]:
            assert tuple(norm(row)-norm(rows[0]) for row in rows[1:]) == (d*(h-h1),d*(h-h2))
        # Both T=y+z and T=z preserve the displayed formal identities.
        # T=z in the positive case gives [y^2]F=z(1+i) and [y^3]F=0.
        assert tuple(z*(negative[j][0]-negative[0][0]) for j in (1,2)) == (z*z*(u-x),z*z*(v-x))
    assert [780-s for s in (706,26,106)] == list(map(norm,((7,5),(27,5),(7,25))))
    print("common-T identities",5**6,"pure-low countercontrol T=z, y^2 coefficient z(1+i)")

def factor(n):
    factors=[]
    p=2
    while p*p<=n:
        e=0
        while n%p==0:
            n//=p
            e+=1
        if e:
            factors.append((p,e))
        p+=1 if p==2 else 2
    if n>1:
        factors.append((n,1))
    return factors

def divisor_product(x,factors):
    coeff={}
    inert=[(p,e) for p,e in factors if p%4==3]
    for exps in product(*(range(e+1) for _,e in inert)):
        if prod(p**a for (p,_),a in zip(inert,exps))**2<=x:
            sign=(-1)**sum(exps)
            coeff[0]=coeff.get(0,0)+sign
            for (p,_),a in zip(inert,exps):
                coeff[p]=coeff.get(p,0)-2*a*sign
    return {k:v for k,v in coeff.items() if v}

def native_controls():
    x=2**48
    for n,a,q,p,outer in [(480764180700155,557,1087,88227679,True),
                          (290450880777395,15017,4099,524287,False)]:
        assert x<n<=2*x and n%1512==443
        m=(n-3**4-5**5)//9
        assert 9*m==n-3**4-5**5 and m==a*q*p and m%24==5 and m%7
        assert factor(m)==sorted([(a,1),(q,1),(p,1)]) and a%4==1
        assert q%4==p%4==3
        expect={q:2} if outer else {0:-1,p:2,q:2}
        assert divisor_product(x,factor(m))==expect
        print("native ramp",n,m,sorted(expect.items()))
    # Add an actual even inert part and check both formulas directly
    # on a separate exact divisor input. 11^2 divides the attached norm.
    assert divisor_product(30000**2,[(11,2),(211,1),(223,1)]) == {0:-1,11:2,211:2,223:2}
    assert divisor_product(30000**2,[(11,2),(211,1),(40039,1)]) == {211:2}

SCALE=10**9
GRID=20000

def log_core(r):
    t=(r-1)/(r+1)
    return sum((2*t**(2*j+1)/(2*j+1) for j in range(10)),F(0))

LOG2=log_core(F(2))

def log_lower(r):
    assert r>=1
    k=0
    while r>2:
        r/=2
        k+=1
    return log_core(r)+k*LOG2

def integrate():
    # Use the original v axis for P and the sigma axis for Q.
    delta=F(1,100000)
    lo,hi=501*GRID//1000,990*GRID//1000
    p_scaled=0
    delta_high=isqrt((delta*SCALE**2).__floor__())+1
    for j in range(lo,hi):
        v=F(j+1,GRID)
        rad=1-v-F(1,1000)
        root_low=isqrt((rad*SCALE**2).__floor__())
        p_scaled+=(4*F(root_low-delta_high)/v).__floor__()
    lo,hi=510*GRID//1000,998*GRID//1000
    q_scaled=0
    for j in range(lo,hi):
        left,right=F(j,GRID),F(j+1,GRID)
        radical_hi=isqrt(((1-left)*SCALE**2).__floor__())+1
        log_lo=log_lower(F(499,1000)/(right-F(499,1000)))
        q_scaled+=(((2*left-1)/left)*F(SCALE**2,radical_hi)*log_lo).__floor__()
    lower_p,lower_q=F(p_scaled,GRID*SCALE),F(q_scaled,GRID*SCALE)
    assert lower_p+lower_q>F(171,100)
    sqrt2_upper=F(141422,100000)
    assert sqrt2_upper**2>2
    required=4*(sqrt2_upper-1)+sqrt2_upper/30
    assert lower_p+lower_q>required
    print("direct rational lower bounds",lower_p,lower_q,lower_p+lower_q)
    print("direct strict margin above required",lower_p+lower_q-required)

if __name__=="__main__":
    cubic_controls()
    native_controls()
    integrate()
