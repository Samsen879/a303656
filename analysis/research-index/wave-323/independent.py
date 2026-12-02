from collections import Counter
from fractions import Fraction
from functools import cache
from hashlib import sha256
from itertools import permutations,product
from math import gcd,isqrt,prod
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parent
W=145136801226917022041956472894336429954


def vp(n,p):
    assert n
    v=0
    while n%p==0:
        n//=p
        v+=1
    return v


def leg(a,p):
    e=pow(a%p,(p-1)//2,p)
    return -1 if e==p-1 else e


def norm(a,b):
    return a*a-250*b*b


def F(a,b):
    d=norm(a,b)
    r=a*b+W*d
    return 11*r*r+(200*b*b+36*d)*r-16*d*d


def square_at(n,p):
    if n==0:
        return True
    v=vp(n,p)
    u=n//p**v
    return v%2==0 and (u%8==1 if p==2 else leg(u,p)==1)


def pell():
    A,B=39480499,2496966
    assert norm(A,B)==1
    # Partition all 2-adic primitive inputs by their unit coordinate.
    assert all(not square_at(F(x,1),2) for x in range(0,512,2))
    assert all(vp(F(x,1),2)<=7 for x in range(0,512,2))
    for y in range(128):
        assert vp(F(1,y),2)<=4
        assert square_at(F(1,y),2)==(y%8==0 or y%32 in (6,10))
    for a,b in product(range(1,8,2),range(0,8,2)):
        trace=[]
        for j in range(4):
            trace.append(b)
            a,b=(A*a+250*B*b)%8,(B*a+A*b)%8
        assert trace.count(0)==1
    assert all(vp(F(x,1),3)==1 for x in (2,5,8))
    bad13=[x for x in range(169) if x%13==9 and norm(x,1)%169==0]
    assert bad13==[9] and vp(F(9,1),13)==1
    assert vp(norm(113,1),13)==1 and vp(F(113,1),13)==2 and square_at(F(113,1),13)
    for p,x in ((3,1),(13,4)):
        assert F(x,1)%p==1 and norm(x,1)%p==0

    def prime_divisors(n):
        ds=[]
        for p in range(2,isqrt(n)+1):
            if n%p==0:
                ds.append(p)
                while n%p==0:
                    n//=p
        return ds+([n] if n>1 else [])

    def criterion(d):
        if d%8!=1:
            return False
        s=vp(d,5)
        m=d//5**s
        if s not in (0,2,3) or leg(m,5)!=(-1 if s==3 else 1):
            return False
        for p in prime_divisors(m):
            if leg(10,p)!=1:
                return False
            if p not in (3,13):
                x=next(i for i in range(p) if i*i%p==10)
                if leg(11+4*x,p)!=1 and leg(11-4*x,p)!=1:
                    return False
        return True

    def witness(d):
        ps=[2]+prime_divisors(d)
        limit=isqrt((A-1)*d//500)
        for b0 in range(-limit,limit+1):
            n=250*b0*b0+d
            a0=isqrt(n)
            if a0*a0!=n or gcd(a0,b0)!=1:
                continue
            a,b=a0,b0
            for _ in range(9):
                if b>0 and all(square_at(F(a,b),p) for p in ps):
                    assert norm(a,b)==d
                    return (a,b)
                a,b=A*a+250*B*b,B*a+A*b
        return None
    ds=[d for d in range(1,301) if criterion(d)]
    xs=[d for d in range(1,301) if witness(d)]
    assert xs==ds and ds[1]==9
    for d in (25,31**2,5**3*13):
        assert criterion(d) and witness(d)
    assert not criterion(41**2)
    assert F(253,16)%7==6
    print("2512 2, 3, 13 depth gates and finite independent norm witnesses:",ds)
    print("2512 nonempty s=2/s=3/31-square controls:",[bool(witness(d)) for d in (25,1625,961)])


def local_support():
    def hist(p,a,b):
        q=p*p
        return Counter((a*i+b*pow(i,-1,q))%q for i in range(1,q) if i%p)
    # Check by exact polynomial coefficient cancellation, independent of angle selection.
    for p in (7,11):
        q=p*p
        for ell in range(1,q):
            if ell%p==0:
                continue
            for k in range(q):
                b=-4*k
                got=hist(p,ell,b)
                stationary=[x for x in range(1,p) if (ell*x*x-b)%p==0]
                pred=Counter()
                for x in stationary:
                    pred[(ell*x+b*pow(x,-1,q))%q]+=p
                diff=Counter({i:got[i]-pred[i] for i in range(q)})
                assert all(len({diff[i] for i in range(j,q,p)})==1 for j in range(p))
                assert bool(stationary)==(leg(k,p)==leg(-ell,p))
        for u in range(1,q):
            if u%p==0:
                continue
            ell=-pow(4*u*u,-1,q)%q
            got=hist(p,u*ell,-4*u)
            assert all(len({got[i]-p*(i in (2,q-2)) for i in range(j,q,p)})==1 for j in range(p))
    labels=Counter(tuple(leg(k,p) for p in (7,11)) for k in range(77))
    assert all(labels[x]==15 for x in product((-1,1),repeat=2))
    print("2510 all local prime-square stationary histograms checked, 15 classes per label")


def determinant(rows):
    # Fraction-free elimination; unlike the archived permutation expansion.
    rows=[list(x) for x in rows]
    prev=sign=1
    for i in range(len(rows)-1):
        if rows[i][i]==0:
            j=next((k for k in range(i+1,len(rows)) if rows[k][i]),None)
            if j is None:
                return 0
            rows[i],rows[j]=rows[j],rows[i]
            sign=-sign
        pivot=rows[i][i]
        for j in range(i+1,len(rows)):
            for k in range(i+1,len(rows)):
                q,r=divmod(pivot*rows[j][k]-rows[j][i]*rows[i][k],prev)
                assert not r
                rows[j][k]=q
            rows[j][i]=0
        prev=pivot
    return sign*rows[-1][-1]


def floor_root(n,k):
    x=1<<((n.bit_length()+k-1)//k)
    while True:
        y=((k-1)*x+n//x**(k-1))//k
        if y>=x:
            assert x**k<=n<(x+1)**k
            return x
        x=y


def phase3():
    m=22610
    B,C=3**92378,3**m
    A,S=(B-C)//2,(B+C)//2
    ze=[]
    for y in (1,4,2,5,8):
        z=(y*y-1)//3%3
        ze.append((1,z,z*z,y%3,(y*z)%3))
    assert determinant(ze)%3
    q=3**9
    roots={y*y%q:y for y in range(1,q,3)}
    for c0 in (-(52*S)//3**m,52*A//3**m):
        rows=[]
        for w,sgn in ((0,1),(1,1),(2,1),(4,1),(0,-1)):
            t=(c0+9*w*w)%q
            rows.append((1,t,t*t,sgn*roots[t],3*w))
        assert vp(determinant(rows)%q,3)==8
    @cache
    def phi(j):
        d={k for k in range(1,isqrt(j)+1) if j%k==0}
        d|={j//k for k in d}
        z,rem=divmod(3**j-1,prod(phi(k) for k in sorted(d-{j})))
        assert not rem
        return z
    axes=json.loads((ROOT/"sources/2511/axes.json").read_text())
    for i,x in enumerate(axes):
        a=int(x["a_hex"],16)
        d=x["q"]*3**x["ell"]*prod(phi(j) for j in x["J"])
        b,t=A//a,S//d
        assert a*b==A and d*t==S
        l,y=b-13*a,t-13*d
        sigma=l*l+y*y
        u=B+sigma//26
        assert sigma%26==0 and (u%64,u%3)==(27,2) and B<u and u*u<=2*B*B+25
        r=min(vp(x,3) for x in ((d,t) if l%3 else (a,b)))
        e13=7+sum(vp(u+v,13) for v in (-B,B,-C,C))
        e3=2*m+6*r+4
        assert (r,e13,e3)==((3124,9,63968),(1431,7,53810))[i]
        factor=13**e13*sigma**3
        gap1=floor_root(factor*3**(2*m+10)//5,10)
        gap=floor_root(factor*3**e3//5,10)+1
        wb=isqrt(sigma//2)
        full=512*((5*wb+2*gap1-1)//(2*gap1)+m//2)
        one=32*(wb//gap+1)
        print("2511 native e3/count hashes",u%2**32,e3,*[sha256(format(x,"x").encode()).hexdigest() for x in (one,full)])


if __name__=="__main__":
    pell()
    phase3()
    local_support()

