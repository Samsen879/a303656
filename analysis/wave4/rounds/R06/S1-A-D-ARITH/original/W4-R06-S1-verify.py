#!/usr/bin/env python3
"""W4-R06-S1: exact checks for the fixed-layer joint interpolation lemma."""
from math import comb, gcd, isqrt
from fractions import Fraction
from runpy import run_path
import sys


def column(M, orders, u, v):
    out = {}
    N = M//3
    for h, m in orders:
        e = (u+h*v) % M
        terms = [(e, 1)] if e < 2*N else [(e-N, -1), (e-2*N, -1)]
        for i in range(min(m-1, u)+1):
            for j in range(min(m-1-i, v)+1):
                a = comb(u, i)*comb(v, j)
                for r, sign in terms:
                    out[h, i, j, r] = sign*a
    return out


def difference(x, a, y, b):
    out = {t:a*c for t,c in x.items()}
    for t,c in y.items():
        out[t] = out.get(t, 0)-b*c
        if not out[t]:
            del out[t]
    return out


def primitive(row, coeff):
    g = 0
    for x in row.values():
        g = gcd(g, x)
        if g == 1:
            return row, coeff
    for x in coeff.values():
        g = gcd(g, x)
        if g == 1:
            return row, coeff
    return ({t:x//g for t,x in row.items()}, {t:x//g for t,x in coeff.items()})


def witness(M, orders, B):
    piv = {}
    for degree in range(2*B+1):
        for u in range(max(0,degree-B), min(B,degree)+1):
            v = degree-u
            row, coeff = column(M, orders, u, v), {(u,v):1}
            while row:
                t = min(row)
                if t not in piv:
                    piv[t] = (row, coeff)
                    break
                r, c = piv[t]
                a, b = r[t], row[t]
                g = gcd(a,b)
                a, b = a//g, b//g
                row = difference(row, a, r, b)
                coeff = difference(coeff, a, c, b)
                row, coeff = primitive(row, coeff)
            else:
                return dict(sorted(coeff.items())), len(piv)
    raise ValueError("no witness in this box")


def check_jets(poly, M, orders):
    """Independent test: a length-M residue array must have equal thirds."""
    n = M//3
    jets = 0
    for h, mult in orders:
        for i in range(mult):
            for j in range(mult-i):
                coeff = [0]*M
                for (a,b), c in poly.items():
                    if a >= i and b >= j:
                        coeff[(a+b*h) % M] += c*comb(a,i)*comb(b,j)
                assert coeff[:n] == coeff[n:2*n] == coeff[2*n:]
                jets += 1
    return jets


def modular_value(poly, x, y, M):
    return sum(c*pow(x,a,M)*pow(y,b,M) for (a,b),c in poly.items()) % M


def hensel_root(x, M, p, e):
    """Lift a simple residue root of Z^M-1 to p^e, one digit at a time."""
    z = x % p
    assert pow(z,M,p) == 1
    inverse = pow(M*pow(z,M-1,p), -1, p)
    mod = p
    for _ in range(1,e):
        error = (pow(z, M, mod*p) - 1) % (mod*p)
        digit = -(error//mod)*inverse % p
        z += mod*digit
        mod *= p
    assert pow(z,M,mod) == 1
    return z


def ceild(a,b):
    return (a+b-1)//b


def dominance(poly, L):
    heights = sorted((3**a * 5**b for a,b in poly), reverse=True)
    assert len(heights) == len(set(heights))
    if len(heights) == 1:
        return 0
    leading, second = heights[:2]
    block = ceild(second, leading-second)
    size = sum(abs(c) for c in poly.values())
    exponent = size.bit_length()
    assert 2*L >= block*exponent and 2**exponent > size
    return block*exponent


def controls(poly, reference):
    data = [(86093443,16,24212572,1,2),
            (411782264189299,30,84686327651192,2,3)]
    for p,k,d,s,mult in data:
        H, M = 3**k, 27
        L = H//M
        assert p == 1+2*H and p % 4 == 3
        assert pow(9,H,p) == 1 and gcd(pow(9,H//3,p)-1,p) == 1
        assert (H+1)**2 > p and pow(9,d,p) == 25 and d % 3 != 0
        if reference is not None:
            assert reference["periods"](p) == (H,H) and reference["is_inert"](p)
        assert (d*d+2) % 3**s == 0 and (d*d+2) % 3**(s+1) != 0
        h = d % M
        assert (h,mult) in [(7,2),(16,2),(25,2),(23,3)]
        mod = p**mult
        x,y = pow(9,L,mod), pow(25,L,mod)
        z = hensel_root(x,M,p,mult)
        assert (x-z) % p == (y-pow(z,h,mod)) % p == 0
        assert modular_value(poly,x,y,mod) == 0
        certificate = dominance(poly,L)
        print(f"native p={p}, k={k}, s={s}, h={h}, p^{mult} divides value, "
              f"dominance needs 2L>={certificate}, cofactor=1")


def lattice_gcd(u, v):
    # The two axes of (1+t)^u(1-t)^v Z[t], with t^2 = -2.
    a, b = 1, 0
    for sign, count in ((1, u), (-1, v)):
        for _ in range(count):
            a, b = a-2*sign*b, b+sign*a

    def difference(row, col):
        n = 9**max(row,0) * 25**max(col,0)
        d = 9**max(-row,0) * 25**max(-col,0)
        return abs(n-d)

    value = gcd(difference(a,b), difference(-2*b,a))
    for q in (2,3,5):
        while value % q == 0:
            value //= q
    return value


def native_layer(poly):
    # A single pre-named small layer, evaluated in full using integers.
    k, M = 4, 27
    H, L = 3**k, 3**k//M
    modulus = 1 + 9**(H//3) + 9**(2*H//3)
    exact = 1
    found = []
    for s,mult in ((1,1),(2,2)):
        N = 3**(s+1)
        level = H//N
        cells = [gcd(modulus, abs(25**level - 9**(h*level)))
                 for h in range(N) if (h*h+2) % (N//3) == 0
                 and (h*h+2) % N != 0]
        assert len(cells) == 4
        scalar = 1
        for cell in cells:
            assert gcd(scalar,cell) == 1
            scalar *= cell
        corners = []
        for u,v in ((k,k-s),(k-s,k)):
            top = lattice_gcd(u,v)*lattice_gcd(u-1,v-1)
            bot = lattice_gcd(u-1,v)*lattice_gcd(u,v-1)
            assert top % bot == 0
            corners.append(top//bot)
        assert scalar == corners[0]*corners[1] and gcd(exact,scalar) == 1
        exact *= scalar**mult
        found.append((s,scalar,tuple(corners)))
    x,y = 9**L,25**L
    value = sum(c*x**a*y**b for (a,b),c in poly.items())
    assert value != 0 and value % exact == 0
    print(f"native k=4: (s,C,corners)={found}, joint divisor={exact}, "
          f"nonzero integer value has {abs(value).bit_length()} bits")


def formal_prime_powers(poly, orders):
    # The prime is a named frozen control. The units below are synthetic.
    p,M = 163,27
    g = pow(9,3,p)
    assert pow(g,M,p) == 1 and pow(g,M//3,p) != 1
    total = 0
    for h,mult in orders:
        for e in (1,2,3):
            mod = p**(e*mult)
            z = hensel_root(g,M,p,e*mult)
            for dx,dy in ((1,0),(0,1),(1,1),(2,-1)):
                x,y = z+p**e*dx, pow(z,h,mod)+p**e*dy
                assert modular_value(poly,x,y,mod) == 0
                total += 1
    print(f"formal q^e -> q^(e*m) Taylor checks: {total}")


def crt_control(poly):
    # The two choices put r either at another depth or at another upper lift.
    q,r,M = 163,487,27
    assert all(p % i for p in (q,r) for i in range(2,isqrt(p)+1))
    for other_h,other_mult in ((23,3),(16,2)):
        first, second = q**4, r**(2*other_mult)
        records = [(q,first,7,3,4), (r,second,other_h,9,2*other_mult)]
        points = []
        for prime,mod,h,exponent,digits in records:
            g = pow(9,exponent,prime)
            assert pow(g,M,prime) == 1 and pow(g,M//3,prime) != 1
            z = hensel_root(g,M,prime,digits)
            points.append(((z+prime**2)%mod, (pow(z,h,mod)+2*prime**2)%mod))

        def combine(a,b):
            return a+first*((b-a)*pow(first,-1,second) % second)

        x,y = (combine(points[0][j],points[1][j]) for j in range(2))
        modulus = first*second
        scalar = 1+pow(x,9,modulus)+pow(x,18,modulus)
        raw = {h:gcd(modulus,scalar,y-pow(x,h,modulus)) for h in range(M)}
        hits = {}
        for s in (1,2):
            N = 3**(s+1)
            for h in range(N):
                if (h*h+2) % (N//3) == 0 and (h*h+2) % N != 0:
                    level = M//N
                    projected = gcd(modulus,scalar,
                                    pow(y,level,modulus)-pow(x,h*level,modulus))
                    product = 1
                    for high_h in range(h,M,N):
                        product *= raw[high_h]
                    assert projected == product
                    if projected > 1:
                        hits[s,h] = projected
        wanted = {(1,7):q**2,(2,23):r**2} if other_h == 23 else {(1,7):q**2*r**2}
        assert hits == wanted
        assert {h:t for h,t in raw.items() if t > 1} == {7:q**2,other_h:r**2}
        assert modular_value(poly,x,y,modulus) == 0
        value = sum(c*x**a*y**b for (a,b),c in poly.items())
        assert value and value % modulus == 0
        print(f"formal CRT h=(7,{other_h}): {hits}, upper splits agree, "
              f"same nonzero value divisible by 163^4*487^{2*other_mult}")


def log_interval(a, terms=144):
    # ln(a) = 2 atanh((a-1)/(a+1)); geometric bound on the positive tail.
    r = Fraction(a-1,a+1)
    acc, power = Fraction(0), r
    for i in range(terms):
        acc += 2*power/(2*i+1)
        power *= r*r
    return acc, acc+2*power/((2*terms+1)*(1-r*r))


def separation_certificate():
    # Each record proves Delta_B <= 2V for all B up to its specified cap.
    records = [
        (25, 265823332237880, 181452653224483, Fraction(6,10**15), 31,22),
        (35, 13071407583168838018, 8922623786922130851, Fraction(1,10**19), 41,28),
    ]
    l3,h3 = log_interval(3)
    l5,h5 = log_interval(5)
    for D,U,V,error,gap_power,height_power in records:
        B = 78*3**D
        lo, hi = U*l3-V*h5, U*h3-V*l5
        assert -error < lo <= hi < error and l3 > 1
        assert V > B and gcd(U,V) == 1 and B*error < Fraction(1,2)
        beta = B.bit_length()
        jet = 64*3**((D-1)//2)
        F = 1+min(66*B,16+34*beta+16*beta*jet)
        assert 2*V < 3**gap_power and F < 3**height_power
        print(f"log certificate: 144 terms; Bmax={B}, "
              f"|U*ln3-V*ln5|<{error}, layer cutoff={D+gap_power+height_power}")
    assert 17*4*4241 < 9*16*2028
    assert 156**2 == 12*2028 and 5**15 < 3**22
    assert 4*24*6828 < 18**2 * 9 * 225


def small_gaps():
    for degree, expected in ((18,(13,3,2)),(54,(47,41,28))):
        best, i, j = max((Fraction(min(3**i,5**j),abs(3**i-5**j)),i,j)
                         for i in range(1,degree+1) for j in range(1,degree+1))
        rounding = ceild(best.numerator, best.denominator)
        assert (rounding,i,j) == expected
        print(f"exact monomial gap B={degree}, maximizing (i,j)=({i},{j}), "
              f"integer bound={rounding}, (66B+1)*gap={rounding*(66*degree+1)}")


def fixed_window_gaps():
    # The closest pair of different colours are neighbours in the merged list.
    for d,expected in ((1,(230,157,1080,18117,18)),(2,(1673,1142,3803,37289,21))):
        B = 78*3**(d+1)
        powers = []
        for base in (3,5):
            n = 1
            for exponent in range(1,B+1):
                n *= base
                powers.append((n,base,exponent))
        powers.sort()
        best_n,best_d = 0,1
        for (x,a,i),(y,b,j) in zip(powers,powers[1:]):
            if a != b and x*best_d > best_n*(y-x):
                best_n,best_d = x,y-x
                pair = (i,j) if a == 3 else (j,i)
        gap = ceild(best_n,best_d)
        beta = B.bit_length()
        n = 1+isqrt(4096*3**d-1)
        F = 1+min(66*B,16+34*beta+16*beta*n)
        k = d+1
        while 3**(k-d-1) < F*gap:
            k += 1
        assert (*pair,gap,F,k) == expected
        print(f"full window d={d}: B={B}, closest pair={pair}, "
              f"Delta_B={gap}, F_d={F}, sufficient k={k}")


def root_counts():
    for D in range(2,8):
        M = 3**D
        for s in range(1,D):
            found = [h for h in range(M)
                     if (h*h+2) % 3**s == 0 and (h*h+2) % 3**(s+1) != 0]
            assert len(found) == 4*(M//3**(s+1))
    print("label counts: M=3^D, D=2..7, every exact 1<=s<D")


def dimension_controls():
    # Check theorem-size equation counts without forming a theorem-size matrix.
    for d in (1,2,3):
        M = 3**(d+1)
        labels = [h for h in range(M) if h%3 and (h*h+2)%M]
        size = sum((156*M-3*v)//2+1 for v in range(52*M+1))
        assert size == 2028*M*M+78*M+1
        examples = [[1]+[0]*(len(labels)-1), [1]*len(labels),
                    [h%5 for h in labels]]
        tallies = []
        for weights in examples:
            scale = sum(t*t for t in weights)
            multiplicities = []
            for t in weights:
                number = 128**2*(M//3)*t*t
                root = isqrt(number//scale)
                multiplicities.append(root+int(root*root*scale < number))
            R = (2*M//3)*sum(m*(m+1)//2 for m in multiplicities)
            assert 17*R < 16*size
            assert max(multiplicities) <= 2*(isqrt(4096*3**d-1)+1)
            tallies.append(R)
        print(f"theorem triangle d={d}: columns={size}, three row counts={tallies}")


def small_layer_bridge():
    # One further rational gap certificate, only for the prefix d=5.
    d = 5
    B = 78*3**(d+1)
    u,v = 140803,96113
    lo3,hi3 = log_interval(3)
    lo5,hi5 = log_interval(5)
    error = Fraction(4,10**6)
    assert -error < u*lo3-v*hi5 <= u*hi3-v*lo5 < error
    assert gcd(u,v) == 1 and B < v and B*error < Fraction(1,2)
    beta = B.bit_length()
    jet = 1+isqrt(4096*3**d-1)
    F = 1+min(66*B,16+34*beta+16*beta*jet)
    assert (B,F) == (56862,256049) and 2*v*F < 3**23
    # The recurrence gives one explicit upper bound b_s^2 per depth.
    A,C = 1,0
    partial = [Fraction(0)]
    for s in range(1,25):
        A,C = A-2*C,A+C
        a,c = abs(A),abs(C)
        Z = 37*a+52*c+max(15*a,22*c)+max(30*c,22*a)
        partial.append(partial[-1]+Fraction(4*Z*Z,2025*3**s))
    for cutoff,prefix,upper in ((19,0,243),(21,2,249),(24,5,249)):
        bound = partial[cutoff]-partial[prefix]+(Fraction(25,4) if prefix else 0)
        assert bound < upper
        print(f"early layer: depths <= {cutoff}, joint prefix={prefix}, "
              f"squared norm <= {bound} < {upper}")


def attachment_hashes(fibre_path):
    from hashlib import sha256
    from pathlib import Path

    folder = Path(fibre_path).parent
    hashes = {
        'prompt(20261208-002001).txt':'cf7249a763468aa480b0325a0f6bb5730dd6421f4ad87642969cb5df237814d0',
        '01_PROBLEM_DOSSIER(20261208-002001).md':'d090ae70686b87d27ac9743966231dbce73dea2e06608d4f1e37f216e4933660',
        'A(20261208-002002).md':'2ef4e864380a3039342a73c1327f6fc4c08488412b6a52c805cfba70634db3b9',
        'fibrekit(20261208-002002).py':'ba5c91c8971d28ef3ff61d6d151133a4f4c2791ae86955a75363bb2b38c7e674',
        'W4-R04-S2_D-ARITH(1).md':'f2306986ae29a45b34ac79c440a33b1d1aa72fc4865461d2028b5381b459b3f6',
        'W4-R05-S2-D-ARITH(1).md':'87a138555799f9054cf23f45f05fe2ffc436d39c19997ef220c37fd703386740',
        'W4-R05-S2-RESULT-CARD(1).txt':'52312c8f3899efb8ebb98b252ac3e2f5dc5f84f9d8e1f0126c6b84a612467c51',
    }
    count = 0
    for name,wanted in hashes.items():
        path = folder / name
        if path.is_file():
            assert sha256(path.read_bytes()).hexdigest() == wanted
            count += 1
    print(f"attachment hashes checked by original filename: {count}")


if __name__ == "__main__":
    if len(sys.argv)>2:
        raise SystemExit("Usage: python3 W4-R06-S1-verify.py [fibrekit.py]")
    reference = run_path(sys.argv[1]) if len(sys.argv)==2 else None
    root_counts()
    separation_certificate()
    small_gaps()
    fixed_window_gaps()
    dimension_controls()
    small_layer_bridge()
    full = [(h,1 if (h*h+2)%9 else 2) for h in range(27)
            if h%3 and (h*h+2)%27]
    examples = [
        (9, [(1,2),(2,2),(7,2),(8,2)], 9, (72,73,8241,12)),
        (27, [(7,2),(16,2),(25,2),(23,3)], 18, (270,89,249874956,15)),
        (27, full, 22, (432,433,35521197436737553,24)),
    ]
    for M,orders,B,expected in examples:
        poly,rank = witness(M,orders,B)
        count = check_jets(poly,M,orders)
        size = sum(abs(c) for c in poly.values())
        assert (rank,len(poly),size,count) == expected
        print(f"M={M}: pivots={rank}, {len(poly)} monomials, "
              f"l1={size}, {count} independently checked jets")
        if M == 27 and len(orders) == 4:
            controls(poly,reference)
            formal_prime_powers(poly,orders)
            crt_control(poly)
        if orders == full:
            native_layer(poly)
    # Check the input identities too, when the full attachment set is present.
    if len(sys.argv) == 2:
        attachment_hashes(sys.argv[1])
    print("PASS")
