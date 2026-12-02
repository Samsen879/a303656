"""Exact independent rational, local collision, and insertion checks."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import ceil, gcd, isqrt, lcm, prod


def mul(p,q):
    x,y=p
    z,t=q
    return x*z-y*t,x*t+y*z


def d13_eval(a,s,d,t):
    x=(3*s+2*t-13*(3*a+2*d))/26
    y=(-2*s+3*t-13*(-2*a+3*d))/26
    U=(169*a*a+s*s+169*d*d+t*t)/26
    lo=tuple(2*v for v in mul((x,y),(x+3*a+2*d,y-2*a+3*d)))
    hi=tuple(2*v for v in mul((x+3*a,y-2*a),(x+2*d,y+3*d)))
    assert sum(v*v for v in lo)==U*U-(a*s+d*t)**2
    assert tuple(b-c for b,c in zip(hi,lo))==(24*a*d,10*a*d)
    return U,(x,y),lo,hi


@cache
def cyclo(n):
    divisors={d for k in range(1,isqrt(n)+1) if n%k==0 for d in (k,n//k)}-{n}
    val,rem=divmod(3**n-1,prod(map(cyclo,divisors)))
    assert not rem
    return val


def descent():
    _,w,lo,hi=d13_eval(F(2,13),F(26),1,3)
    assert w==(2,-3) and lo==(16,-28) and hi==(F(256,13),F(-344,13))
    _,w,lo,hi=d13_eval(F(2,13),F(26),13,101)
    assert lo==(444,-608) and hi==(492,-588) and w[0].denominator==13
    orders=(3,6,17,19,24,36,72,108,114,153,228,306,459,646,684,1224,2907,
            3672,3876,4104,7752,8721,11628,23256,69768,4,8,18,54,76,323,342)
    def aur(n):
        return gcd(cyclo(n),3**(n//6)+1+3**((n//6+1)//2))
    a=8*F(prod(map(cyclo,orders))*aur(918)*aur(1026),
          4*19*19441*25480398173*647*806238245474547206594600647)
    d=F(3**13*23676985187207678801*prod(map(cyclo,(272,304,816,2448,2736,8208,139536))),
        1155979998277555969873265235621575441*5641553)
    B,C=3**92378,3**22610
    A,S=(B-C)//2,(B+C)//2
    s,t=A/a,S/d
    assert min(a,s,d,t)>0 and all(v.denominator==1 for v in (a,s,d,t))
    assert a*s==A and d*t==S and A%2==0 and S%2==1 and S%13
    assert s%13 and a%13==0
    U,w,lo,hi=d13_eval(a,s,d,t)
    assert U%2**32==3368738971 and all(v.denominator==1 for v in (U,*w,*lo,*hi))
    ua,wa,la,ha=d13_eval(s/13,13*a,d,t)
    assert s/13>0 and (s/13)*(13*a)==A and ua==U
    assert tuple(v.denominator for v in wa)==(13,13)
    assert any(v.denominator!=1 for v in la+ha)
    print("2300: exact controls and original swap, S mod 13",S%13,"s mod 13",s%13,
          "output denominators",tuple(v.denominator for v in la+ha))


def log_unit(x):
    q=(x-1)/(x+1)
    lo=sum((2*q**(2*j+1)/(2*j+1) for j in range(60)),F(0))
    return lo,lo+2*q**121/(121*(1-q*q))


def log_bounds(x):
    x=F(x)
    k=x.numerator.bit_length()-x.denominator.bit_length()
    if x<F(2)**k:
        k-=1
    assert k>=0
    a,b=log_unit(x/F(2)**k)
    lo,hi=log_unit(F(2))
    return a+k*lo,b+k*hi


def ratio_ledger():
    Z=19*2**61
    H3,H5=57500**2,52200**2
    L=log_bounds(Z)[0]
    beta=F(5,4)-F(502294012804831,768000000000000)
    scale=148619*10**18
    low,high=F(9999,10000),F(10001,10000)
    logz,log2=log_bounds(H3*H5)[1],log_bounds(2)[1]
    A,B=F(6,5)*logz+F(8,5),F(6,5)*log2
    D=F(167,500)/(low*Z)
    V,W=log_bounds(1+4*D*H3**2)[1],2*log2
    # Use finite geometric sums plus their exact analytic tail moments.
    J=24
    poly=lambda j:(A+B*j)*(V+W*j)
    head=sum((poly(j)/2**j for j in range(J)),F(0))
    tail=(2*poly(J)+2*(A*W+B*V+2*B*W*J)+6*B*W)/2**J
    diagonal=scale*beta*F(Z,Z-1)*high*(head+tail)/(L*H3*H5)
    eps=F(9,100000)
    assert F(1,420)/L+F(2,Z)<eps # log(3)<2, so include its whole contribution.
    assert F(Z,Z-1)*(1+3*eps)<F(10003,10000)
    units=scale*beta*F(41,25)*2**16*F(10003,10000)/(Z*L)
    assert (ceil(diagonal),ceil(units),ceil(diagonal+units))==(40895,4805939,4846834)
    assert 130689130-ceil(diagonal+units)==125842296
    print("2299: diagonal",ceil(diagonal),"large image",ceil(units),"combined",
          ceil(diagonal+units),"residual",130689130-ceil(diagonal+units))


@cache
def orbit(a,m):
    q=[1%m]
    while (x:=a*q[-1]%m)!=q[0]:
        q.append(x)
    return tuple(q)


@cache
def image(m):
    inv=pow(5,-1,m)
    return {a*b%m for a,b in product(orbit(3,m),orbit(inv,m))}


def ratio_collision(b,m,n):
    d=b*m
    A,B=orbit(3,d),orbit(5,d)
    c_period=lcm(len(A),n)
    total=F(0)
    for h,k in product(range(0,c_period,n),range(len(B))):
        x,y=A[h%len(A)]-1,B[k]-1
        if gcd(d,x)!=gcd(d,y):
            continue
        g=gcd(d,x)
        r=d//g
        t=-(y//g)*pow(x//g,-1,r)%r
        G=image(r)
        if t in G:
            total+=F(1,len(G))
    return total/(c_period*len(B))


def ell_part(n,p):
    m=1
    while n%p==0:
        n//=p
        m*=p
    return m


def ell_image_kernel(primes,ell):
    local=tuple(ell_part(p-1,ell) for p in primes)
    # Project to all ell-primary groups before taking the common two-generator image.
    gens=[tuple(pow(b,(p-1)//q,p) for p,q in zip(primes,local)) for b in (3,5)]
    unit=(1,)*len(primes)
    visited={unit}
    todo=[unit]
    while todo:
        u=todo.pop()
        for gen in gens:
            v=tuple(a*b%p for a,b,p in zip(u,gen,primes))
            if v not in visited:
                visited.add(v)
                todo.append(v)
    return len({x[0] for x in visited if x[1:]==unit[1:]})


def ratios():
    C=tuple(ratio_collision(b,8,4) for b in (1,13,29,377))
    assert C==(F(1,8),F(7,288),F(2,343),F(1,882))
    val=(C[0]-13*C[1]-29*C[2]+377*C[3])/377
    assert val==F(6655,37241568)
    primes=(2,7,11,13,17,19,23,29,31,37,41,43,47,53)
    p=98*prod(primes[1:])+1
    q=336*prod(primes[1:])+1
    r=(353,72077,64781,86861,143257,30529)
    vals=[prod(ell_image_kernel(packed,ell) for ell in primes) for packed in ((p,q),(p,*r))]
    assert vals==[53228958846077073059,29780193989]
    # Independently construct a common nontrivial collision via the small
    # matched quotient, rather than using the published slope table.
    markers=[]
    for t in r:
        ell=gcd(t-1,(p-1)//2)
        a=pow(3,(t-1)//ell,t)
        b=pow(5,(t-1)//ell,t)
        slope=orbit(a,t).index(b)
        assert len(orbit(a,t))==ell and slope
        assert pow(5,(p-1)//ell,p)==pow(3,slope*((p-1)//ell),p)
        markers.append((ell,slope))
    Q=prod(ell for ell,_ in markers)
    k=lcm(*(t-1 for t in (p,*r)))//Q
    h=k*(sum(s*(Q//ell)*pow(Q//ell,-1,ell) for ell,s in markers)%Q)
    assert all(pow(3,h,t)==pow(5,k,t)!=1 for t in (p,*r))
    print("2299: signed primitive",val,"ratio kernels",*vals,"nontrivial mixed collision passed")


def insertion():
    # Count both oriented lines and the zero pair in split coordinates.
    for p in (5,13,17,37,41):
        norm=Counter(a*b%p for a,b in product(range(p),repeat=2))
        total=sum(v*norm[(u+24)%p] for u,v in norm.items())
        assert total==p*(p*p-1)
        for t in ((-24)%p,24%p):
            oriented=p*norm[t]
            zero=norm[t]
            assert F(oriented,total)==F(1,p+1) and F(zero,total)==F(1,p*(p+1))
    X,H,cap=10**8,215444,29
    M=216
    assert (H-1)**3<X**2<H**3
    bound=isqrt(2*X+24)
    sieve=bytearray(b"\1")*(bound+1)
    sieve[:2]=b"\0\0"
    for p in range(2,isqrt(bound)+1):
        if sieve[p]:
            sieve[p*p::p]=bytes((bound-p*p)//p+1)
    primes=[p for p in range(2,bound+1) if sieve[p]]

    @cache
    def factors(n):
        d=n
        out={}
        for p in primes:
            if p*p>d:
                break
            power=0
            while d%p==0:
                d//=p
                power+=1
            if power:
                out[p]=power
        if d>1:
            out[d]=1
        assert prod(p**j for p,j in out.items())==n
        return out

    @cache
    def weight(n):
        stock=factors(n)
        if any(e%2 and p%4==3 for p,e in stock.items()):
            return F(0)
        return prod((e+1 if p>cap else (e+1)*F(p-2,2*p-1))
                    for p,e in stock.items() if p%4==1)

    expected={73:(182,F(232856,627),F(7202848,15675)),
              181:(179,F(6187036,15675),F(186594,475))}
    for alpha,Z in ((73,97406569),(181,94989637)):
        count=0
        first=defaultdict(F)
        for m in range(Z+1+(alpha-Z-1)%M,Z+H+1,M):
            U=weight(m)*weight(m+24)
            count+=bool(U)
            for s in (0,24):
                n,t=m+s,m+24-s
                for p,j in factors(n).items():
                    if p%4!=1 or p<=cap:
                        continue
                    assert (2*weight(n//p)-(weight(n//(p*p)) if j>=2 else 0))*weight(t)==U
                    if p>=H:
                        assert j==1
                        first[s]+=weight(n//p)*weight(t)
        switched=[]
        for s in (0,24):
            val=F(0)
            for a in range(1,(Z+H+s)//H+1):
                if gcd(a,M)!=1 or not weight(a):
                    continue
                u,v=max(H-1,(Z+s)//a),(Z+H+s)//a
                address=(alpha+s)*pow(a,-1,M)%M
                for p in range(u+1+(address-u-1)%M,v+1,M):
                    assert Z<a*p-s<=Z+H and (a*p-s)%M==alpha
                    if p%4==1 and factors(p)=={p:1}:
                        val+=weight(a)*weight(a*p+24-2*s)
            assert val==first[s]
            switched.append(val)
        assert (count,*switched)==expected[alpha]
        print("2303: phase",alpha,"Boolean",count,"exact switched far legs",*switched)


if __name__=="__main__":
    descent()
    ratio_ledger()
    ratios()
    insertion()
