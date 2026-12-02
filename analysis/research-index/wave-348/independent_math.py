"""Independent exact mod-15 prefix, relaxation certificate and finite CRT probes."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations_with_replacement, product
from math import gcd,isqrt,lcm
from operator import mul
from pathlib import Path
from runpy import run_path
from struct import iter_unpack

ROOT=Path(__file__).resolve().parent
BASE=ROOT/"sources/2788"
CYCLE_CLASSES=tuple(x for x in range(15) if gcd(x,15)==1)
PAIRS=tuple(combinations_with_replacement(range(8),2))
LOW=(11784392,8552259,8576071,20879983,8552740,4834122,20879455,8553479,
     8576388,20879454,4820919,8576478,20879981,8553162,8575996)
HIGH=(12350373,9410183,9433994,22011943,9410664,5258662,22011415,9411402,
      9434312,22011414,5245460,9434401,22011941,9411085,9433919)


def cycle(base,n):
    track=[]; seen=set(); x=1%n
    while x not in seen:
        track.append(x);seen.add(x);x=base*x%n
    return track[track.index(x):]


def least_hist(mod):
    arrays=[]
    den=1
    for base in (3,5):
        orbit=cycle(base,mod)
        assert len(orbit)<=mod<65536
        den*=len(orbit)
        a=bytearray(2*mod)
        for v in orbit:
            a[2*v]=1
        arrays.append(int.from_bytes(a,"little"))
    words=tuple(x for x, in iter_unpack("<H",(arrays[0]*arrays[1]).to_bytes(4*mod,"little")))
    return [a+b for a,b in zip(words[:mod],words[mod:])],den


def kernel(p,j,x,y,deep):
    if deep:
        return F(int(x%p==y%p==j%p))
    a,b=(1,4) if p==3 else (9,4)
    left=a if (j-x)%p==0 else b
    right=a if (j-y)%p==0 else b
    return F(left*right-int(x%p==y%p==j%p),p*(p*p-1))


@cache
def local_table(a,b):
    return [[int(180*kernel(3,j,x,y,a)*kernel(5,j,x,y,b)) for j in range(15)]
            for x,y in ((CYCLE_CLASSES[s],CYCLE_CLASSES[t]) for s,t in PAIRS)]


def weight(m):
    return F(1,16*m) if m%2 else F(3,8*m) if m%4==0 else F(0)


def valuation(n,p):
    e=0
    while n%p==0:
        n//=p;e+=1
    return e,n


def collision_prefix():
    low=[F(0)]*15
    e_prefix=[F(0),F(0)]
    for m in range(1,4097):
        w=weight(m)
        e,u=valuation(m,3)
        f,_=valuation(m,5)
        if not w or e==1:
            continue
        e_prefix[e>=2]+=w/len(cycle(3,u))
        if f==1:
            continue
        # Complete convolution in the joint modulus, with no prior grouping of either axis.
        mod=lcm(m,15)
        h,N=least_hist(mod)
        assert sum(h)==N
        H=[]
        for x in CYCLE_CLASSES:
            counts=[0]*m
            for y in range(x,mod,15):
                counts[y%m]=h[y]
            assert sum(counts)*8==N
            H.append(counts)
        q=[0]*15
        for (a,b),c in zip(PAIRS,local_table(e>0,f>0),strict=True):
            mass=sum(map(mul,H[a],H[b]))*(1 if a==b else 2)
            if mass:
                q=[v+mass*d for v,d in zip(q,c,strict=True)]
        factor=w/(180*N*N)
        low=[x+y*factor for x,y in zip(low,q,strict=True)]
    shared=run_path(str(BASE/"order_input.py"))
    a,b=shared["by_order"]()
    E=a[1]+b[1]+F(3773,8*122880)
    t=(E-e_prefix[0],E/6-e_prefix[1])
    factor=[]
    for j in range(15):
        ws=[]
        for a in (False,True):
            averages=[]
            for b in (False,True):
                k=lambda x,y:kernel(3,j,x,y,a)*kernel(5,j,x,y,b)
                P={x:k(x,x)+F(1,90)*(not a and not b and x==j) for x in CYCLE_CLASSES}
                assert all(2*k(x,y)<=P[x]+P[y] for x,y in product(CYCLE_CLASSES,repeat=2))
                averages.append(sum(P.values())/8)
            ws.append(max(averages))
        factor.append(ws)
    assert {tuple(x) for x in factor}=={(F(4,45),0),(F(8,45),0),
                                       (F(2,45),F(1,15)),(F(13,144),F(2,15))}
    high=[x+a*t[0]+b*t[1] for x,(a,b) in zip(low,factor,strict=True)]
    assert tuple((z*10**9).__floor__() for z in low)==LOW
    assert tuple((z*10**9).__ceil__() for z in high)==HIGH
    print("all 15 directed mod-15 bounds matched from complete modulus convolution")


def finite_crt():
    def info(M,odd):
        a,b,c,d=M
        if odd:
            U=(8*(d-c+a+b),8*(d+c+a-b))
            V=(8*(d-c-a-b),8*(d+c-a+b))
        else:
            U=(d+a,b-c)
            V=(d-a,-c-b)
        return (a*d-b*c)%15,*(sum(i*i for i in v)%15 for v in (U,V))
    c=Counter(); prim=Counter()
    for M in product(range(15),repeat=4):
        d=(M[0]*M[3]-M[1]*M[2])%15
        if gcd(gcd(M[0],M[1]),15)==1:
            prim[d]+=1
        if d:
            continue
        z3=all(x%3==0 for x in M);z5=all(x%5==0 for x in M)
        if info(M,False)==(0,0,0):
            c[0]+=z3 and not z5
            c[2]+=not z3 and not z5
        if info(M,True)==(0,5,5):
            c[1]+=not z3 and z5
    assert [c[i] for i in range(3)]==[80,16,0] and set(prim.values())=={2880} and len(prim)==15
    assert info((3,6,-6,3),False)==(0,0,0) and info((5,0,0,15),True)==(0,5,5)
    assert 26==3**0+5**2 and 206==3**4+5**3 and 152==3**3+5**3 and 86==3**4+5
    assert 6**2+12**2==206-26 and 2*10**2==202-2 and 2*5**2==202-152
    print("independent 50625-matrix CRT fibers 80, 16, 0; all determinants have 2880 primitive top rows")


def allocation():
    # Load the exact published witness constants, using a different profile
    # calculation and independently rounding the numerical infima.
    import sys
    sys.path.insert(0,str(BASE))
    try:
        author=run_path(str(BASE/"verify.py"))
    finally:
        sys.path.pop(0)
    P=run_path(str(BASE/"allocation_input.py"))
    L=[F(n,10**9) for n in LOW]; U=[F(n,10**9) for n in HIGH]
    constraints={15:(L,U),6:(P["SIX_LOW"],P["SIX_HIGH"]),
                 3:(P["THREE_LOW"],P["THREE_HIGH"]),2:(P["PARITY_LOW"],P["PARITY_HIGH"]),
                 1:([F(0)],[P["TOTAL_HIGH"]])}
    h,n=least_hist(60)
    squares=Counter((x*x+y*y)%60 for x,y in product(range(60),repeat=2))
    f=[F(sum(h[x]*squares[(y-x)%60] for x in range(60)),3600*n) for y in range(60)]
    g=lambda d,k:sum(F((-1)**i,(2*i+1)*d**(2*i+1)) for i in range(k))
    lo,hi=tuple(((g(2,k)+g(3,k))/2)**2 for k in (26,27))
    u=author["DUAL"]
    z=[max(60*hi*x*x,F(v-10,10**12)) for x,v in zip(f,author["PRIMAL"],strict=True)]
    for m,(lower,upper) in constraints.items():
        for j,(a,b) in enumerate(zip(lower,upper,strict=True)):
            assert a<=sum(z[j::m])<=b
    primal=sum(hi*x*x/y for x,y in zip(f,z,strict=True))
    dual=-sum(s*constraints[m][1][j] for (m,j),s in u.items())
    assert min(u.values())>0
    R=10**20
    for r,n in enumerate(f):
        b=lo*n*n
        a=sum(value for (m,c),value in u.items() if r%m==c)
        v=60*b
        if a*v*v>=b:
            dual+=b/v+a*v
        else:
            c=b*a
            root=isqrt((c.numerator*R*R)//c.denominator)
            dual+=F(2*root,R)
    assert F("0.8848644002")<=dual<=primal<=F("0.8848644034")
    print("independent rational primal and directed dual enclose [0.8848644002, 0.8848644034]")


if __name__=="__main__":
    finite_crt()
    allocation()
    collision_prefix()
