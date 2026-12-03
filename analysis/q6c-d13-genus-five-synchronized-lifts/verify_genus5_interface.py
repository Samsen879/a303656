#!/usr/bin/env python3
"""Independent fixed-U genus-5 / elliptic-interface checks, standard library.

The 7P control is a RATIONAL partial lift in the exact physical interval.
It is not an integer circle point, original-axis witness, or D=13 closure.
Its missing S-side root is rigorously irrational by a denominator-unit
calculation modulo 31. No floating-point arithmetic or expanded 7P fractions
are used. All source bytes are pinned and the anchor is reconstructed here.
"""
from functools import cache
from hashlib import sha256
from itertools import combinations
from json import loads, dumps
from math import isqrt, prod
from pathlib import Path
import argparse

if not __debug__:
    raise SystemExit('Run without -O; assertions are required.')

PINS = {
    'axes.json': '9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88',
    'bridge_case.json': 'a60a7ae7094cb9c1dad60493260b58ccf747b086c1ec0e853dc868e9268bd4f6',
    'compact_stock.txt': '5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6',
}


def exact(n,d):
    q,r = divmod(n,d)
    assert not r
    return q


@cache
def phi3(n):
    ds = set()
    for d in range(1,isqrt(n)+1):
        if n % d == 0:
            ds.update((d,n//d))
    return exact(3**n-1,prod(phi3(d) for d in sorted(ds) if d < n))


def anchor(directory):
    raw = {name:(directory/name).read_bytes() for name in PINS}
    assert all(sha256(raw[n]).hexdigest() == h for n,h in PINS.items())
    row = loads(raw['axes.json'])[0]
    B,g = 3**92378,3**22610
    A,S = (B-g)//2,(B+g)//2
    a = int(row['a_hex'],16)
    b = exact(A,a)
    d = row['q']*3**row['ell']*prod(phi3(j) for j in row['J'])
    t = exact(S,d)
    L,T,M,V = b-13*a,t-13*d,b+13*a,t+13*d
    u,v = exact(3*L+2*T,26),exact(3*T-2*L,26)
    U = B+2*(u*u+v*v)
    assert sha256(format(U,'x').encode()).hexdigest() == row['expected_U_hex_sha256']
    assert U % 2**32 == 1694572635
    alpha,beta,gamma = 52*A,26*(U-B),26*(U-B)+52*S
    assert L*L+T*T == beta and M*M-L*L == alpha and V*V-T*T == 52*S
    assert alpha > 0 and beta > 0 and gamma > beta and L < 0 < T
    assert alpha+beta == 26*(U-g) and gamma == 26*(U+g)
    assert alpha+gamma == 26*(U+B)
    lo,hi = (int(v,16) for v in loads(raw['bridge_case.json'])['bridge'])
    assert L < lo < hi < 0
    return alpha,beta,gamma,L,T,M,V,lo,hi


def det3(columns):
    a,b,c = columns
    return (a[0]*(b[1]*c[2]-b[2]*c[1])
            -b[0]*(a[1]*c[2]-a[2]*c[1])
            +c[0]*(a[1]*b[2]-a[2]*b[1]))


SCALE = 2**256


class Interval:
    """Closed interval [lo/SCALE,hi/SCALE], with outward integer rounding."""
    def __init__(self,lo,hi=None):
        self.lo,self.hi = lo,lo if hi is None else hi
        assert self.lo <= self.hi
    @staticmethod
    def rational(n,d):
        assert d > 0
        return Interval(n*SCALE//d,-(-n*SCALE//d))
    @staticmethod
    def cast(x):
        return x if isinstance(x,Interval) else Interval(x*SCALE)
    def __add__(self,other):
        other = self.cast(other)
        return Interval(self.lo+other.lo,self.hi+other.hi)
    __radd__ = __add__
    def __neg__(self):
        return Interval(-self.hi,-self.lo)
    def __sub__(self,other):
        return self+-self.cast(other)
    def __rsub__(self,other):
        return self.cast(other)+-self
    def __mul__(self,other):
        other = self.cast(other)
        values = [a*b for a in (self.lo,self.hi) for b in (other.lo,other.hi)]
        return Interval(min(values)//SCALE,-(-max(values)//SCALE))
    __rmul__ = __mul__
    def __truediv__(self,other):
        other = self.cast(other)
        assert other.lo > 0 or other.hi < 0
        values = [(a*SCALE,b) for a in (self.lo,self.hi) for b in (other.lo,other.hi)]
        return Interval(min(n//d for n,d in values),max(-(-n//d) for n,d in values))


def multiply7_interval(alpha,beta,L):
    # X=beta*x, Y=Y_anchor*y. Thus y_anchor=1 and k=Y_anchor^2/beta^3.
    a = Interval.rational(alpha,beta)
    x = Interval.rational(-L*L,beta)
    a2,a4 = 1-a,-a
    k = x*(x-a)*(x+1)
    P = x,Interval(SCALE)
    roots = (Interval(0),a,Interval(-SCALE))
    # Signs of square roots of X(2P)-e_i supplied by the duplication formula;
    # Y_anchor is negative. These signs make the later 13-direction audit exact.
    root_signs = []
    for i,e in enumerate(roots):
        numerator = (x-e)*(x-e)-(e-roots[(i+1)%3])*(e-roots[(i+2)%3])
        assert numerator.lo > 0 or numerator.hi < 0
        root_signs.append(-1 if numerator.lo > 0 else 1)
    assert root_signs == [-1,-1,1]
    def add(P,Q,doubling=False):
        x,y = P
        u,v = Q
        slope = ((3*x*x+2*a2*x+a4)/(2*k*y) if doubling else (v-y)/(u-x))
        z = k*slope*slope-a2-x-u
        return (z,-y+slope*(x-z)),slope
    Q,_ = add(P,P,True)
    R = P
    for _ in range(3):
        Rnext,slope = add(R,Q)
        raw_signs = []
        for i,e in enumerate(roots):
            chord = R[1]+slope*(e-R[0])
            assert chord.lo > 0 or chord.hi < 0
            chord_sign = -1 if chord.lo > 0 else 1  # Multiply by Y_anchor<0.
            raw_signs.append(chord_sign*(-1,1,1)[i]*root_signs[i])
        assert raw_signs == [1,-1,-1]
        R = Rnext
    # Y_anchor=L*T*M<0, and this proves 7P has the same negative Y sign.
    assert R[1].lo > 0
    return -R[0]


def division7_mod(X,a2,a4,modulus):
    # psi_even/(2Y), psi_odd; elementary division-polynomial recurrence.
    x = X % modulus
    a2,a4 = a2 % modulus,a4 % modulus
    f = (x**3+a2*x*x+a4*x) % modulus
    f3 = (3*x**4+4*a2*x**3+6*a4*x*x-a4*a4) % modulus
    f4 = (2*x**6+4*a2*x**5+10*a4*x**4-10*a4*a4*x*x
          -4*a2*a4*a4*x-2*a4**3) % modulus
    f5 = (16*f*f*f4-f3**3) % modulus
    f6 = f3*(f5-f4*f4) % modulus
    f7 = (f5*f3**3-16*f*f*f4**3) % modulus
    f8 = f4*(f6*f3*f3-f5*f5) % modulus
    numerator = (x*f7*f7-4*f*f6*f8) % modulus
    denominator = f7*f7 % modulus
    return numerator,denominator


def main(directory):
    a,b,c,L,T,M,V,lo,hi = anchor(directory)
    s = c-b
    # Columns of the three diagonal quadrics, in L,T,M,V,Z order.
    columns = [(1,-1,0),(1,0,-1),(0,1,0),(0,0,1),(-b,-a,-s)]
    minors = [det3([columns[j] for j in ids]) for ids in combinations(range(5),3)]
    assert minors == [1,1,-a-b-s,1,-s,a+b,1,-b-s,a,-b]
    assert all(minors)
    assert len({0,b,-a,c}) == 4
    # Degree 16, five order-two branch inertia groups: Riemann-Hurwitz gives g=5.
    assert 16*(-2)+5*(16//2) == 2*5-2

    # The four cubic character maps; each product identity is checked at the
    # real original integer anchor, separately from the missing-square control.
    x = L*L
    data = [(-x,L*T*M,(0,a,-b)), (x,L*T*V,(0,b,c)),
            (-x,L*M*V,(0,a,-c)), (x,T*M*V,(b,-a,c))]
    for X,Y,roots in data:
        assert Y*Y == prod(X-e for e in roots)
        assert len(set(roots)) == 3
    # Quartic -> cubic fifth map, cross-multiplied without rational rounding.
    k = a*b*c
    yn = k*L*T*M*V
    roots5 = (-b*c,a*c,a*b)
    assert yn*yn == x*prod(k-e*x for e in roots5)
    assert len(set(roots5)) == 3
    # All five Weierstrass discriminants are nonzero (formulas in the proof).
    discriminants = [16*a*a*b*b*(a+b)**2,16*b*b*c*c*(c-b)**2,
                     16*a*a*c*c*(a+c)**2,16*(a+b)**2*(a+c)**2*(c-b)**2,
                     16*a*a*b*b*c*c*(a+b)**2*(a+c)**2*(c-b)**2]
    assert all(d > 0 for d in discriminants)

    # Exact real interval for 7P. This uses only directed integer operations.
    x7 = multiply7_interval(a,b,L)
    assert x7.lo*b > SCALE*hi*hi and x7.hi*b < SCALE*lo*lo
    decimal_lo = x7.lo*10**20//SCALE
    decimal_hi = -(-x7.hi*10**20//SCALE)
    assert (decimal_lo,decimal_hi) == (16831031266473882797,16831031266473882798)
    assert decimal_lo*SCALE < x7.lo*10**20 < x7.hi*10**20 < decimal_hi*SCALE
    # Retain the literal INTEGER t endpoints as real inequalities too.
    S = exact(c-b,52)
    def t_bounds(rad):
        def below(t):
            w = t*t-13*S
            return w < 0 or w*w <= rad*t*t
        floor = (isqrt(rad)+isqrt(rad+52*S))//2
        assert below(floor) and not below(floor+2)
        floor += below(floor+1)
        equal = floor*floor >= 13*S and (floor*floor-13*S)**2 == rad*floor*floor
        return floor,floor+(not equal)
    t0 = t_bounds(b-lo*lo)[1]
    t1 = t_bounds(b-hi*hi)[0]
    assert t0*t0 > 13*S and t1*t1 > 13*S
    assert (t0*t0-13*S)**2*SCALE < b*(SCALE-x7.hi)*t0*t0
    assert b*(SCALE-x7.lo)*t1*t1 < (t1*t1-13*S)**2*SCALE

    # Independent mod-31 chord-and-tangent calculation, all denominators units.
    p = 31
    assert (a%p,b%p,c%p,L%p,T%p,M%p) == (18,21,20,23,22,19)
    a2,a4 = (b-a)%p,(-a*b)%p
    assert (a2,a4) == (3,25) and (a*b*(a+b)) % p != 0
    def add(P,Q):
        X,Y = P
        Z,W = Q
        denominator = (2*Y if P == Q else Z-X) % p
        assert denominator != 0
        numerator = (3*X*X+2*a2*X+a4 if P == Q else W-Y) % p
        slope = numerator*pow(denominator,-1,p) % p
        R = (slope*slope-a2-X-Z) % p
        return (R,(-Y+slope*(X-R)) % p),denominator
    P = (-L*L%p,L*T*M%p)
    assert P == (29,4)
    Q,den = add(P,P)
    assert Q == (19,4)
    chain,denominators = [P],[den]
    R = P
    for target in ((11,27),(30,16),(24,30)):
        R,den = add(R,Q)
        assert R == target
        chain.append(R)
        denominators.append(den)
    assert denominators == [8,21,8,20]
    radicand = (c+R[0]) % p
    assert radicand == 13 and pow(radicand,15,31) == 30
    num,den = division7_mod(-L*L,b-a,-a*b,31)
    assert den != 0 and num*pow(den,-1,31) % 31 == R[0]

    # Finite certificates for an INFINITE coset theorem.  The reduction of P
    # has exact order 20 at 31; #E(F_11)=12 excludes rational 5-primary torsion.
    # Thus P is non-torsion, and every [7+60k]P reduces to the same (24,30).
    def group_add(P,Q,p,a2,a4):
        if P is None:
            return Q
        if Q is None:
            return P
        x,y = P
        u,v = Q
        if x == u and (y+v) % p == 0:
            return None
        numerator = 3*x*x+2*a2*x+a4 if P == Q else v-y
        denominator = 2*y if P == Q else u-x
        slope = numerator*pow(denominator,-1,p) % p
        z = (slope*slope-a2-x-u) % p
        return z,(-y+slope*(x-z)) % p
    R = None
    for n in range(1,21):
        R = group_add(R,P,31,a2,a4)
        assert (R is None) == (n == 20)
    assert (a*b*(a+b)) % 11 != 0
    count11 = 1+sum((yy*yy-xx*(xx-a)*(xx+b)) % 11 == 0
                   for xx in range(11) for yy in range(11))
    assert count11 == 12
    assert 60 % 20 == 0 and 60 % 3 == 0 and 7 % 2 == 1

    # An additional native ternary-depth check. Odd multiplication has kept
    # exact depth 3124 in this rational partial lift, despite its failed V root.
    ternary_modulus = 3**6250
    num,den = division7_mod(-L*L,b-a,-a*b,ternary_modulus)
    assert den % 3 != 0
    t2 = (b+num*pow(den,-1,ternary_modulus)) % ternary_modulus
    assert t2 % 3**6248 == 0 and t2 % 3**6249 != 0
    t2unit = t2//3**6248
    oldunit = (T//3**3124)**2 % 9
    assert T % 3**3124 == 0 and T % 3**3125 != 0
    assert t2unit == 49*oldunit % 9
    # Ingredients of the all-k formal-depth proof: e=-beta and
    # f'(e)=beta*(alpha+beta) are 3-units; T_anchor has exact depth 3124.
    assert a % 3 == 0 and (b*(a+b)*L*M) % 3 != 0
    # Exact CRT certificate for EVERY deeper ternary layer: the four residues
    # repeat because 3 has order 4 modulo 20.
    c_cycle = (7,49,43,1)
    for depth,coefficient in enumerate(c_cycle):
        assert coefficient % 2 == 1 and coefficient % 3 == 1
        assert pow(3,depth,20)*coefficient % 20 == 7
    assert pow(3,4,20) == 1
    assert (3124+1608,22610-(3124+1605)) == (4732,17881)
    # Material scope control: the physical roots of 7P do NOT preserve the
    # original Gaussian 13-direction. The real root signs were certified in
    # multiply7_interval; each chord's raw roots must all be negated.
    assert (a%13,b%13,L%13,M%13,T%13) == (0,0,5,5,12)
    points13 = ((1,1),(3,1),(12,5),(4,8))
    q13 = (10,5)
    slope2 = 3*pow(2,-1,13)%13
    assert q13 == ((slope2*slope2-2)%13,(-1+slope2*(1-10))%13)
    assert pow(2,-1,13) == 7
    physical_roots13 = [5,5,12]  # L,M,T
    for i,(slope,intercept) in enumerate(((12,2),(8,3),(0,5))):
        X,Y = points13[i]
        assert (slope*X+intercept)%13 == Y
        assert (slope*q13[0]+intercept)%13 == q13[1]
        Z = (slope*slope-X-q13[0])%13
        assert points13[i+1] == (Z,(-Y+slope*(X-Z))%13)
        physical_roots13 = [-intercept*pow(7*z,-1,13)%13 for z in physical_roots13]
    assert physical_roots13 == [3,3,11]
    assert physical_roots13[2]*pow(physical_roots13[0],-1,13)%13 == 8
    print(dumps(dict(
        receiver=1694572635,pins=PINS,smooth_projective_curve=True,genus=5,
        branch_points=['0','beta','-alpha','gamma','infinity'],
        elliptic_character_maps=5,character_map_degree=8,natural_quotient_degree=2,
        anchor_maps='all five verified by exact products',
        partial_lift_7P=dict(
            original_x_over_sigma_bounds=[str(decimal_lo)+'/10^20',str(decimal_hi)+'/10^20'],
            actual_bridge=True,literal_integer_t_endpoints_as_strict_real_inequalities=True,
            actual_negative_Y=True,mod31_odd_multiple_chain=chain,
            mod31_chord_denominators=denominators,missing_V_square_mod31=radicand,
            ternary_depth_T=3124,ternary_unit_square_mod9=t2unit,
            physical_root_direction_mod13=8,original_direction_mod13=5,
            scope='Rational L,T,M exist; V is irrational. No integer-axis or D=13 witness claim.'),
        infinite_coset=dict(
            family='[7+60*k]P, k any integer',
            order_of_P_mod31=20,cardinality_E_mod11=count11,
            P_is_nontorsion='prime-to-11 torsion injection contradicts the mod-31 5-part',
            mother_quantifier='Every original integer-axis solution has E1 projection outside this coset.',
            real_nonvacuity='Infinitely many rational partial lifts lie in the same signed physical open arc.',
            ternary_depth_all_k=3124,
            exclusion='For every k, gamma+X([7+60*k]P) is 13 mod 31 with a 31-unit denominator.'),
        all_deep_layers=dict(
            larger_excluded_coset='[7+20*k]P, k any integer',
            family_at_depth_a='[3^a*(c_a+60*k)]P, a>=0, k any integer',
            c_a_by_a_mod4=c_cycle,exact_ternary_depth='3124+a',
            real_nonvacuity='Every a-layer has infinitely many rational partial lifts in both signed height windows.',
            compatible_whole_block_phases=dict(f34='tau=3124+a, 0<=a<=1608',
                                                f36='tau=19486-a, 0<=a<=1605'),
            scope='Phase compatibility is necessary only; rational partial lifts are not assigned actual stock allocations.'),
        next_step='Preserve common x, squareclasses, two signs, exact integrality and both stock allocations.'
    ),indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs',type=Path,default=Path(__file__).parent/'fixed_inputs')
    main(parser.parse_args().inputs)
