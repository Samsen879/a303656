"""Independent rational quadrature, phase and fixed-bridge controls."""
from ast import literal_eval
from bisect import bisect_left,bisect_right
from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import gcd,isqrt,lcm,prod
from pathlib import Path
from zipfile import ZipFile
import json

ROOT=Path(__file__).resolve().parent
Z,H=2**26,27225


def ceil(x,d=1):
    return -((-x)//d)


def root_floor(x,k):
    x=int(x)
    u=1<<((x.bit_length()+k-1)//k)
    l=0
    while u-l>1:
        m=(u+l)//2
        if m**k>x:
            u=m
        else:
            l=m
    return u if u**k<=x else l


PLOG=10**44


def atanh_series(v):
    # Bounds 2*atanh(v), 0<=v<=1/3, on a directed integer scale.
    lo,hi=v*PLOG//1,ceil(v*PLOG)
    r2lo=lo*lo//PLOG
    r2hi=ceil(hi*hi,PLOG)
    pl,ph=lo,hi
    y,z=0,0
    for k in range(56):
        y+=2*pl//(2*k+1)
        z+=ceil(2*ph,2*k+1)
        pl=pl*r2lo//PLOG
        ph=ceil(ph*r2hi,PLOG)
    assert 2*PLOG*F(1,3)**113/(113*(1-F(1,9)))<1
    return y,z+1


L2=atanh_series(F(1,3))


@cache
def ln_exact(x):
    q=F(x)
    assert q>=1
    e=q.numerator.bit_length()-q.denominator.bit_length()
    if q<2**e:
        e-=1
    y=q/F(2)**e
    a,b=atanh_series((y-1)/(y+1))
    return F(a+e*L2[0],PLOG),F(b+e*L2[1],PLOG)


def capacity_tail():
    a,b,e=F(17,50),F(391,100),F(27,10000)
    assert ln_exact(H)[1]<11
    assert ln_exact(3)[1]*(3/F(157,50)**2+(ln_exact(H)[1]+F(3,2))/H+F(1,2*H*H))+F(1,H)<a
    assert F(216,25)*ln_exact(3)[1]*ln_exact(5)[1]<b*b
    assert F(6,125)/ln_exact(Z)[0]+ln_exact(2)[1]/Z<e
    assert F(21055,H)+ln_exact(3)[1]<2
    assert ln_exact(2)[1]+2+F(250637,100000)/(F(891,500)*ln_exact(H)[0])<3
    E=(1-e)*Z
    T=Z*2**20
    assert H*H*a<T and a**3*b**4<2**9
    exponent=F(7,9)
    far=F(2,root_floor(T**7,9))*((ln_exact(T/a)[1]/2+3)/exponent+F(1,2)/exponent**2)
    norm=F(891,3700)*F(2407,1000)*F(Z,Z-1)*(1+e)/ln_exact(Z)[0]

    def integrate(mesh,weighted):
        l=F(0)
        signed=0
        mesh_scale=10**38
        for k in range(-8,20):
            x=Z*F(2)**k
            for j in range(1,mesh+1):
                r=x*(1+F(j,mesh))
                AA=max(H,isqrt(l//a))
                JJ=max(AA,root_floor((l/b)**2,3))
                den=root_floor((AA*JJ)**2,3)
                ratio=(r-l)/(E+l)
                wid=ratio-ratio**2/2+ratio**3/3 if weighted else ratio
                signed+=ceil((ln_exact(AA)[1]+3)*wid*mesh_scale/den)
                l=r
        assert l==T
        return ceil(norm*(F(signed,mesh_scale)+far)*10**24)
    main=integrate(128,True)
    coarse=integrate(64,False)
    assert main==673005679032534044
    assert main<coarse<680000000000000000
    total=main+2801378708131500+6874886269932490+22402026693381137+1
    assert total==705083970703979172
    print("2550 directed fine and coarse off-diagonal ceilings",main,coarse,"full",total)


def safe_orbit(b,m):
    s=[]
    x=1
    while x not in s:
        s.append(x)
        x=x*b%m
    assert x==1
    return s


def law(xs):
    c=Counter(xs)
    return {x:F(v,len(xs)) for x,v in c.items()}


def conv(a,b,m):
    c=defaultdict(F)
    for x,ax in a.items():
        for y,by in b.items():
            c[(x+y)%m]+=ax*by
    return c


def dev(a,b):
    return sum((a.get(z,0)-b.get(z,0))**2 for z in a.keys()|b.keys())


def phase():
    ratios=[]
    for m,k in ((8,1),(56,2)):
        x,y=(safe_orbit(b,m) for b in (3,5))
        x0,y0=law(x),law(y)
        x1,y1=law(x[:k]),law(y[:k])
        ratios.append(dev(conv(x0,y0,m),conv(x1,y1,m))/(dev(x0,x1)+dev(y0,y1)))
        if m==56:
            assert {z%8 for z in x[:k]}=={z%8 for z in x}
            assert {z%8 for z in y[:k]}=={z%8 for z in y}
    assert tuple(ratios)==(F(3,4),F(49,144))
    M=32*13*41
    x,y=[safe_orbit(b,M) for b in (3,5)]
    assert len(x)==24 and len(y)==40 and max(Counter((a+b)%M for a in x for b in y).values())==3
    for b,v in ((3,3),(5,4)):
        assert pow(b,v,13)==1 and pow(b,v,169)!=1
    for b,v in ((3,8),(5,20)):
        assert pow(b,v,41)==1 and pow(b,v,1681)!=1
    assert 3**16<=Z<3**17 and 5**11<=Z<5**12
    for m,b,ord0,checks,H0 in ((3**17,5,2*3**16,(2,3),10000),
                               (5**12,3,4*5**11,(2,5),27225)):
        assert ord0>H0 and pow(b,ord0,m)==1
        assert all(pow(b,ord0//p,m)!=1 for p in checks)
    z=F(1,5)
    shot=sum(i*i*z**i for i in range(12))/sum(z**i for i in range(12))
    assert 0<shot<F(3,8)
    print("2545 true phase controls",tuple(ratios),"lift anchor (24,40,3), e5 moment",shot)


@cache
def cyclo(j):
    d={i for i in range(1,isqrt(j)+1) if j%i==0}
    d|={j//i for i in d}
    p,r=divmod(3**j-1,prod(cyclo(i) for i in d if i!=j))
    assert not r
    return p


def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))


def bridge():
    a=ROOT/"sources/2544"
    with ZipFile(a/"D13_fixed_U_shallow_top_complement.zip") as z:
        fixture=json.loads(z.read("axes.json"))[0]
        case=json.loads(z.read("bridge_case.json"))
    with ZipFile(a/"D13_fixed_U_linked_slopes_13adic.zip") as z:
        stock=[(int(k,16),e) for k,e in literal_eval(z.read("compact_stock.txt").decode())]
    f=[p**e for p,e in stock]
    g,B=3**22610,3**92378
    A,S=(B-g)//2,(B+g)//2
    N=S//g
    a=int(fixture["a_hex"],16)
    d=fixture["q"]*3**fixture["ell"]*prod(cyclo(i) for i in fixture["J"])
    assert A%a==S%d==0
    sigma=(A//a-13*a)**2+(S//d-13*d)**2
    assert sigma%26==0 and (B+sigma//26)%2**32==1694572635
    assert prod(f)==N and all(gcd(x,y)==1 for i,x in enumerate(f) for y in f[:i])
    def boundary(L):
        r=sigma-L*L
        k=(isqrt(r)+isqrt(r+52*S))//(2*g)
        def err(k):
            d=g*k*k-13*N
            assert d>0
            return (d*d-r*k*k)
        if err(k+1)<=0:
            k+=1
        assert err(k)<=0<err(k+1)
        return k, k+int(err(k)<0)
    x,y=[int(a,16) for a in case["bridge"]]
    lo,hi=boundary(x)[1],boundary(y)[0]
    assert lo<hi<f[36]
    orders=[912,2448,2736,5168,7344,8208,15504,46512,139536]
    possible=[p for E in orders for p in range(1+E,16418,E)
              if prime(p) and pow(3,E,p)==1 and
              all(pow(3,E//q,p)!=1 for q in (2,3,17,19) if E%q==0)]
    assert min(possible)==16417
    C=min(possible)**2-1
    pre=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47)
    hits=[]
    for i,E in enumerate(orders,28):
        assert gcd(E,f[i])==1 and cyclo(E)%f[i]==0
        packet=[p for p in range(E+1,C+1,E)
                if all(p%q!=0 or p==q for q in pre)
                and pow(3,E,p)==1 and f[i]%p==0]
        assert all(prime(p) and f[i]%(p*p) for p in packet)
        hits.extend((i,p) for p in packet)
    assert C==269517888 and hits==[(29,1326817),(33,2084833)]
    print("2547 independent exact-order factor threshold",C,"hits",hits)

    mods=(81,256,11,17,19,5,7,13,23,29,31,37,41,43,47,53,59,61,67,71)
    P=lcm(864,*mods)
    sq=[(p,{d*d%p for d in range(p)}) for p in mods]
    G,s0,B0=g%P,sigma%P,(52*A)%P
    menus={29:(1,1326817,f[29]//1326817,f[29]),
           33:(1,2084833,f[33]//2084833,f[33])}
    def big_group(inds):
        result=[(1,1,0,0,False)]
        for i in inds:
            out=[]
            for u,d,a,b,k34 in result:
                vs=menus.get(i,(1,f[i]))
                for j,v in enumerate(vs):
                    if u<=hi//v:
                        out.append((u*v,d*(f[i]//v)%P,j if i==29 else a,
                                    j if i==33 else b,k34 or (i==34 and v>1)))
            result=out
        return sorted(result)
    def small_group(inds):
        result=[(1,1)]
        for i in inds:
            p,e=stock[i]
            result=[(u*p**j,d*p**(e-j)%P) for u,d in result for j in range(e+1)]
        return sorted(result)
    # Cross two separately sorted big product lists rather than traversing whole masks.
    big_a,big_b=big_group(range(18,28)),big_group(range(28,36))
    small_a,small_b=small_group(range(0,8)),small_group(range(8,18))
    vals_b=[x[0] for x in big_b]
    small_vals=[x[0] for x in small_b]
    MS=prod(f[:18])
    counts=defaultdict(lambda:[0,0,0])
    sub=Counter()
    for pa,da,a1,b1,h1 in big_a:
        left=bisect_left(vals_b,ceil(lo,MS*pa))
        right=bisect_right(vals_b,hi//pa)
        for pb,db,a2,b2,h2 in big_b[left:right]:
            p=pa*pb
            key=(a1+a2,b1+b2)
            d=da*db*(f[36]%P)%P
            m,n=ceil(lo,p),min(MS,hi//p)
            if m>n:
                continue
            counts[key][0]+=1
            for sa,ca in small_a:
                j=bisect_left(small_vals,ceil(m,sa))
                k=bisect_right(small_vals,n//sa)
                for sb,cb in small_b[j:k]:
                    kr=(p%P)*(sa*sb)%P
                    dr=d*ca*cb%P
                    R=(G*kr-13*dr)%P
                    L=s0-R*R
                    U=L+B0
                    assert any(L%q not in rs or U%q not in rs for q,rs in sq)
                    counts[key][1]+=1
                    counts[key][2]+=kr%864 in (289,305)
                    if not (h1 or h2) and any(i in (1,2) for i in key):
                        sub[key]+=1
    full=[x for c,x in counts.items() if all(i in (0,3) for i in c)]
    new=[x for c,x in counts.items() if any(i in (1,2) for i in c)]
    total0=tuple(map(sum,zip(*full)))
    total1=tuple(map(sum,zip(*new)))
    assert total0==(1542,58121,6371) and total1==(4553,171652,18959)
    assert sub=={(2,3):599,(3,2):597,(2,2):342}
    print("2544 and 2547 independent split bridge joins, all rejected",total0,total1,sorted(sub.items()))


if __name__=="__main__":
    capacity_tail()
    phase()
    bridge()

