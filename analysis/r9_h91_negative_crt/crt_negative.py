"""Exact CRT negative blocks and admissibility of deflated positive forms."""
from math import gcd,isqrt,prod
from fractions import Fraction

A=(0,1,2,4,5,8,9,10,13,16,17,18,20,25,26,29)
S=(1,2,3,4,5,7,13,14,17)
E=sorted({h-s for h in (41,44,45) for s in S})
O=list(range(-31,90,4))

def prime(x):return x>1 and all(x%p for p in range(2,isqrt(x)+1))
def inert_after(n):
    while True:
        n+=1
        if n%4==3 and prime(n):
            yield n
def crt(pairs):
    t,m=0,1
    for r,d in pairs:
        assert gcd(m,d)==1
        t+=m*((r-t)*pow(m,-1,d)%d)
        m*=d
        assert 0<=t<m
    return t,m
def deflated(Pairs,positives,negatives,cut):
    """Assign fresh inert primes so each negative has v_p=1, positives avoid p."""
    pairs=list(Pairs)
    used=set()
    data=[]
    stream=inert_after(cut)
    for c,b in negatives:
        assert c>0 and all(c*a!=b for a in positives)
        p=next(p for p in stream if c%p and not any(c*a%p==b%p for a in positives)
               and all(m%p for _,m in pairs))
        r=(p-b)*pow(c,-1,p*p)%(p*p)
        assert p not in used
        data.append((p,c,b));used.add(p);pairs.append((r,p*p))
    t,m=crt(pairs)
    for p,c,b in data:
        assert m%(p*p)==0 and (c*t+b)%(p*p)==p
        assert all((t+a)%p for a in positives)
    return t,m,data
def factor_known(n,ps):
    for p in ps:
        while n%p==0:n//=p
    return n
def main():
    neg=[(1,e) for e in E]+[(2,o) for o in O]
    ps=[5,7,11,13,19,23]
    small=[(64,256),(63,243)]+[(p*p,p**3) for p in ps]
    t,M,data=deflated(small,A,neg,127)
    assert len(data)==47 and t%28224==0
    fixed=[]
    for a in A:
        g=gcd(M,t+a)
        x=g
        for p in [2,3,*ps]:
            n=0
            while x%p==0:
                x//=p;n+=1
            if p%4==3:
                assert n%2==0
        assert x==1
        # Positive quotient is always 1 mod 4; g is the exact fixed divisor
        # and no prime dividing M sees an identically zero deflated form.
        v,w=(t+a)//g,M//g
        assert v%4==1 and w%4==0 and gcd(v,w)==1 and w>0
        fixed.append((w,v))
    # All primes <= 16 divide M. For p|M each slope is zero mod p
    # because the fixed valuation is strictly below the modulus valuation,
    # and its residue is not zero. Others >16 cannot be covered by the
    # roots of 16 distinct nonconstant forms.
    small_primes=(2,3,5,7,11,13)
    assert all(M%p==0 for p in small_primes)
    for p in (2,3,*ps,*(p for p,c,b in data)):
        assert all(w%p==0 and v%p for w,v in fixed)
    for i,(w,v) in enumerate(fixed):
        assert all(w*v2!=w2*v for w2,v2 in fixed[:i])
    print("PASS 47 uniform negative certificates; conditional positive tuple has 16 admissible forms")

if __name__=="__main__":main()
