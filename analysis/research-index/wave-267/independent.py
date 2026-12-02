"""Independent controls for archived Wave 267 inputs. No source checker is executed."""
from ast import Assign, Name, literal_eval, parse
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from itertools import combinations
from math import ceil, exp, gcd, isqrt, log, log1p, pi, prod, sqrt
from pathlib import Path

BASE = Path(__file__).resolve().parent / "sources"
PHYSICAL = (73, 1181, 29, 5501, 53, 956353, 5301533)
POWERS = (20748, 45220, 13260, 184756, 15708, 20020, 12540)
INERT = (7, 11, 19, 23, 31, 101399)


def tuples(pr, file, names):
    tree = parse((BASE / str(pr) / file).read_bytes())
    data = {}
    for node in tree.body:
        if isinstance(node, Assign):
            for target in node.targets:
                if isinstance(target, Name) and target.id in names:
                    data[target.id] = literal_eval(node.value)
    assert set(data) == set(names)
    return (data[k] for k in names)


def exact(a, b):
    q, r = divmod(a, b)
    assert r == 0
    return q


def trial_prime(p):
    return p > 1 and all(p % d for d in range(2, isqrt(p) + 1))


def valuation(n, p):
    assert n
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def factors(n):
    ps = []
    for p in range(2, isqrt(n) + 1):
        if n % p == 0:
            ps.append(p)
            while n % p == 0:
                n //= p
        if p * p > n:
            break
    return ps + ([n] if n > 1 else [])


@cache
def cyclo(n):
    top, bottom = [], []
    ps = factors(n)
    for k in range(len(ps) + 1):
        for subset in combinations(ps, k):
            (top if k % 2 == 0 else bottom).append(3 ** (n // prod(subset)) - 1)
    return exact(prod(top), prod(bottom))


def aurifeuille(n, sign=1):
    return gcd(cyclo(n), 3 ** (n // 6) + 1 + sign * 3 ** ((n // 6 + 1) // 2))


def hexsha(u):
    return sha256(format(u, "x").encode()).hexdigest()


def rows(u):
    out = []
    for p in PHYSICAL:
        row = []
        for power in POWERS:
            r = (pow(u, 2, p * p) - pow(3, power, p * p)) % (p * p)
            row.append(2 if not r else int(r % p == 0))
        out.append(tuple(row))
    return out


def incidence(i, j):
    return (i & j).bit_count() % 2


def native_common(u, b):
    assert u > b and 25 + u * u <= 2 * (25 + b * b)
    assert (u % 64, u % 3) == (27, 2)
    assert u * u > 3 ** max(POWERS)
    assert all(pow(u, 2, p) != pow(3, h, p) for p in INERT for h in POWERS)


def d1():
    orders = (3, 12, 18, 19, 24, 27, 38, 51, 72, 76, 108, 136, 152, 153, 171, 342,
              408, 513, 612, 646, 684, 969, 1368, 1836, 2052, 2907, 3672, 7752, 8721, 23256)
    a = 2 * 3**21088 * 956353 * 18445783 * prod(map(cyclo, orders))
    a *= prod(aurifeuille(n, s) for n, s in ((918, 1), (1026, -1), (5814, -1), (17442, 1)))
    d = exact(23676985187207678801 *
              prod(map(cyclo, (272, 304, 816, 2448, 2736, 8208, 139536))),
              1155979998277555969873265235621575441)
    B, C = 3**92378, 3**22610
    b, e = exact(B - C, 2*a), exact(B + C, 2*d)
    u = exact(a*a + b*b + d*d + e*e, 2)
    assert all(map(trial_prime, PHYSICAL + INERT + (5302369,)))
    native_common(u, B)
    real = exact(b*b + d*d - a*a - e*e, 2)
    assert real**2 + (b*e-a*d)**2 == u*u-B*B
    assert real**2 + (b*e+a*d)**2 == u*u-C*C
    matrix = rows(u)
    expected = [tuple(incidence(i, j) for j in range(1, 8)) for i in range(1, 8)]
    assert matrix == expected
    assert all(sum(x*y for x, y in zip(r, s)) == 2+2*(i == j)
               for i, r in enumerate(matrix) for j, s in enumerate(matrix))
    assert hexsha(u) == "6e8d3c81ed3106733862a1b2afb3c02e37de4f5694d93ee1cf2a27bf36b78ee3"
    p = 5302369
    assert all((u*u - pow(3, h, p)) % p for h in POWERS)
    print("#2239 valuations", " ".join("".join(map(str, r)) for r in matrix))
    print("#2239 physical residues mod p^2", tuple(u % p**2 for p in PHYSICAL))


def parity():
    flags = bytearray([1]) * 100001
    flags[0] = flags[1] = 0
    for p in range(2, 317):
        if flags[p]:
            flags[p*p::p] = bytes((100000-p*p)//p+1)
    markers = [p for p in range(13, len(flags), 4)
               if flags[p] and pow(3, (p-1) >> valuation(p-1, 2), p) != 1]
    ratio = 1 - F(prod(p*p-1 for p in markers), prod(p*p for p in markers))
    assert len(markers) == 3983 and ratio > F(7682447236, 10**12)
    assert ratio * 714049643 > 5485648 and F(5477880) / ratio < 713038415
    q, p = 3650918097921692629, 43811017175060311549
    prime_chain = (6893454079, 3665580419600093, q, p)
    assert trial_prime(prime_chain[0])
    for r, s in zip(prime_chain, prime_chain[1:]):
        assert r*r > s and (s-1) % r == 0
        assert any(pow(a, s-1, s) == 1 and gcd(pow(a, (s-1)//r, s)-1, s) == 1
                   for a in range(2, 100))
    assert pow(3, 3*q, p) == 1 and pow(3, q, p) != 1 and pow(3, 3, p) != 1
    assert pow(5, q, p) == 1 and 5 % p != 1
    for a in (3, 5):
        assert pow(a, 8, 17) != 1 and pow(a, 16, 17**2) != 1
    counts = [sum((r-x) % 17 != 0 for x in range(1, 17)) for r in range(17)]
    assert F(sum(c*c for c in counts), 16**4) == F(241, 4096)
    assert F(241, 4096) / 17 / (1-F(1, 17**2)) == F(4097, 1179648)
    print("#2238 markers", len(markers), format(float(ratio), ".15f"),
          "at envelope", format(float(ratio*714049643), ".6f"),
          "even threshold", format(float(F(5477880)/ratio), ".6f"))

    # Direct quadrature in v=log(t/H), different from the pinned Mellin-series calculation.
    Z = 19*2**61
    C = .334*57500**4 + .49*52200**4 + 3.4*10**14
    cs = ceil(10**6 * sqrt(.602*log(Z) / (1-2*C/((Z-1)*log(Z))))) / 10**6
    A0 = 1 / (1-291803558458345998/10**24)
    V = 6.85 * (cs / ((8/225)*A0))**2
    a = 297/250

    def axis(A, base, cut, density):
        H = cut**2
        x = A*H**2 / ((density-.0001)*Z)
        q0 = 86/125-a*log(base)
        coefficient = 9*a/4
        start = coefficient*log(H)+1.5*(q0-a)
        def integrand(v):
            return (start+coefficient*v)*exp(-1.5*v)*log1p(x*exp(2*v))
        steps = 60000
        spacing = 40/steps
        total = (integrand(0)+integrand(40)+4*sum(integrand(i*spacing) for i in range(1,steps,2))
                 +2*sum(integrand(i*spacing) for i in range(2,steps,2)))*spacing/3
        return 10**18 * V * (12/37)*(density+.0001) / log(Z) * (base*total/(H*cut))

    result = []
    for nu in range(1, 5):
        density = .75 if nu == 1 else 2**(1-nu)
        h = 10**6
        coeff = log(3)*(2/(2**nu*pi*pi)+log(h)**2/(4*log(2)*h)+5*log(h)/(8*log(2)*h))
        coeff = ceil(10**6*(coeff+3/(4*2**nu*h))) / 10**6
        result.append((axis(coeff, 28/9, 57500, density), axis(.49, 16/7, 52200, density)))
    assert [tuple(map(ceil, r)) for r in result] == [
        (140461723,269740655), (77986534,227275995), (39046523,165734722), (19576522,116769486)]
    print("#2238 independent quadrature", [[format(x, ".6f") for x in r] for r in result])


def h91():
    E, S, (x, z) = tuples(2241, "check.py", ("E", "S", "G"))

    def mm(a, b, p):
        return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2)) % p
                     for i in range(2) for j in range(2))

    def pell(n, m):
        acc, power = (1, 0, 0, 1), (x, 250*z, z, x)
        while n:
            if n & 1:
                acc = mm(acc, power, m)
            power = mm(power, power, m)
            n //= 2
        return acc

    def norm_value(t, m):
        z = pell(E+S*t, m)[2]
        return (100*z**4+36*z*z+5) % m

    def list_hits(p, period):
        step, point = pell(S, p), pell(E, p)
        assert pell(S*period, p) == (1, 0, 0, 1)
        assert trial_prime(period) and step != (1, 0, 0, 1)
        hits = []
        for t in range(period):
            z = point[2]
            if (100*z**4+36*z*z+5) % p == 0:
                hits.append(t)
            point = mm(point, step, p)
        return hits

    a, b, c = 5039, 10079, 161263
    assert all(map(trial_prime, (a, b, c)))
    for prime in (3,11,23):
        chi = 1 if pow(250,(prime-1)//2,prime) == 1 else -1
        assert all(norm_value(t,prime) for t in range(prime-chi))
    assert list_hits(a, 229) == []
    assert pell(S*229, a*a) != (1, 0, 0, 1)
    assert pell(S*229*a, a*a) == (1, 0, 0, 1)
    assert 3043 in list_hits(b, a)
    point, step = pell(E+S*3043,b*b), pell(S*a,b*b)
    roots = []
    for j in range(b):
        ordinate = point[2]
        if (100*ordinate**4+36*ordinate**2+5)%(b*b) == 0:
            roots.append((3043+a*j)%b)
        point = mm(point,step,b*b)
    assert roots == [7390]
    assert list_hits(c,b) == [3013,5656]
    controls = [(104123142233293159804, True, (2,0)),
                (1387935965718397115227, True, (1,1)),
                (1413378384843020981536, False, (0,1))]
    for t, read, (vb,vc) in controls:
        assert t % (811*1621) == 43494
        assert (pell(E+S*t, a*a) == pell(E+S*3043, a*a)) == read
        for p,v in ((b,vb),(c,vc)):
            assert norm_value(t, p**v) == 0 < norm_value(t, p**(v+1))
    print("#2241 independent matrix periods, all", b, "lifts; proper pairs", [r[2] for r in controls])


def d13():
    B, C = 3**92378, 3**22610
    A = (B-C)//2
    d = exact(3**13 * 23676985187207678801 *
              prod(map(cyclo, (272,304,816,2448,2736,8208,139536))),
              1155979998277555969873265235621575441 * 5641553)
    e = exact(B+C, 2*d)
    parsed = parse((BASE/"2242"/"trace13.py").read_bytes())
    menus = {node.targets[0].id: literal_eval(node.value) for node in parsed.body
             if isinstance(node, Assign) and isinstance(node.targets[0], Name)
             and node.targets[0].id in ("J1","J2","J3")}
    results = []
    divisors = (
        4*19*19441*25480398173*647*806238245474547206594600647,
        4*37*19441*956353*25480398173*30091*58207944947919348661687*647*184550026574684996930158826967425388484887691903651,
        4*37*956353*647,
    )
    def norm(x,y):
        return x*x+y*y

    def original(a):
        b = exact(A,a)
        x = exact(3*(b-13*a)+2*(e-13*d),26)
        y = exact(-2*(b-13*a)+3*(e-13*d),26)
        u = exact(169*norm(a,d)+norm(b,e),26)
        native_common(u,B)
        assert (x+3*a, y-2*a) != (x,y)
        assert tuple(2*norm(x+h,y+k) for h,k in
                     ((0,0),(3*a,-2*a),(2*d,3*d),(3*a+2*d,3*d-2*a))) == (u-B,u-C,u+C,u+B)
        # Products of opposite corners give both target Gaussian norms.
        for sign, reference in ((-1,B),(1,C)):
            u1,v1 = (x,y) if sign==-1 else (x+3*a,y-2*a)
            u2,v2 = (x+3*a+2*d,y+3*d-2*a) if sign==-1 else (x+2*d,y+3*d)
            assert norm(2*(u1*u2-v1*v2), 2*(u1*v2+v1*u2)) == u*u-reference*reference
        ok = tuple(p for i,(p,r) in enumerate(zip(PHYSICAL, rows(u)), 1)
                   if r == tuple(incidence(i,j) for j in range(1,8)))
        return b, u, ok

    for i,(au,dv) in enumerate(zip(((918,1026),(1026,),(918,)),divisors), 1):
        a = exact(8*prod(map(cyclo, menus[f"J{i}"]))*prod(map(aurifeuille,au)),dv)
        b,u,ok = original(a)
        assert ok == PHYSICAL[:5] and a%3 != 0 and valuation(a,2) == 3
        assert valuation(a,13) == 1 and (a//13)%13 == 10
        assert a % 956353 and b % 956353 == 0 and a % 5301533 == 0 and b % 5301533
        assert (a%73==0) == (i==3)
        assert gcd(a,cyclo(323)) == cyclo(323)//647
        results.append((u % 2**32, 10**4*(25+u*u)//(25+B*B), u % 13**4))
    assert results == [(3368738971,17502,19040),(3247669595,14070,16133),(993846107,15458,8609)]
    print("#2242 three literal controls (tag, height tick, trace)", results)

    anchor_orders = (3,4,6,8,9,12,17,18,34,36,38,54,57,68,72,76,102,114,136,152,153,
                     204,306,342,456,513,612,969,1026,1292,1368,1836,1938,2052,2584,5814,17442,34884)
    a0 = exact(2*C*prod(map(cyclo, anchor_orders))*aurifeuille(918),
               4*19927*956353*3886548956077*1162320517*58207944947919348661687*42433591867081431926031613)
    b0 = exact(A,a0)
    for dy,g, want in ((1,1,9),(3,1,12),(1,73,6),(3,73,8)):
        aa = exact(13*b0,2**(3-dy))*g
        assert exact(A,aa)*pow(8*e,-1,13)%13 == want

    for a, tag, expected in (
        (exact(13*b0,2671208930023547)*14050887197395,1878567579,(73,1181,29,53)),
        (exact(73*13*b0,35386208603)*2900171,1673559387,(73,29,53))):
        b,u,ok = original(a)
        assert u % 2**32 == tag and ok == expected
        assert valuation(a,3) == 0 and a % 956353 == b % 5301533 == 0
        assert gcd(a,cyclo(323)) == cyclo(323)//647
        if tag == 1878567579:
            assert u % 13**4 == 1751
            assert [(valuation(a,p),valuation(b,p)) for p in PHYSICAL] == [
                (0,1),(0,0),(0,0),(0,0),(0,0),(1,0),(0,1)]
            # Representative #2242 panel has both large factors in b.
            aa, bb = exact(a,956353), b*956353
            R = 169*d*d+e*e
            dyadic = sum((169*(aa*x)**2 + (bb*pow(x,-1,128))**2+R-26*27)%128 == 0
                         for x in range(1,32,2))
            counts = [dyadic, 1]
            for p in (73,1181,29,53,956353,5301533):
                g, h, r = 169*aa*aa%p, bb*bb%p, R%p
                assert g or h
                idx = PHYSICAL.index(p)+1
                base = []
                for x in range(1,p):
                    y = x*x%p
                    v = ((g*y+r)*y+h)%p
                    if v == 26*y%p or v == -26*y%p:
                        base.append(x)
                if p == 29:
                    kept = 0
                    for x in base:
                        lifts = 0
                        for k in range(p):
                            t = x+k*p
                            m = p*p
                            val = (169*(aa*t)**2+(bb*pow(t,-1,m))**2+R)*pow(26,-1,m)%m
                            rr = [(val*val-pow(3,h,m))%m for h in POWERS]
                            lifts += all(z and (z%p==0)==bool(incidence(idx,i))
                                         for i,z in enumerate(rr,1))
                        assert lifts == 25
                        kept += lifts
                    counts.append(kept)
                else:
                    counts.append(len(base))
            assert prod(counts)==819200
            print("#2242 independently enumerated representative CRT parts", counts, prod(counts))
    print("#2237 independent literal controls and all four 13-adic orientation residues")


if __name__ == "__main__":
    d1()
    parity()
    h91()
    d13()

