from fractions import Fraction
from math import gcd, isqrt

Q=216*49*11
fixed=[(3,3),(7,2),(11,1)]
def vp(x,p,k):
    for j in range(k):
        if x%p:return j
        x//=p
    return k

def factors(b):
    g,q=1,Q
    local=Fraction(1)
    for p,k in fixed:
        j=vp(b,p,k)
        if j<k:
            if j&1:return None
            g*=p**j
            q//=p**j
            local*=1+Fraction(1,p)
        else:
            f=k+(k&1)
            g*=p**f
            q//=p**k
            local*=Fraction(p**k,p**f)
    direct=Fraction(Q,g*q)
    for p,k in fixed:
        if q%p==0: direct*=1+Fraction(1,p)
    assert gcd(g,8)==1 and g%8==1 and Q%q==0 and g<=Q**2
    assert direct==local and q%8==0
    return g, q

def two(n):
    if n==0:return True
    for x in range(isqrt(n)+1):
        y=isqrt(n-x*x)
        if x*x+y*y==n:return True
    return False

for r in (71,179):
    hits={True:0,False:0}
    for t in range(Q//216):
        b=(r-206+216*t)%Q
        check=factors(b)
        hits[check is not None]+=1
        for v in (b,b+Q,b+2*Q):
            assert v>0
            if check:
                g,q=check
                if v%g:
                    assert not two(v)  # odd-depth zero class must lift by one digit
                    continue
                assert gcd(v//g,q)==1
                assert two(v)==two(v//g)
            else:
                assert not two(v)
    assert hits=={True:473,False:66}
    print(r,hits)
