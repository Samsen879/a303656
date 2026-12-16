# python3 -I -B -S code/small_matrices.py
"""Exact data for SMALL_MATRICES.  No imported number-theory packages."""
from math import gcd, isqrt, log, prod
from collections import Counter
from fractions import Fraction
from random import Random

def sieve(n):
    a=bytearray(b'\1')*(n+1)
    for i in range(2,n+1):
        if a[i]:
            yield i
            if i*i<=n:
                a[i*i:n+1:i]=b'\0'*((n-i*i)//i+1)

def true_tables():
    for p in sieve(1800):
        if p<=5 or p%4!=3:continue
        h=(p-1)//2
        gen=next(x for x in range(2,p) if pow(x,h,p)==1 and
                 all(pow(x,h//u,p)!=1 for u in sieve(h) if h%u==0))
        dl={pow(gen,t,p):t for t in range(h)}
        a,b=dl[9%p],dl[25%p]
        g=gcd(h,a,b)
        d=h//g
        assert pow(9,d,p)==pow(25,d,p)==1
        assert len({(pow(9,t,p),pow(25,t,p)) for t in range(d)})==d
        if d>=4: yield d,a//g,b//g,p

def lam(a,b,d):
    for l in range(1,isqrt(d)+1):
        for j in range(-l,l+1):
            if (a*l+b*j)%d==0 or (b*l+a*j)%d==0:return l
    raise AssertionError

def lattice(a,b,d,L):
    z=lam(a,b,d)
    C=Counter((a*i+b*j)%d for i in range(L) for j in range(L))
    assert max(C.values())<=4*(1+L/z)+8*L*L/d
    n=0
    for f in range(2,d+1):
        if d%f:continue
        q=lam(a,b,f)
        assert q*(d//f)>=z
        def term(x):
            t=min(x%f,-x%f)
            return min(Fraction(1),Fraction(f,2*L*t)) if t else 1
        v=sum(term(a*t)*term(b*t) for t in range(1,f))
        assert v<=4*(1+log(f))*f/L
        assert v<=128*(1+log(f))**2*(d/(L*z)+f/L**2)
        n+=1
    return C,z,n

def ratio(d,C):
    u={x:n for x,n in C.items() if gcd(x,d)==1}
    mass=sum(u.values())**2
    H=sum(C.values())
    A=Counter()
    for x,s in u.items():
        inv=pow(x,-1,d)
        for y,t in u.items():A[y*inv%d]+=s*t
    assert sum(A.values())==mass
    V=sum(gcd(t,d)==1 for t in range(d))
    # L1 versus the unconditional submeasure, followed by rational Parseval for convolution.
    err=sum(abs(A[s]*d*d-H*H*V) for s in range(d) if gcd(s,d)==1)
    sq=sum((A[s]*V-mass)**2 for s in range(d) if gcd(s,d)==1)
    assert (sum(abs(A[s]*V-mass) for s in range(d) if gcd(s,d)==1))**2<=V*sq
    return Fraction(err,H*H*d*d)

def near(d,a,b):
    assert gcd(a,b)==gcd(a*b,d)==1
    c=(-d*pow(b,-1,a))%a
    if c*2>a:c-=a
    e=(d+b*c)//a
    assert a*e-c*b==d
    assert max((a+abs(c))**2,(b+e)**2)*10**6<=1366**2*d
    assert (a+b)**2<=d
    s=-a*pow(b,-1,d)%d
    assert (a+s*b)%d==(c+s*e)%d==0
    return s

def boxes():
    sets=cnt=direct=0
    for d in (3**12,3**8*5**4,3**12*5**6,3**10*5**8,3**18,5**13):
        t=isqrt(d)
        seen=set()
        for a in range(90*t//100,91*t//100+3):
            if not 8100*d<=10000*a*a<=8281*d or gcd(a,d)!=1:continue
            for b in range(t//100,2*t//100+3):
                if not d<=10000*b*b<=4*d or gcd(a,b*d)!=1 or gcd(b,d)!=1:continue
                s=near(d,a,b)
                assert s not in seen
                seen.add(s)
                if cnt==0:
                    m=isqrt(9*d//16)
                    C=Counter((x+y*s)%d for x in range(-m,m+1) for y in range(-m,m+1))
                    assert len(C)==d
                    h=isqrt(d//100)
                    assert all(C[(x+y*s)%d]==1 for x in range(-h,h+1) for y in range(-h,h+1))
                    direct=d
                cnt+=1
        if seen:sets+=1
    return sets,cnt,direct

def main():
    t=list(true_tables())
    g=Random(768)
    for i in range(50):
        d=g.choice([3**6,7*11*13,5**4,81*7,13*17,3*5*7*11,315])
        a=g.randrange(d)
        b=g.randrange(d)
        if gcd(a,b,d)==1:t.append((d,a,b,0))
    tests=heights=ndiv=0
    for d,a,b,p in t:
        L=max(2,int(d**.46))
        C,z,n=lattice(a,b,d,L)
        ndiv+=n
        E=ratio(d,C)
        assert 0<=E<=2
        tests+=1
        if not p: continue
        for k in range(20):
            i,j,l,m=(g.randrange(L) for _ in range(4))
            x,y=(a*i+b*j)%d,(a*l+b*m)%d
            if gcd(x*y,d)!=1:continue
            r,s=9**i*25**j,9**l*25**m
            q=y*pow(x,-1,d)%d
            assert pow(r,q,p)==s%p
            if lam(1,q,d)>=L:assert i*m-l*j!=0
            heights+=1
    print("tables true/total, divisor sums, true powers",sum(bool(p) for *_,p in t),tests,ndiv,heights)
    print("rectangles, distinct slopes, full folded box at d",*boxes())
    for K in [10**8,10**9,10**10]:
        assert log(10**6*4)+2*log(K)<.001*K
        assert 54<.5*(2.7**100)
        assert (K*.009)>1000
    print("ok")
if __name__=='__main__':main()
