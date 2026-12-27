"""Tiny exact controls for W4-R06-S4. Python 3.9+. An optional argument
is the path to the supplied fibrekit.py. Run without -O (assertions on).
"""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import gcd, isqrt, lcm, prod
from runpy import run_path
import sys

P = 17982707297185911173328698426234220871
Q = 23792163643711
W1 = (29, 134, 209, 314)
W2 = (29, 104, 209, 239)
Z1 = 5291672781685909325859454413420812982
Z2 = 17214426203399959042620439502391134065
HEAD = (7, 11, 19, 31, 43, 71, 127, 211, 379, 631, 883)
LITERAL_TABLE = (5, 9, 5, 9, 21, 60, 89, 97, 105, 369, 729)
UNITS = tuple(t for t in range(315) if gcd(t, 315) == 1)

# Each row contains a witness and the full factor list of n-1, with multiplicity.
CERT = {
    23311: (3, (2, 3, 3, 5, 7, 37)),
    34651: (2, (2, 3, 3, 5, 5, 7, 11)),
    169831: (7, (2, 3, 3, 3, 5, 17, 37)),
    178093: (2, (2, 2, 3, 3, 3, 17, 97)),
    30516557898331: (7, (2, 3, 3, 5, 7, 37, 7351, 178093)),
    35951: (11, (2, 5, 5, 719)),
    327673: (5, (2, 2, 2, 3, 3, 3, 37, 41)),
    609471781: (2, (2, 2, 3, 5, 31, 327673)),
    6529763711: (7, (2, 5, 23, 43, 283, 2333)),
    52238109689: (3, (2, 2, 2, 6529763711)),
    237693994591: (3, (2, 3, 5, 13, 609471781)),
    Q: (3, (2, 3, 3, 5, 7, 11, 29, 37, 89, 35951)),
    419648690089638199: (3, (2, 3, 3, 7, 103, 619, 52238109689)),
    P: (19, (2, 3, 3, 3, 5, 7, 17, 31, 181, 237693994591, 419648690089638199)),
}


@lru_cache(None)
def certify(n):
    if n not in CERT:
        assert 2 <= n < 10000 and all(n % k for k in range(2, isqrt(n) + 1))
        return
    a, factors = CERT[n]
    assert prod(factors) == n - 1 and pow(a, n - 1, n) == 1
    for q in set(factors):
        certify(q)
        assert gcd(pow(a, (n - 1) // q, n) - 1, n) == 1


def exact_order(x, h, p):
    """p in CERT has already been certified. h is a proposed divisor of p-1."""
    assert (p - 1) % h == 0
    return (pow(x, h, p) == 1 and all(pow(x, h // q, p) != 1
            for q in set(CERT[p][1]) if h % q == 0))


def residue(z, v, p, h):
    x = (pow(25, v, p) - z) % p
    m = h // gcd(h, 315)
    return x, pow(x, m, p), pow(729, v*m, p)


def check_pairing():
    certify(P)
    h = 999039294288106176296038801457456715
    assert P % 4 == 3 and pow(3, (P-1)//2, P) == P-1
    assert exact_order(729, h, P) and exact_order(25, 315, P)
    assert gcd(h, 315) == 105
    for W, i, k, exponent, z in (
        (W1, 3, 0, 75 + 315*44240347796, Z1),
        (W2, 0, 2, -75 + 315*21563890700, Z2),
    ):
        u = pow(729, exponent, P)
        si, sk = pow(25, W[i], P), pow(25, W[k], P)
        assert u != 1 and (sk + (sk-si)*pow(u-1, -1, P)) % P == z

    allowed = sorted(set(W1) | set(W2))
    shared = (17, 31, 181)
    expected_digits = {
        Z1: ((10,25,2), (5,27,5), (4,26,119), (15,10,23)),
        Z2: ((3,2,82), (13,23,103), (3,12,146), (8,23,146)),
    }
    for z, W in ((Z1, W1), (Z2, W2)):
        hits = set()
        digits = {}
        for v in allowed:
            x, lhs, rhs = residue(z, v, P, h)
            if exact_order(x, h, P) and lhs == rhs:
                hits.add(v)
                row = []
                for q in shared:
                    root = pow(729, h//q, P)
                    target = pow(x, h//q, P)
                    choices = [k for k in range(q) if pow(root, k, P) == target]
                    assert len(choices) == 1
                    row.append(choices[0])
                digits[v] = tuple(row)
        assert hits == set(W)
        assert tuple(digits[v] for v in W) == expected_digits[z]
        print("p* fixed label", z, "W1/W2 hits", sorted(hits & set(W1)),
              sorted(hits & set(W2)), "digits in own W", [digits[v] for v in W])
    _, lhs, rhs = residue(Z2, 134, P, h)
    assert (lhs, rhs) == (8300805014751122383138648400291644122,
                          3552713678800500929355621337890625)
    extra = (*shared, 237693994591, 419648690089638199)
    assert h == 105 * prod(extra) and gcd(315, prod(extra)) == 1
    width = prod(q-1 for q in extra)
    assert Fraction(4, len(UNITS)*width) == Fraction(1, 310256096686895267500339862569728000)
    print("crossed v=134", lhs, rhs, "p* unit width", width)


def native(p, c, t, s=1):
    # (p-1)/2 is odd and is a multiple of both native orders.
    H = (p - 1)//2
    half = (H + 1)//2
    u = (3*t - c[0]*half) % H
    v = (s*t - c[1]*half) % H
    return (3**c[0]*pow(9, u, p) + 5**c[1]*pow(25, v, p)) % p


def check_head_and_coupling(ref):
    for p in (*HEAD, 23, 271, 547, 1051, 1171):
        certify(p)
    assert len(UNITS) == 144
    for s, expected in ((1, {0:54, 1:90}), (2, {1:79, 2:56, 3:9})):
        freq = Counter()
        for t in UNITS:
            n = sum(native(p, (0,0), t, s) == z for p, z in zip(HEAD, LITERAL_TABLE))
            freq[n] += 1
        assert dict(freq) == expected
        if ref:
            counts = Counter()
            events = [(set(ref['fibre'](p, (0,0), z)), *ref['periods'](p))
                      for p, z in zip(HEAD, LITERAL_TABLE)]
            for t in UNITS:
                counts[sum(((3*t) % a, (s*t) % b) in f for f, a, b in events)] += 1
            assert counts == freq
        print("s, hit multiplicities", s, sorted(freq.items()))
    assert all(native(p, (0,0), 2) != z for p, z in zip(HEAD, LITERAL_TABLE))
    z_head = (3,7,13,27,35,44,95,200,32,385,680)
    W = [t for t in UNITS if all(native(p, (0,0), t) != z for p, z in zip(HEAD, z_head))]
    assert W == [58,268]
    # All 15 lifts in each specified phase; no other head dictionaries.
    lift_counts = []
    for v, labels in zip(W, ({87,184,190}, {117,133,211})):
        pairs = [(native(271,(0,0),t), native(1051,(0,0),t))
                 for t in range(v,4725,315) if gcd(t,4725) == 1]
        assert len(pairs) == len(set(pairs)) == 15
        assert {a for a,b in pairs} == labels
        assert {b for a,b in pairs} == {114,163,492,599,867}
        lift_counts.append(sum(a != 184 and b != 114 for a,b in pairs))
    assert lift_counts == [8,12]
    print("two phases, fixed tail labels (184,114)", W, lift_counts)

    for v, expected in ((62,((10,), (2,), (1,))), (197,((), (), (1,))),
                        (272,((10,), (2,), (2,)))):
        rows = tuple(tuple(t % 13 for t in range(v, 4095, 315) if gcd(t,4095) == 1
                           and native(p,(1,1),t) == z)
                     for p,z in ((547,407), (547,395), (1171,818)))
        assert rows == expected
        print("v, forbidden mod 13 for 407/395/818", v, rows)
    for p in (547,1171):
        assert pow(729,4095,p) == pow(25,4095,p) == 1
    for p in (271,1051):
        assert pow(729,4725,p) == pow(25,4725,p) == 1
    for p in HEAD:
        assert pow(729,315,p) == pow(25,315,p) == 1

    assert all(native(p,(0,0),0,2) == 2 != z for p,z in zip(HEAD,LITERAL_TABLE))
    assert native(7,(1,0),1) == native(7,(0,0),2) == 3
    # Residues used in the by-hand proof of 54/0. Each local period divides 315.
    periods = (3,5,9,15,21,35,21,35,63,105,63)
    expect1 = ((1,),(),(),(8,),(),(),(),(),(),(),())
    expect2 = ((2,),(4,),(1,),(13,),(1,19),(2,6),(4,),(27,),(31,),(16,104),(52,))
    for s, expected in ((1,expect1),(2,expect2)):
        for p,z,h,rows in zip(HEAD,LITERAL_TABLE,periods,expected):
            assert 315%h == 0 and pow(729,h,p) == pow(25,s*h,p) == 1
            assert tuple(t for t in range(h) if gcd(t,h) == 1
                         and native(p,(0,0),t,s) == z) == rows
    assert gcd(11,315) == 1 and native(23,(0,1),11) == 0
    if ref:
        assert set(ref['fibre'](7,(0,1),0)) == {(0,1),(1,0),(2,2)}
        fibre = ref['fibre'](19,(0,0),2)
        assert len(fibre) == 5 and len({(a%3,b%3) for a,b in fibre}) == 4
        assert sum(a%3 == b%3 == 2 for a,b in fibre) == 2




def check_three_prime_tables():
    # The only period-sized tests below have moduli 21, 273, 585.
    def phase_digits(p, z, low):
        period = 13*low
        assert pow(729,period,p) == pow(25,period,p) == 1
        rows = {}
        for t in range(period):
            if gcd(t,period) == 1 and native(p,(1,1),t) == z:
                rows.setdefault(t%low,set()).add(t%13)
        return rows

    assert pow(729,21,43) == pow(25,21,43) == 1
    assert [t for t in range(21) if gcd(t,21) == 1 and native(43,(1,1),t) == 16] == [2]
    before, after = phase_digits(547,407,21), phase_digits(547,395,21)
    other = phase_digits(1171,818,45)
    assert before == {20:{10}} and after == {2:{11},20:{2}}
    assert other == {2:{2},17:{1},26:{9}}
    W = [v for v in UNITS if v%21 != 2]
    counts = []
    for row in (before, after):
        blocked = [row.get(v%21,set()) | other.get(v%45,set()) for v in W]
        counts.append(sum(12-len(digits) for digits in blocked))
    assert len(W) == 132 and counts == [1557,1558]
    assert native(547,(1,1),209) == 26 and phase_digits(547,26,21) == {20:{1}}
    for z, expected_count in ((407,1698),(26,1699)):
        event = phase_digits(547,z,21)
        assert set(event) == {20}
        assert sum(12-len(event.get(v%21,set()) | other.get(v%45,set()))
                   for v in UNITS) == expected_count
    assert (native(547,(1,1),3212),native(1171,(1,1),3212)) == (26,818)
    assert gcd(3212,4095) == 1 and 3212%315 == 62
    print("two-prime tables: identical masks on all 144 phases, survivors 1698/1699")
    assert [v for v in W if after.get(v%21,set()) & other.get(v%45,set())] == [272]
    assert not any(before.get(v%21,set()) & other.get(v%45,set()) for v in W)
    for p in (43,547,1171):
        assert pow(9,4095,p) == pow(25,4095,p) == 1
    for t, values in ((587,(34,395,818)), (2792,(34,407,530))):
        assert gcd(t,4095) == 1 and t%315 == 272
        assert tuple(native(p,(1,1),t) for p in (43,547,1171)) == values
    print("three-prime fixed tables: identical masks on W, true survivors", counts, "out of 1728")

    # A small nonunit hit that passes the phase-power equation at v=1.
    p, h, v = 547, 273, 1
    assert pow(25,h,p) == 1 and all(pow(25,h//q,p) != 1 for q in (3,7,13))
    assert pow(729,7,p) == 1
    x = pow(25,1261,p)
    assert (729+x)%p == 143 and gcd(1261,h) == 13
    assert pow(x,13,p) == pow(25,13,p) == 13 and pow(x,21,p) == 1
    print("z=143 passes phase power test but fails exact order in the v=1 fibre")


def check_named_neighbours():
    # Fixed R05 labels only. Project to one small coordinate. No trial label at Q.
    def digit(p, g, h, q, z, v):
        certify(p)
        assert exact_order(g,h,p) and pow(3,(p-1)//2,p) == p-1
        if g == 729:
            assert pow(25,315,p) == 1
            x = (pow(25,v,p)-z) % p
        else:
            assert g == 25 and pow(729,315,p) == 1
            x = (z+pow(729,v,p)) % p
        m = h//gcd(h,315)
        if not exact_order(x,h,p) or pow(x,m,p) != pow(g,v*m,p):
            return None
        root, target = pow(g,h//q,p), pow(x,h//q,p)
        digits = [k for k in range(q) if pow(root,k,p) == target]
        assert len(digits) == 1
        return digits[0]

    spare = (5262956928906,14232603128720,5572342457803,21146140123425,11616137225360)
    for W, rigid, expected in (
        (W1,57695,({31,34},{3},{17,31},{3})),
        (W2,103646,({33,34},{26},{17,33},{26})),
    ):
        for v, excluded in zip(W,expected):
            d1 = digit(23311,729,3885,37,7860,v)
            d2 = digit(169831,729,3145,37,rigid,v)
            assert {d1,d2} - {None} == excluded
            d11 = [digit(34651,729,231,11,z,v) for z in (3015,29373)]
            assert d11 == ([7,3] if v == 29 else [None,None])
            d37 = [digit(30516557898331,25,5086092983055,37,z,v) for z in spare]
            assert len(set(d37)) == 5 and None not in d37 and set(d37).isdisjoint(excluded)
            print("named-neighbour digits", v, sorted(excluded), d11, d37)



def check_scalar_bounds():
    # R05 section 4 widths as inputs: arithmetic only, no supply recomputation.
    widths = (3,12,5,12,40,180,18,30,36,110,10,576,
              4176,3780,7920,16128,15720,112302,13418496,35742720,
              31889088000,45312268920,47123143200,8618224907969312986120551738048000)
    lost = sum(Fraction(1,d) for d in widths)
    assert lost == Fraction(758305492870998758032312917439831377471036420576100459389607,
                            790878501539130082495858840378111427002868701523789334528000)
    assert lost < Fraction(24,25)
    # The recorded digit supports of the nine indicated groups are disjoint.
    subtotal = prod((Fraction(2,3),Fraction(87,110),Fraction(5,6),Fraction(39,40),
                     Fraction(179,180),Fraction(17,18),Fraction(29,30),
                     Fraction(35,36),Fraction(9,10)))
    bad = Fraction(1,576) + Fraction(3,3780) + Fraction(9,15720)
    assert subtotal-bad == Fraction(211607818061,627492096000) > Fraction(1,3)
    print("R05 width inputs: sum < 24/25; grouped lower bound", subtotal-bad)


def check_reported_witness_failures():
    certify(Q)
    h = 3965360607285
    assert Q % 4 == 3 and pow(3,(Q-1)//2,Q) == Q-1
    assert exact_order(729,h,Q) and exact_order(25,63,Q) and gcd(h,315) == 105
    a, b = 5078738100479, 15293510983186
    for W, rhs in ((W1,(a,a,b,b)),(W2,(a,b,b,a))):
        assert tuple(pow(729,v*(h//105),Q) for v in W) == rhs
    for z,v,value,full_order in (
        (14405396970711,314,18111020248886,False),
        (13696847985780,104,10571925830787,True),
    ):
        x,lhs,rhs = residue(z,v,Q,h)
        assert lhs == value and rhs == 15293510983186 and lhs != rhs
        assert exact_order(x,h,Q) == full_order
        print("Q, submitted label only", z, v, lhs, rhs, full_order)
    gap = Fraction(3040670561242175462782916562476156324066888234090269617941,
                   29059963747279786446688867147789306260887905480301103385977815040000000)
    assert Fraction(1046343,10**19) < gap < Fraction(1046344,10**19)
    print("reported rational gap strictly between 1.046343e-13 and 1.046344e-13")


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Run without -O; this verifier uses assertions.")
    if len(sys.argv) > 2:
        raise SystemExit("Pass at most the path to the supplied fibrekit.py.")
    reference = run_path(sys.argv[1]) if len(sys.argv) == 2 else None
    check_pairing()
    check_head_and_coupling(reference)
    check_three_prime_tables()
    check_named_neighbours()
    check_scalar_bounds()
    check_reported_witness_failures()
    print("PASS", "with supplied fibrekit" if reference else "standalone")
