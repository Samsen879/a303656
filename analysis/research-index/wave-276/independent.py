"""Reconstruct the literal D13 certificate and audit quantitative scales."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path

SRC = Path(__file__).resolve().parent / "sources"


def stock_constants():
    path = SRC / "2297/stock13.py"
    raw = path.read_bytes()
    assert sha256(raw).hexdigest() == "55bd0bbf2a13a3d2b9efd4b2ab98aa3e586befbc31dc2d06f91d9609af54b3ae"
    prelude, sep, _ = raw.decode().partition("\nmods = (32,13,73,53)\n")
    assert sep
    stock = {}
    exec(compile(prelude, str(path), "exec"), stock)
    return stock


def prime(n):
    return n > 1 and all(n % j for j in range(2, isqrt(n) + 1))


def hex_hash(n):
    return sha256(format(n, "x").encode()).hexdigest()


def gauss(a, b):
    return a[0]*b[0] - a[1]*b[1], a[0]*b[1] + a[1]*b[0]


def dotnorm(a):
    return sum(x*x for x in a)


def crt(a, m, b, p):
    return a + m * ((b-a)*pow(m, -1, p) % p), m*p


def run_d13():
    k = stock_constants()
    A, B, C, S, d, e = (k[n] for n in ("A", "B", "C", "S", "d", "e"))
    marks, exponents, inert = (k[n] for n in ("F", "E", "I"))
    P, Q = marks[-2:]
    assert (A, B, C, S) == ((3**92378-3**22610)//2, 3**92378,
                            3**22610, (3**92378+3**22610)//2)
    assert d*e == S and len(marks) == len(exponents) == 7 and len(inert) == 6
    numerator_primes = (28729,87211,1116289,15121,101917,17443,13339,757,
                        2440513,12283273,10512289,27361,19441,2851,53923,
                        68477,307,1871,363889)
    denominator_primes = (7,41,109,137,2281,3673)
    assert all(map(prime, (*numerator_primes, *denominator_primes, *marks, *inert)))
    assert all(p % 4 == 3 for p in inert)
    u, v = prod(numerator_primes), prod(denominator_primes)

    packets = [item for item in k["packets"] if item != (919*123343105382171675857,1)]
    idx = 2729
    first = 1
    for p, mult in packets[:16]:
        idx, digit = divmod(idx, mult+1)
        first *= p**digit
    assert idx == 0
    second = sorted(prod(p**i for (p,_),i in zip(packets[16:], choices))
                    for choices in product(*(range(mult+1) for _,mult in packets[16:])))[56484]
    assert k["G"] % Q == 0
    a = k["G"]//Q*P*73*919*first*second
    b, r = divmod(A,a)
    assert r == 0
    assert hex_hash(a) == "1d1ff6baa81f587350b4f9854538cd85cf5afeeab13105ad605579b7c40095ae"
    fixed = 2*3*13*73*P*Q
    assert v == 35906673730123 and b%u == a%v == 0
    assert gcd(u,v) == gcd(u*v,fixed) == 1 and u%647 and u%17443 == 0
    assert pow(3,17442,17443) == 1 and all(pow(3,17442//q,17443) != 1 for q in (2,3,17,19))
    def available(n):
        phi = k["phi"](n)
        while (g := gcd(phi,n*fixed)) > 1:
            phi //= g
        assert gcd(phi,69768//n) == 1
        return gcd(b,phi)
    cap = available(612)
    assert u < cap < available(17442)
    aa, bb = (a//v)*u, (b//u)*v
    assert aa*bb == A and bb%13 == (8*e)%13 == 3

    z = (3,-2)
    apos, dpos = gauss(z,(aa,0)), gauss(z,(0,d))
    cross = gauss(z,(bb-13*aa,e-13*d))
    assert all(t%26 == 0 for t in cross)
    w0 = tuple(t//26 for t in cross)
    w1 = tuple(t+y for t,y in zip(w0,apos))
    w2 = tuple(t+y for t,y in zip(w0,dpos))
    w3 = tuple(t+y for t,y in zip(w1,dpos))
    U = B+2*dotnorm(w0)
    R = 169*d*d+e*e
    assert 26*U == 169*aa*aa+bb*bb+R
    assert tuple(2*dotnorm(w) for w in (w0,w1,w2,w3)) == (U-B,U-C,U+C,U+B)
    N = U*U+25
    denominator = B*B+25
    assert denominator < N <= 2*denominator
    assert 10000*N//denominator == 16969
    for exp, left, right in ((184756,w0,w3),(45220,w1,w2)):
        coords = tuple(2*w for w in gauss(left,right))
        assert dotnorm(coords)+3**exp+25 == N
        print("Gaussian output",exp,"coordinate SHA256",*(sha256(str(int(w<0)).encode()+b":"+abs(w).to_bytes((abs(w).bit_length()+7)//8,"big")).hexdigest() for w in coords))
    assert (U%2**32,U%13**4,U%64,U%3) == (3790546779,3774,27,2)
    assert (U%P**2,U%Q**2) == (800520060416,2576985065238)
    assert hex_hash(U) == "7072ae50ccb4602ec365e92fdcd1e8c97781db2cbd2974549d0c3888eee01fb1"

    passed = []
    for i,p in enumerate(marks,1):
        diff = tuple((U*U-pow(3,h,p*p))%(p*p) for h in exponents)
        actual = tuple(2 if w == 0 else 1 if w%p == 0 else 0 for w in diff)
        expected = tuple((i&j).bit_count()%2 for j in range(1,8))
        if actual == expected:
            passed.append(p)
        print("marked",p,actual,"passes",actual==expected)
    assert tuple(passed) == (P,Q)
    for p in inert:
        nonzero = tuple(bool((U*U-pow(3,h,p))%p) for h in exponents)
        assert all(nonzero)
        print("inert",p,sum(nonzero))
    print("height code 16969 and heads 3790546779 3774; orientation 3")

    # Independent CRT of every low head and all four norm roots at each prime.
    heads = [r for r in range(1,32,2)
             if (169*(a*pow(r,-1,128))**2+(b*r)**2+R)%128 == 26*27%128]
    assert heads == [1,15,17,31]
    assert (a%16,b%4) == (8,2)
    assert (169*a*a+b*b+R)%3 == 26*2%3
    roots = []
    for p in (P,Q):
        assert A%p == 0 and A%(p*p) and ((a%p==0) != (b%p==0))
        squared = {(-26-R)%p,(26-R)%p}
        base = [z for z in range(1,p) if z*z%p in squared]
        assert len(base) == 4
        roots.append(tuple(z*pow(b,-1,p)%p if a%p==0 else 13*a*pow(z,-1,p)%p for z in base))
    orientation = 8*e*pow(b,-1,13)%13
    assert orientation == 8
    L,H = k["L"],k["H"]
    w = 26*isqrt(2*B*B+25)-R
    delta = isqrt(w*w-676*A*A)
    assert (L,H) == (isqrt((w-delta-1)//338)+1,isqrt((w+delta)//338))
    lower, upper = -(-a*u//H), a*u//L
    candidates = set()
    for h,r,s in product(heads,*roots):
        tau,M = crt(orientation,13,h,32)
        tau,M = crt(tau,M,r,P)
        tau,M = crt(tau,M,s,Q)
        residue = tau*u%M
        candidates.update(range(lower+(residue-lower)%M,upper+1,M))
    assert sorted(candidates) == [v,77680800871259] and gcd(a,77680800871259) == 1
    print("fixed-numerator denominator candidates",sorted(candidates),"only first divides a")


def finite_endpoints():
    """Count Gaussian coordinates directly and use exact physical endpoints."""
    def support(lo, hi, residues):
        counts = {}
        for x in range(isqrt(hi//2)+1):
            floor = max(x, isqrt(max(0,lo-x*x))+1)
            for y in range(floor,isqrt(hi-x*x)+1):
                n = x*x+y*y
                if n%216 in residues:
                    counts[n] = counts.get(n,0) + (1 if x == 0 or x == y else 2)
        return counts

    def cdf(a, length, t):
        u = F(min(length,max(0,t-a)),length)
        return u*u*(3-2*u)

    H, length = 215444, 300000
    for alpha, a in ((73,97406569),(181,94989637)):
        reps = support(a, a+H+length+24, {alpha,(alpha+24)%216})
        def h(n):
            return F(reps.get(n,0),3 if n%5==0 else 1)

        def center(m,p):
            exp = 0
            for n in (m,m+24):
                while n%p == 0:
                    n //= p
                    exp += 1
            return F(exp,exp+1)-F(2,p+1)

        exact = [F(0)]*3
        averaged = [F(0)]*3
        for m in sorted(reps):
            if m%216 != alpha:
                continue
            U = h(m)*h(m+24)
            measures = (U,*(U*center(m,p) for p in (13,17)))
            partial = cdf(a,length,m)-cdf(a,length,m-H)
            for i,value in enumerate(measures):
                if m<=a+H:
                    exact[i] += value
                averaged[i] += value*partial
        expected = {
            73:((F(2152),F(-44,21),F(608,9)),(1,1)),
            181:((F(6268,3),F(-752,21),F(-40,27)),(-1,1)),
        }
        assert averaged[0]>0
        signs = tuple((x>0)-(x<0) for x in averaged[1:])
        assert (tuple(exact),signs) == expected[alpha]
        print("physical coordinate and averaged endpoint control",alpha,tuple(exact),signs)


def scales():
    assert F(2,3)-F(25,64) == F(53,192) < F(1,2)
    # (sqrt X / p) / (X / p)^(1/4) at p=P, leaving the logarithm separate.
    assert F(1,2)-F(1,4)-F(3,4)*F(1,6) == F(1,8)
    # Short interval with p^2 at P^2 has a strict coefficient and length margin.
    assert 1-2*F(1,3) == F(1,3)
    assert F(2,3)-F(1,4)-F(3,4)*F(1,3) == F(1,6)
    rms_log = F(1,8)-1+F(1,2)
    per_grid = 2*(rms_log+F(1,8))
    assert (rms_log,per_grid,per_grid+F(1,8)) == (F(-3,8),F(-1,2),F(-3,8))
    assert F(2,3)+F(2,3)*F(1,6) == F(7,9)
    assert F(2,3)*(F(1,8)-1+F(1,8)) == F(-1,2)
    print("analytic scale arithmetic: exceptional 53/192; short-strip margin 1/8; sieve-grid -3/8; fixed-test run 7/9, -1/2")


if __name__ == "__main__":
    run_d13()
    finite_endpoints()
    scales()
