from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt, lcm

def inert(q):
    for p in range(2,isqrt(q)+1):
        if q%p==0:
            if p%4!=3: return False
            while q%p==0: q//=p
        if p*p>q: break
    return q==1 or q%4==3

def periodic_power(base, m):
    x=1%m
    s={}
    while x not in s:
        s[x]=len(s)
        x=x*base%m
    start=s[x]
    return [r for r,i in s.items() if i>=start]

def hist(A,B,m):
    return Counter((a+b)%m for a in A for b in B)

def at_two(h,L=None):
    if h%2: return F(1)
    if not h:
        if L is None: raise ValueError('zero shift')
        return F(2)
    t=(abs(h)&-abs(h)).bit_length()-1
    return F(2) if L is not None and t>=L else 2-F(3,2**t)

def value_from_labels(H,m,q,L):
    # Same normalized limiting exponent distribution on each label.
    assert m%q==m%2**L==0
    norm=sum(H.values())**2
    out=F(0)
    for a,k in H.items():
        for b in range(a%q,m,q):
            z=H.get(b,0)
            if z:
                out+=k*z*at_two(a-b,L)
    return out/norm/q

def periodic_mean(A,B,T,L):
    """Finite cutoff mean after removing the fixed inert baseline."""
    s=F(0)
    for q in range(1,T+1):
        if inert(q):
            m=lcm(q,2**L)
            s+=value_from_labels(hist(periodic_power(A,m),periodic_power(B,m),m),m,q,L)
    return s

def odd_factor(p,t):
    return (1-F(1,p*p))*sum(F(1,p**j) for j in range(t+1))

def local_check(p,k,shifts):
    m=p**k
    sq={x*x % m for x in range(m)}
    norms={(x+y)%m for x in sq for y in sq}
    for h in shifts:
        raw=F(sum((x+h)%m in norms for x in norms),m)
        if p==2:
            expected=at_two(h)/4
        else:
            t=0; z=h
            while z%p==0: z//=p; t+=1
            expected=odd_factor(p,t)*F(p,p+1)**2
        assert 0<=raw-expected<=F(4,m),(p,h,raw,expected)
    return norms

def main():
    norms=local_check(2,10,(1,2,4,8,42))
    assert sum((x+42)%1024 in norms for x in norms)==129
    for p,k in ((3,6),(7,4),(11,3)):
        local_check(p,k,(1,p,p*p))
    assert (58-8,58-50)==(1**2+7**2,2**2+2**2)
    assert (55-8,55-50)==(47,1**2+2**2)
    assert all(47%d for d in range(2,isqrt(47)+1)) and 47%4==3
    assert 3+5**2==3**3+1
    for A,B in ((3,5),(7,13)):
        # Verify the separate-modulus mean against literal common-period values.
        T,L=9,3
        m=lcm(2**L,*(q for q in range(1,T+1) if inert(q)))
        H=hist(periodic_power(A,m),periodic_power(B,m),m)
        sep=periodic_mean(A,B,T,L)
        direct=sum(F(k*z)*at_two(a-b,L)*
                   sum(F(1,q) for q in range(1,T+1) if inert(q) and (a-b)%q==0)
                   for a,k in H.items() for b,z in H.items())/sum(H.values())**2
        assert direct==sep
        print((A,B), "periodic mean",sep)
    print("PASS: literal local factors and distinct-base periodic means")
if __name__=="__main__": main()
