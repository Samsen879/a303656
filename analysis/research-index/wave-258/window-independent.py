"""Independent rational ledgers for #2177. The N1 ledger and CSV are inputs."""
from collections import Counter, defaultdict
from csv import DictReader
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import comb, isqrt, prod
from pathlib import Path
import gzip
import json

HERE = Path(__file__).resolve().parent
END = HERE / "archive/agent_endpoint"


def upward(x):
    return -(-x.numerator // x.denominator)


def log_bounds(x):
    x = F(x)
    assert x >= 1
    shifts = x.numerator.bit_length() - x.denominator.bit_length()
    y = x / 2**shifts
    if y < 1:
        shifts -= 1
        y *= 2
    assert 1 <= y < 2 and shifts >= 0

    def integrate(u):
        z = (u-1)/(u+1)
        # Truncated geometric expansion of the derivative 2/(1-z^2).
        terms = 24
        lo = sum(2*z**(2*i+1)/(2*i+1) for i in range(terms))
        hi = lo + 2*z**(2*terms+1)/((2*terms+1)*(1-z*z))
        return lo, hi

    a, b = integrate(y)
    c, d = integrate(F(2))
    return a+shifts*c, b+shifts*d


def nth_floor(n, k):
    a = 0
    b = 1 << ((n.bit_length()+k-1)//k)
    while a+1 < b:
        m = (a+b)//2
        if m**k <= n:
            a = m
        else:
            b = m
    return a


def root_up(x, grid):
    n = nth_floor((x*grid**2).__floor__(), 2)
    return F(n+1, grid)


def finite_mass():
    D = 10**6
    prime = bytearray(b"\1")*(D+1)
    prime[:2] = b"\0\0"
    for p in range(2, isqrt(D)+1):
        if prime[p]:
            prime[p*p::p] = b"\0"*((D-p*p)//p+1)
    primes = [p for p in range(7,D+1,4) if prime[p]]
    count, total = 0, 0
    for i,j in product((0,2,3), range(4)):
        scale = (2**i)*(3**j)
        w = 1 if i == 0 else 4
        # Generate the unique squarefree inert part, without a divisor sieve.
        def walk(start, d):
            nonlocal count, total
            count += 1
            total += 10**12*w//d
            for k in range(start,len(primes)):
                p = primes[k]
                if d*p > D:
                    break
                walk(k+1,d*p)
        walk(0,scale)
    assert (count,total) == (177500,8462460465035)
    d_lo,d_hi = F(13815510,10**6),F(13815511,10**6)
    lo,hi=log_bounds(D)
    assert d_lo<lo<=hi<d_hi
    u_lo=F(254,5)-d_hi
    err=lambda v:F(3,125)*(1/v+F(3,2)/v**2)
    h=log_bounds(u_lo/d_hi)[0]/2-err(d_lo)-err(u_lo)
    assert h>F(4897,10000)
    assert F(total,10**12)*(1+h)>F(63,5)
    print("Short divisor ledger:",count,total,"AP lower",float(h))


def coupon(ps, ell, r):
    # Inclusion-exclusion counts exactly j occupied bins. All other row
    # choices miss the ell distinguished bins and have multiplicity p-ell.
    counts = []
    for j in range(len(ps)+1):
        counts.append(comb(ell,j)*sum(
            (-1)**(j-i)*comb(j,i)*prod(p-ell+i for p in ps)
            for i in range(j+1)))
    assert min(counts)>=0 and sum(counts)==prod(ps)
    return sum(F(n,prod(ps))*F(ell,ell-j)**r
               for j,n in enumerate(counts))*prod(F(p-1,p)**r for p in ps)


def pencil(row, r):
    ell, floor, ps = row["ell"], row["survivors_lower"], row["rows"]
    mixed = {z["p"]:z["nonzero_max"] for z in row["mixed"]}
    terms=[]
    for p in ps:
        if p not in mixed:
            terms.append({0:p-ell,ell:ell})
        else:
            m=mixed[p]
            terms.append({0:p*m-m-ell*(ell-1),m:ell*(ell-1),ell:m})
    den=prod(sum(z.values()) for z in terms)
    # Product of coefficient polynomials in independent wide binary slots.
    width=den.bit_length()+1
    polynomial=prod(sum(c << (degree*width) for degree,c in z.items()) for z in terms)
    mask=(1<<width)-1
    v=F(0)
    total=0
    for d in range(len(ps)*ell+1):
        c=(polynomial >> (d*width)) & mask
        total+=c
        rem=ell**2-d
        if rem>=floor:
            v+=F(c,rem**r)
        else:
            v+=F(c,floor**r)*(1+F(r*(floor-rem),floor))
    assert total==den
    return v*F(ell**(2*r),den)*prod(F(p-1,p)**r for p in ps)


def inverse_moments():
    ledger=json.loads(gzip.decompress((END/"sf35803_extension_certificate.json.gz").read_bytes()))
    steps=[(row,tuple(sorted(p for p in row["rows"] if p%4==3)))
           for row in reversed(ledger["moves"])]
    steps=[(row,ps) for row,ps in steps if ps]
    assert [ps for _,ps in steps[:5]]==[(7,),(19,),(31,),(11,),(71,)]
    anchor=next(i for i,(_,ps) in enumerate(steps) if ps==(379,4159))
    assert [ps for _,ps in steps[anchor:anchor+3]]==[(379,4159),(1783,),(163,811)]
    joint=Counter()
    native=defaultdict(dict)
    with (END/"winner_bitset.csv").open() as fp:
        for row in DictReader(fp):
            s,j,k,n,kap=(int(row[x]) for x in ("slice","phase","k","count","kappa"))
            assert 0<=s<216 and 0<=j<36 and 1095<=k<=1575 and n>0
            h=(s-pow(3,j//18,8)-pow(5,j%18,8))%8
            assert kap==(1,2,2,0,1,2,0,0)[h] and kap>0
            code=j*1576+k
            assert code not in native[s]
            native[s][code]=n
            joint[k,kap]+=n
    count=216*3220063
    assert all(sum(native[s].values())==3220063 for s in range(216))
    payload="".join("".join(f"{j}:{n};" for j,n in sorted(native[s].items()))+"\n"
                    for s in range(216))
    assert sha256(payload.encode()).hexdigest()=="265555016f9e1546241563f1307c0c388a9a5d33f17f37914730942151e167f0"
    grid=10**50
    seed=F(1095,1575)/F(2268000,3220063)
    for r,j,cap in ((2,2,F(7,20)),(3,2,F(31,100)),(11,11,F(77,2))):
        factors=[pencil(row["certificate"],r) if "block" in row
                 else coupon(ps,row["ell"],r) for row,ps in steps[5:]]
        assert min(factors)>=1
        m=prod(factors)/seed**r
        h=F(sum(n*upward(grid*F(1095,k)**r/kap**j)
                for (k,kap),n in joint.items()),grid*count)
        assert m*h<cap
        if r==11:
            block=prod(factors[anchor-5:anchor-2])
            assert block>F(3343,125)
            new=m*h/block*F(651,125)
            assert m<1515 and h<F(127,5000) and new<F(187,25)<F(15,2)
            print("Original M11 and H11, improved K11 upper:",float(m),float(h),float(new))
        else:
            print("Joint moment r, kappa power, outward upper:",r,j,float(m*h))


def gate(x,w,old=False):
    Z=21*x//64
    C=x*F(693147,10**6)
    l,u=log_bounds(Z)
    L=F((10**6*l).__floor__(),10**6)
    U=F(upward(10**6*u),10**6)
    if old:
        assert 50<l<u<51
        L,U=F(50),F(51)
    else:
        assert (L,U)==(F(51190131,10**6),F(51190132,10**6))
    assert l>F(254,5) and Z>=3**31 and C>=2*Z and C>=140
    a,b=log_bounds(2)
    assert F(693147,10**6)<a<b<F(25,36)
    assert log_bounds(C)[1] < (75 if old else 76)*F(25,36)
    assert (2*((26*Z)/F(25)/F(69,100)+230))<x
    assert F(x,32)>10*2**33+320 and 10**30<2**100
    assert F(1,2**230-1)<F(1,10**18)
    inert_five=prod(1-F(1,p*p) for p in (3,7,11,19,23))
    split_c=F(891,500)*F(11,28)*inert_five
    err=F(1,420*32)+F(1,280*32**2)
    assert split_c==F(197074944,327511835)
    assert split_c/(1-err)<F(301,500)
    inert_c=F(891,500)*F(11,14)*prod(1-F(1,p*p) for p in (5,13,17))
    assert inert_c/(1-err)<F(4,3)
    assert (F(25,9)*inert_five)**2*F(4,3)<F(761,100)
    assert F(8,3)*101*13*F(28,5)+F(208,3)<20000
    assert 1000*(1+F(1,2**230))<1024
    S=F(891,500)*(U+1/(2*L))
    I=root_up(F(761,100)*U,10**12)
    full=(F(50,9)*(F(3,2)*(S-L)+F(8,5))/C
          +(F(325,108)*Z+F(775,72)*S)/C**2)
    inert=(F(50,9)*(I-F(63,5))/C
           +(F(325,108)*Z+F(80,27)*I)/C**2)
    assert 0<inert<full
    pure = (F(12,nth_floor(Z**3,4))+F(168,nth_floor(Z**7,8))
            +(6019+10*U+37/L)/Z)
    finite=(20000*(1+2*(75 if old else 76)*F(25,36))+512)/C
    raw=F(101,100)*(24*pure+F(3936,25*Z))/F(157,50)**2+finite
    split=F(111,20) if old else root_up(F(301,500)*U,10**6)
    assert split**2>F(301,500)*U
    A=1/(1-F(291803558458345998,10**24))
    beta=A*F(271772074279126736580-759407019371064967,10**24)
    lam=F(8,225)/split
    t=lam*w
    assert w>beta>0
    epsilon=F(1,2**220)
    f=1+F(1,10**18)
    # Maximum of v^11 (w-beta-A*v)^2 occurs at 11(w-beta)/(13*A).
    peak=11*(w-beta)/(13*A)
    soft=F(15,2)*peak**11*(w-beta-A*peak)**2/(A*w**2)
    norm=((A-1)*F(7,20)+beta*F(31,100))/(lam**2*A**3)+soft/t**2
    common=soft+f*(raw+full+(4 if old else 3)*epsilon)/t**2+6*f*epsilon/t
    return t, f, [common+2*f*root_up(p*norm,10**100) for p in (full,inert)]


def finite_gate():
    cap=224202369437801
    base=224201585006408
    grid=10**18
    t, f, values=gate(2**75,F(17,100),True)
    needs=[(p-F(cap-base-2,grid))*t*t/f for p in values]
    assert F(4703904,10**22)<needs[0]<F(4703905,10**22)
    assert F(2112885,10**22)<needs[1]<F(2112886,10**22)
    _,_,values=gate(11*2**72,F(43,250))
    pay=upward(grid*values[1])
    assert 781527899<grid*values[1]<781527900
    assert pay==781527900 and cap-base-2==784431391
    assert base+pay+2==224202366534310<cap
    print("s=75 required raw refunds:",*[format(float(x),".15g") for x in needs])
    print("Earlier-window ticks: base",base,"payment",pay,"endpoints",2,
          "sum",base+pay+2,"room",cap-base-2)


if __name__=="__main__":
    finite_mass()
    inverse_moments()
    finite_gate()
