"""Rebuild the literal target and independently audit Wave 269 endpoint and energy controls."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from itertools import combinations
from math import ceil, floor, gcd, isqrt, lcm, prod
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
W, ADDRESS = 695533608, 644012603
S, T = 3**10 + 5**8, 3**12 + 5**8


def exact(n, d):
    q, r = divmod(n, d)
    assert not r
    return q


@cache
def divisors(n):
    return sorted({x for d in range(1, isqrt(n) + 1) if n % d == 0
                   for x in (d, n // d)})


@cache
def prime_factors(n):
    out = []
    d = 2
    while d*d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d += 1
    return out + ([n] if n > 1 else [])


@cache
def cyclo3(n):
    primes = prime_factors(n)
    factors = [
        prod(3**(n//prod(row)) - 1 for k in range(parity, len(primes)+1, 2)
             for row in combinations(primes, k))
        for parity in (0, 1)
    ]
    return exact(*factors)


def rectangles():
    code = (ROOT/"sources/2254/LiteralU.lean").read_text()
    stock = list(map(int, re.search(r"def stock : List Nat :=\s*\[([^\]]+)", code)[1].replace(",", " ").split()))
    assert len(stock) == len(set(stock)) == 80
    left = (3,12,18,19,24,27,38,51,72,76,108,136,152,153,171,342,408,513,
            612,646,684,969,1368,1836,2052,2907,3672,7752,8721,23256)
    right = (272,304,816,2448,2736,8208,139536)
    for n in stock:
        all_divisors = divisors(n)
        assert set(all_divisors) <= set(stock)
        assert prod(cyclo3(d) for d in all_divisors) == 3**n-1
    assert set(left+right+(918,1026,5814,17442)) <= set(stock)
    A = 2*3**21088*956353*18445783*prod(map(cyclo3, left))
    for order, sign in ((918,1),(1026,-1),(5814,-1),(17442,1)):
        A *= gcd(cyclo3(order),3**(order//6)+1+sign*3**((order//6+1)//2))
    dn = 23676985187207678801*prod(map(cyclo3,right))
    dd = 1155979998277555969873265235621575441
    D = exact(dn,dd)
    assert dn%(dd+1) == 282561595884458528464018640850905069
    B,C = 3**92378,3**22610
    b,e = exact(B-C,2*A),exact(B+C,2*D)
    assert (A-b)%2 == (D-e)%2 == 0 and min(A,b,D,e)>0
    U = exact(A*A+b*b+D*D+e*e,2)
    target, height = 25+U*U,25+B*B
    R = exact(b*b+D*D-A*A-e*e,2)
    minus,plus = b*e-A*D,b*e+A*D
    assert height<target<=2*height and (U%64,U%3)==(27,2)
    assert (R%101,minus%101,plus%101)==(77,18,97) and minus<0
    assert target==R*R+minus*minus+3**184756+25==R*R+plus*plus+3**45220+25
    assert target!=R*R+minus*minus+3**45220+25
    assert sha256(format(U,'x').encode()).hexdigest()=="6e8d3c81ed3106733862a1b2afb3c02e37de4f5694d93ee1cf2a27bf36b78ee3"
    exponents = (20748,45220,13260,184756,15708,20020,12540)
    marks = (73,1181,29,5501,53,956353,5301533)
    inert = (7,11,19,23,31,101399)
    assert all(prime_factors(p)==[p] and divisors(p)==[1,p] for p in marks+inert)
    assert all(p%4==3 for p in inert)
    assert all(3**h < U**2 for h in exponents)
    residues = []
    for i,p in enumerate(marks,1):
        rs = [(pow(U,2,p*p)-pow(3,h,p*p))%(p*p) for h in exponents]
        assert all(rs) and [int(r%p==0) for r in rs]==[(i&j).bit_count()%2 for j in range(1,8)]
    for p in inert:
        row = tuple((pow(U,2,p)-pow(3,h,p))%p for h in exponents)
        assert all(row)
        residues.append((p,row))
    bad = U*U-3**13260
    assert divisors(47)==[1,47] and 47%4==3 and bad%47==0
    print("Exact 47 control modulo 47 and 47^2:",bad%47,bad%(47**2))
    print("Lean input oracle: all 80 cyclotomic rows, 49 marked valuations, both geometries, both heads")
    print("All 42 exact inert residues:",residues)


def mobius(n):
    primes = prime_factors(n)
    assert prod(primes)==n
    return (-1)**len(primes)


def phi(n):
    return prod(p-1 for p in prime_factors(n))


def crts(items):
    items = list(items)
    M = prod(m for _,m in items)
    return sum(a*(M//m)*pow(M//m,-1,m) for a,m in items)%M,M


def ram(n,z):
    return prod(p-1 if z%p==0 else -1 for p in prime_factors(n))


def psi(x):
    return x-floor(x)-F(1,2)


def points(r,m,x,y):
    return (r+m*j for j in range(floor(F(x-r,m))+1,floor(F(y-r,m))+1))


def projected(u,v,d,w,a,s,t,x,y):
    q = exact(u,d)
    lhs, jump_check, slope_check = F(0),F(0),F(0)
    for r in divisors(q):
        Q, ell = q//r, d*r
        if gcd(Q,v)!=1:
            continue
        R,P = crts(((a,w),(s,Q),(t,v)))
        B = exact(t-R,v)

        def at(E):
            f = F(E-t,w*u*v)+F(B*pow(ell,-1,w*Q),w*Q)
            c = -B*pow(w*Q,-1,ell)%ell
            assert (f-F(E-R,ell*P)-F(c,ell)).denominator==1
            total = sum(F(mobius(h)*mobius(e),h)*psi(h*(r//e)*f)
                        for h in divisors(d) for e in divisors(r))
            if r<=200:
                expanded = sum(F(mobius(h),h)*psi(h*(f+F(b,r)))
                               for b in range(r) if gcd(b,r)==1 for h in divisors(d))
                assert total==expanded
            return total

        factor = F(mobius(d)*mobius(r),d*r)
        lhs += factor*(at(x)-at(y))
        for N in points(R,P,x,y):
            z=exact(N-t,v)
            if gcd(r,z)==1:
                jump_check += factor*F(ram(d,z),d)
        if d==1:
            slope_check += factor*F(phi(r)*(y-x),r*P)
    base,M = crts(((a,w),(t,v)))
    fused = F(0)
    for N in points(base,M,x,y):
        z=exact(N-t,v)
        g=gcd(q,N-s)
        if gcd(q,z)==1:
            fused += F(mobius(d)*ram(d,z)*mobius(q//g)*phi(g),d*d*q)
    common=gcd(q,v)
    slope = F((y-x)*mobius(common)*phi(common),w*q*q*v) if d==1 else F(0)
    assert slope==slope_check and fused==jump_check and lhs==fused-slope
    return fused,slope


def endpoints():
    assert T-S==8*3**10
    assert gcd(W,ADDRESS-S)==gcd(W,ADDRESS-T)==1
    assert all(W%p==0 for p in prime_factors(T-S))
    X=10**22
    fixtures=((10302403162558613718923,1258944016303,1421612381911),
              (10011763802925849305267,1258934533771,1430156980207),
              (11090992395993738055523,1258925427059,1400149662959),
              (17616124692107555971283,1258925427059,23*63448148359))
    total=0
    noncoprime=0
    for N,u,v in fixtures:
        for u0,v0,s,t in ((u,v,S,T),(v,u,T,S)):
            for d in (1,23) if u0%23==0 else (1,):
                for x,y in ((X,2*X),(N-1,N),(N-F(1,2),N),(N,N+F(1,2)),(N,N+1)):
                    projected(u0,v0,d,W,ADDRESS,s,t,x,y)
                    total+=1
                    noncoprime+=int(gcd(u0,v0)>1)
    # Small composite fixtures exercise many physical jumps, shared primes and zero branches.
    for u,v in ((5*7,11),(5*7*13,7*17),(11*13,5*13),
                (5*7*11,5*11),(7*11,5),(5,5)):
        for u0,v0,s,t in ((u,v,2,4),(v,u,4,2)):
            for d in divisors(u0):
                if d!=u0:
                    for x,y in ((F(-1,2),F(70001,2)),(1,3070),(F(1001,2),15000)):
                        projected(u0,v0,d,8,1,s,t,x,y)
                        total+=1

    # For outer prime q and v coprime, check its large-r separated term and its slope.
    q,v,w,a,s,t=1009,1013,8,1,2,4
    R,P=crts(((a,w),(t,v)))
    x,y=0,10**6
    inactive=[N for N in points(R,P,x,y) if (N-s)%q]
    assert all((N-t)%v==0 and 0<(N-t)//v<q for N in inactive)
    # Counts are separated here only to demonstrate the order-Y terms.
    assert abs(F(len(inactive),q)-F((q-1)*(y-x),q*q*P))<F(2,q)
    print("Fused endpoint identities, native and composite controls:",total,"including",noncoprime,
          "shared-factor native windows; prime separate slopes checked")


def ledger():
    U=714049643
    c0,c2,beta=tuple(F(a,768000000000000) for a in
                    (380410462772849,427216566203969,457705987195169))
    caps=tuple(ceil(eta*U+(1-eta)*(184506506+charge+18)) for eta,charge in
               ((F(167,200),185467396),(F(559,1000),92867237)))
    assert caps==(657277149,521475580)
    tower_cap=424274816

    def intersection(slope,intercept):
        return (beta*U-intercept)/(beta+slope)

    switches=(intersection(beta/16,1),intersection(beta/32,1+beta*tower_cap/32))
    pts=[F(0),F(U),*map(F,caps),F(tower_cap)]
    pts.extend(m for m in switches if 0<=m<=U)
    def objective(m):
        g=c0*m+(c2-c0)*min(m,caps[0])+(beta-c2)*min(m,caps[1])
        return g+min(beta*(U-m),1+beta*(m+min(m,tower_cap))/32)
    best=max((objective(m),m) for m in pts)
    cap=ceil(best[0])
    assert best[1]==switches[1]
    assert (cap,cap-49076240,ceil(beta*U)-cap)==(417919676,368843436,7633445)
    # Finite prefix square-root inequality without evaluation of any square root.
    proper,prefix,upper=4718464,79686,6024520
    assert upper-proper-prefix>0
    assert (upper-proper-prefix)**2>=4*proper*prefix>(upper-1-proper-prefix)**2
    sieve=bytearray([1])*35802
    sieve[0]=sieve[1]=0
    for p in range(2,isqrt(35801)+1):
        if sieve[p]:
            sieve[p*p::p]=bytes((35801-p*p)//p+1)
    removed=[2,3,5,17]+[p for p in range(7,35802,4) if sieve[p]]
    J=F(22,7)**2/6*prod(1-F(1,p*p) for p in removed)
    Jup=F(1011241206,10**9)
    assert J<Jup
    z=F(1,2)
    ln81=8*(sum(z**(2*k+1)/(2*k+1) for k in range(64))+
              z**129/(129*(1-z*z)))
    old=148619*10**18*beta*F(41,25)*J/(19*2**61)*(1+F(7,6)*ln81)
    assert (ceil(old),ceil(old+(J-1)*cap))==(20543,4718464)
    assert (49076240-21200274-1-ceil(old))//J==27545774
    assert ceil(20543+Jup*27545774+21200274+1)<=49076240

    p,q=43811017175060311549,3650918097921692629
    assert p==12*q+1
    assert pow(3,3*q,p)==pow(5,q,p)==1
    assert pow(3,q,p)!=1 and pow(3,3,p)!=1 and 5%p!=1
    phase={((3**c+5**e)%8,(-1)**e) for c in (0,1) for e in (0,1)}
    assert phase=={(2,1),(4,1),(6,-1),(0,-1)}
    print("Disjoint cap, gap, proper finite cap, sufficient primitive ticks:",
          cap,cap-49076240,upper,27545774)


if __name__=="__main__":
    rectangles()
    endpoints()
    ledger()
