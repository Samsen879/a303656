"""Independent finite controls for the P4 mixed-depth and native pin claims."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, lcm, prod


def vp(x,p,cap=None):
    d=0
    while x%p==0 and (cap is None or d<cap):
        x//=p
        d+=1
    return d


def mass(q,k,d):
    if d<k:
        return F(q+1,q**k) if d%2 else F(0)
    return F(1,q**(k-1 if k%2 else k))


def trie_control():
    for q in (3,5,7):
        for depth in range(1,5):
            h=q**depth
            # Integrate each terminal disc by locating its entire disjoint shell,
            # adding the exact geometric continuation at the single center disc.
            center=2*h//3
            for k in range(1,depth+1):
                values=[F(0)]*(q**k)
                for r in range(h):
                    d=vp(r-center,q,depth)
                    raw=(F(q)**(-depth) if d%2 else F(0)) if d<depth else (
                        sum(F(q-1,q**(j+1)) for j in range(depth,depth+2) if j%2)
                        /(1-F(1,q*q)))
                    values[r%(q**k)]+=raw*(q+1)
                assert sum(values)==1
                assert all(x==mass(q,k,vp(r-center,q,k)) for r,x in enumerate(values))
                assert sum(x>0 for x in values)==(q**k+q)//(q+1)
    q,K=3,3
    live=[u for u in range(q**K) if (v:=vp(u,q,K))%2 or v==K]
    whole=(1<<len(live))-1
    read=[{sum(1<<j for j,u in enumerate(live) if u%q**k==r)
           for r in range(q**k)} for k in range(1,K+1)]
    for counts in product(range(4),repeat=K):
        seen={0}
        for n,word_masks in zip(counts,read):
            for _ in range(n):
                seen={a | b for a,b in product(seen,word_masks)}
        kraft=sum(F(n,q**k) for k,n in enumerate(counts,1))
        assert (whole in seen)==(kraft>F(1,q+1))
    print("exact parity-tail mass through depth four; exhaustive arbitrary placements on 64 mixed-depth vectors")


def is_prime(n):
    return n>1 and all(n%j for j in range(2,isqrt(n)+1))


def order(a,p):
    x=a%p
    e=1
    while x!=1:
        x=x*a%p
        e+=1
    return e


def crt(rows):
    x,m=0,1
    for n,a in rows:
        assert gcd(n,m)==1
        x+=m*((a-x)*pow(m,-1,n)%n)
        m*=n
    return x,m


def arithmetic_class():
    assert 1+9+81==7*13 and order(9,7)==3 and order(9,13)==3
    for ell in (7,11):
        integer=(9**ell-1)//8
        remaining=integer
        rs=[]
        p=3
        while p*p<=remaining:
            if remaining%p==0:
                if p%4==3: rs.append(p)
                while remaining%p==0:
                    remaining//=p
            p+=2
        if remaining%4==3: rs.append(remaining)
        assert integer%4==3 and integer%ell==1 and rs
        assert all(is_prime(r) and r>=2*ell+1 and order(9,r)==ell for r in rs)
        print("prime order bucket",ell,"inert factors",rs)
    assert F(1,8)-5*F(1,42)==F(1,168)
    assert F(1,8)-F(1,42)==F(17,168)


def native():
    primes=(491,1471,1667,2647,3823,4019,4999)
    assert all(r%4==3 and is_prime(r) for r in primes)
    m=lcm(order(9,7),*(r*(o:=order(9,r))//7**vp(o,7) for r in primes))
    assert m==1460646709876060441197753069 and m%7
    j=lcm(*(p*order(25,p) for p in (7,)+primes))
    assert j==14672196200705027131831429578105
    assert vp(pow(9,m,49)-1,7,2)==1 and pow(25,j,343)==1
    words=(7,14,21,28,35,42,0)
    for p in primes:
        assert pow(9,m*49,p*p)==pow(25,j,p*p)==1
    rows=[(216,71),(7**5,2),*((p*p,pow(9,m*a,p*p)+1+p)
                              for p,a in zip(primes,words))]
    n,M=crt(rows)
    assert n==158787292571493650750313576337723892085150173706641495
    assert M==217531545355764851882592553660253816324150003348200488
    census=Counter()
    for u in range(49):
        failed=[]
        if (n-1-pow(9,m*u,49))%49:
            h=(n-1-pow(9,m*u,49))%49
            assert h%7==0
            failed.append(7)
        for p in primes:
            h=(n-1-pow(9,m*u,p*p))%(p*p)
            if h%p==0:
                assert h==p
                failed.append(p)
        assert len(failed)==1
        census[failed[0]]+=1
    assert census=={7:42,**{p:1 for p in primes}}
    u=343
    h=(n-1-pow(9,m*u,7**5))%(7**5)
    assert vp(h,7,5)==4 and all((n-1-pow(9,m*u,p))%p for p in primes[:-1])
    assert (n-1-pow(9,m*u,4999**2))%(4999**2)==4999
    assert all((n-10)%p for p in (7,)+primes)
    # An independent coordinate lift in the same target CRT class.
    coord_a,coord_b=[],[]
    for modulus,target in rows:
        if modulus in (216,7**5):
            sq={y*y%modulus:y for y in range(modulus)}
            x,y=next((x,sq[(target-10-x*x)%modulus]) for x in range(modulus)
                     if (target-10-x*x)%modulus in sq)
        else:
            p=isqrt(modulus)
            sq={y*y%p:y for y in range(1,p)}
            x,y=next((x,sq[(target-10-x*x)%p]) for x in range(p)
                     if (target-10-x*x)%p in sq)
            y+=p*((target-10-x*x-y*y)//p*pow(2*y,-1,p)%p)
        assert (x*x+y*y+10-target)%modulus==0
        coord_a.append((modulus,x))
        coord_b.append((modulus,y))
    a,_=crt(coord_a)
    b,_=crt(coord_b)
    assert (a*a+b*b+10)%M==n
    print("49 pinned cells each killed by one exact valuation-one gate",sorted(census.items()))
    print("six-reader positive i,j",m*u,0,"self valuation 4; all eight local gates survive unpinned at",1,0)
    print("independently constructed represented integer in the same class:",a*a+b*b+10)
    print("Gaussian coordinates:",a,b)


trie_control()
arithmetic_class()
native()
