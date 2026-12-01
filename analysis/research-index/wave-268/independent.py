"""Independent standard-library controls for the pinned Wave 268 data."""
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


def divisors(n):
    return sorted({x for d in range(1, isqrt(n) + 1) if n % d == 0
                   for x in (d, n // d)})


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
    print("Lean input oracle: all 80 cyclotomic rows, 49 marked valuations, both geometries, both heads")
    print("All 42 exact inert residues:",residues)


@cache
def units(q):
    return [a for a in range(q) if gcd(a,q)==1]


@cache
def ramanujan(q,k):
    return prod(p-1 if k%p==0 else -1 for p in prime_factors(q))


def exact_fourier(local_q):
    """Use algebraic trace-norm zero to compare two root-of-unity sums exactly."""
    count = 0
    q = local_q
    for k in (-15,-3,0,1,7,15):
        A = 2*k*pow(8*11,-1,q)
        first = [(x,A*pow(x,-1,q)) for x in units(q)]
        for v in range(q):
            difference = Counter((h+b*(v-x))%q for x,h in first for b in units(q))
            for r in divisors(q):
                Q = q//r
                if gcd(v,Q)==1:
                    shift = 2*k*pow(8*11*r,-1,Q)*pow(v,-1,Q)
                    difference[(r*shift)%q] -= Q*(-1)**len(prime_factors(r))*ramanujan(r,k)
            coeff = [(h,c) for h,c in difference.items() if c]
            norm = sum(c*d*ramanujan(q,(h-i)%q) for h,c in coeff for i,d in coeff)
            assert norm==0
            count += 1
    return count


def crt(congruences):
    x, m = 0,1
    for a,q in congruences:
        x += m*((a-x)*pow(m,-1,q)%q)
        m *= q
    return x,m


def floors(outer,inner,s,t,a,w,endpoint):
    j0 = (a-s)*pow(outer,-1,w)%w
    y = F(endpoint-t,w*outer*inner)+F((t-s)*pow(inner,-1,w*outer),w*outer)-F(j0*pow(inner,-1,w),w)
    r,m = crt(((a,w),(s,outer),(t,inner)))
    assert (y-F(endpoint-r,m)).denominator==1
    return floor(F(endpoint-r,m)),y


def sawtooth(x):
    return x-floor(x)-F(1,2)


def switched(q,v,d,r,w,a,s,t,lower,upper):
    root, P = crt(((a,w),(s,q),(t,v)))
    B = exact(t-root,v)
    L = d*r
    c = -B*pow(w*q,-1,L)%L

    def proj(endpoint):
        phase = F(endpoint-t,w*d*r*q*v)+F(B*pow(L,-1,w*q),w*q)
        assert (phase-F(endpoint-root,L*P)-F(c,L)).denominator==1
        return sum(sawtooth(phase+F(y,r))-sawtooth(d*(phase+F(y,r)))/d for y in units(r))

    total = 0
    for j in range(floor(F(lower-root,P))+1, floor(F(upper-root,P))+1):
        z = exact(root+P*j-t,v)
        total += ramanujan(d,z)*int(gcd(z,r)==1)
    assert proj(lower)-proj(upper)==F(total,d)
    return total


def endpoint_controls():
    assert gcd(W, ADDRESS-S)==gcd(W, ADDRESS-T)==1
    assert T-S==8*3**10 and all(W%p==0 for p in prime_factors(T-S))
    count = sum(exact_fourier(q) for q in (5,15,35,105))
    print("Primitive inversion exact trace-norm checks:",count)
    assert switched(13,17,5,7,8,1,2,4,F(-1,2),F(180001,2)) == switched(
        13,17,5,7,8,1,2,4,F(-1,2),F(100001,2)) + switched(
        13,17,5,7,8,1,2,4,F(100001,2),F(180001,2))
    X = 10**22
    data = ((10302403162558613718923,1258944016303,1421612381911,-1,1),
            (10011763802925849305267,1258934533771,1430156980207,22,0),
            (11090992395993738055523,1258925427059,1400149662959,0,0))
    for N,u,v,weight,hit in data:
        Q=exact(u,23*43)
        for x,y in ((X,2*X),(N-1,N),(N-F(1,2),N),(N,N+F(1,2))):
            expected=weight if x<N<=y else 0
            assert switched(Q,v,23,43,W,ADDRESS,S,T,x,y)==expected
            for a,b,s,t in ((u,v,S,T),(v,u,T,S)):
                fy,_=floors(a,b,s,t,ADDRESS,W,y)
                fx,_=floors(a,b,s,t,ADDRESS,W,x)
                assert fy-fx==hit*int(x<N<=y)
        print("Native switch weight and original hit:",N,weight,hit)

    N,u,v=17320141867213376241515,1258925448173,1409714750179
    q=exact(u,23)
    for a,b,s,t in ((u,v,S,T),(v,u,T,S)):
        vals=[floors(a,b,s,t,ADDRESS,W,end)[0] for end in (N-F(1,2),N,N+F(1,2))]
        assert vals[1]-vals[0]==1 and vals[2]==vals[1]
    for end in (X,N-F(1,2),N,N+F(1,2),2*X):
        full = floors(u,v,S,T,ADDRESS,W,end)[1]
        reduced = floors(q,v,S,T,ADDRESS,W,end)[1]
        assert (23*full-reduced).denominator==1
    for d in (7,11,23,7*11,7*23,11*23,7*11*23):
        for k in range(-40,41):
            g=gcd(d,k)
            assert (-1)**len(prime_factors(d))*ramanujan(d,k)==(
                (-1)**len(prime_factors(g))*prod(p-1 for p in prime_factors(g)))
    print("Both orientations; five resonant endpoint readouts; 567 exact cofactor signs")


def tower():
    U = 714049643
    beta = F(5,4)-F(502294012804831,768000000000000)
    exactmass = (2*U+3*sum((184506506,23533348,23051726,10,8)))/F(5)
    assert exactmass==F(2121374080,5)
    mass = ceil(exactmass)
    cost = beta*(U+mass)/32
    assert mass==424274816 and ceil(cost)==21200274
    for b in (3,5):
        assert pow(b,8,17)!=1 and pow(b,16,17**2)!=1
        assert pow(b,24,97)!=1
    tags = [[r for r in units(480) if r%16==1 and
             (r%32==1 or (r%3==2 if b==3 else r%5 in (2,3)))]
            for b in (3,5)]
    assert [len(tags[0]),len(tags[1]),len(set(tags[0])&set(tags[1]))]==[12,12,10]
    for b in (3,5):
        subgroup = [pow(b,j,17) for j in range(16)]
        for step in (1,2,4,8):
            for j in range(step):
                fibre = subgroup[j::step]
                for z in range(17):
                    assert F(sum((z-i)%17==0 for i in fibre),len(fibre))<=F(1,2)
    print("Corrected exact tower ledger, pre-rounding:",exactmass,cost)
    print("Outward mass and tower ticks:",mass,ceil(cost))


if __name__=="__main__":
    rectangles()
    endpoint_controls()
    tower()
