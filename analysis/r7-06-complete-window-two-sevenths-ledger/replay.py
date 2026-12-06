#!/usr/bin/env python3
"""R7-06 two-sevenths numerical receipt. Standard library, offline."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from contextlib import redirect_stdout
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha1, sha256
from io import StringIO
from itertools import product
import json
from math import isqrt, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
ONSET_RATIO = F(2, 7)
E0 = ONSET_RATIO * 2**77
HEAD = 224201493278458
CAP = 224201500994324
TICKS = 10**18
CSTAR = F(280271, 50000)
TAIL = F(558561, 62500000000000000000000)
SIGMA = F(809680342, 10**12)
R17 = F(282, 425) * (1 + F(1, TICKS))

def ceil(x):
    return -(-x.numerator // x.denominator)

def git_blob(data):
    return sha1(f"blob {len(data)}\0".encode() + data).hexdigest()

@lru_cache(None)
def fibre_mark(tau, mean):
    low = [1 / (1 + t) for t in tau]
    high = [1 - F(4, 5) * t for t in tau]
    mark = low[:]
    left = 17 * mean - sum(mark)
    assert 0 <= left <= sum(high) - sum(low)
    while left:
        movable = [i for i, value in enumerate(mark) if value < high[i]]
        level = min(mark[i] for i in movable)
        same = [i for i in movable if mark[i] == level]
        next_level = min([high[i] for i in same] +
                         [mark[i] for i in movable if mark[i] > level])
        spend = min(left, (next_level - level) * len(same))
        assert spend > 0
        for i in same:
            mark[i] += spend / len(same)
        left -= spend
    assert sum(mark) == 17 * mean
    assert all(lo <= b <= hi for lo, b, hi in zip(low, mark, high))
    return sum((b - mean)**2 for b in mark) / 17

def marks():
    gaussian = Counter((a*a + b*b) % 64 for a, b in product(range(64), repeat=2))
    dyadic = (1, 2, 2, 0, 1, 2, 0, 0)
    fibres = []
    for c, d in product(range(2), range(18)):
        labels = [(3**(c+2*u) + 5**(d+18*v), 3**(c+2*u) % 5)
                  for u, v in product(range(8), repeat=2)]
        marks5 = {3**c % 5, -3**c % 5}
        for r, x in product(range(64), range(5)):
            if not dyadic[(r - 3**c - 5**d) % 8]:
                continue
            mass = [0] * 17
            for label, mark5 in labels:
                mass[label % 17] += gaussian[(r-label) % 64] * (1 + (x == mark5))
            b5 = F(2, 3) if x in marks5 else F(1)
            assert sum(mass) == 64**2 * dyadic[(r - 3**c - 5**d) % 8] * (
                F(3, 2) if x in marks5 else 1)
            tau = tuple(sorted(F(v, sum(mass)) for v in mass))
            assert max(tau) <= F(1, 4)
            fibres.append(((c, d, r % 8), b5, tau))
    patterns = {tau for _, _, tau in fibres}
    mean = max(sum(1/(1+t) for t in tau) / 17 for tau in patterns)
    energy = defaultdict(F)
    sizes = Counter()
    max_fibre = F()
    for history, b5, tau in fibres:
        variance = fibre_mark(tau, mean)
        max_fibre = max(max_fibre, variance)
        energy[history] += b5*b5 * variance / 40
        sizes[history] += 1
    assert (len(fibres), len(patterns), len(energy)) == (7200, 39, 180)
    assert set(sizes.values()) == {40}
    assert mean == F(6504068, 6868085) < F(81, 85)
    assert max(energy.values()) == F(8403213923601097367733347,
                                     10378433925965315746512900000) < SIGMA
    # The averaged signed constant fails as a bound in individual raw fibres.
    assert max_fibre == F(104231618816, 47170591567225) > SIGMA
    gamma = F(119, 135) * (1 - F(128, 153) * (1 - mean*mean - max_fibre))
    assert gamma == F(77733855371917, 96323140763325)
    return mean, gamma

def marked_payments(mean, gamma):
    def payments(F, root, ln, Z, c, u, Gs, WI, Dtest, f, V, high, old_paid):
        assert ((F(3, 5)*c)/(F(3, 5)*c-1))**6 < 1 + F(1, 10**18)
        assert (F(91, 100)*c-3)/(F(621, 1000)*c) > F(35, 24)
        tower = []
        for p in (5, 17):
            j = first_omitted(p, Z)
            b = F(p, (p-1)*Z)
            hilbert = b*b*F(15, 37)*(F(297, 250)*ln(1/b)[1]+F(86, 125))
            moment = F(3, 8) + (j*j+F(j, 2) if p == 5 else 0)
            smooth = F(50, 9)*Gs/Z*(1/c+moment/c**2)
            tower.append((root(hilbert)+root(smooth))**2+26*(1+2*u)/(Z*c))
        signed5 = ((13+root(F(27, 10)))/15 * old_paid +
                   2*f*root(F(2, 75))*root(Dtest)*root(F(2, 5)*WI)/(F(3, 5)*c))
        raw = f*V*(gamma*high + (1-gamma)*sum(tower))
        signed = (mean*signed5 + root(SIGMA*R17)*old_paid +
                  2*f*root(SIGMA*Dtest)*root(F(47, 1700)*WI)/(F(3, 5)*c))
        return raw, signed
    return payments

def first_omitted(p, Z):
    j = 1
    while p**j <= Z:
        j += 1
    return j

def outward_tail(Z):
    scale = 10**30
    low, high = 0, scale
    while low + 1 < high:
        mid = (low + high)//2
        if mid**9 * Z**7 >= scale**9:
            high = mid
        else:
            low = mid
    assert low**9 * Z**7 < scale**9 <= high**9 * Z**7
    return F(ceil(10**24*(F(21, 10)*F(high, scale)+F(11, Z))), 10**24)

def parameter_checks(Z, H3, H5, ln):
    assert Z >= 3**31 and 2**55 <= Z < 2**76
    assert F(999, 1000)**2*Z <= H3**2 <= Z
    assert F(299, 1000)**2*Z <= H5**2 <= F(9, 100)*Z
    L, U = ln(Z)
    assert ln(H3)[0] > 19 and 38 < L < U < 53
    assert F(1, 420*38)+F(1, 2**55) < F(1, 10**4)
    assert F(10001, 10000)+F(51, 50)*(F(1, 2**27)+F(76, 2**36)) < F(1001, 1000)
    c = F(99, 100)*F(693147, 10**6)*E0
    for base, ell in [(3, F(91, 100)), (5, F(621, 1000))]:
        assert ln(base)[1]*(ell*c+4) + ln(4)[1] < c
    depths = tuple(first_omitted(p, Z)-1 for p in (2, 3, 5, 17))
    assert depths == (74, 46, 31, 18)
    assert pow(3, 2, 5) != 1 and pow(3, 4, 25) != 1
    for base in (3, 5):
        assert pow(base, 8, 17) == 16 and pow(base, 16, 17**2) != 1
    assert 4*5**depths[2] > H3 and 16*17**depths[3] > max(H3, H5)
    assert 2 + max(H3.bit_length()-1, H5.bit_length()-1) < depths[0]
    # Independently reconstruct the low actual marked period.
    inert = [p for p in range(7, 35802, 4)
             if all(p % d for d in range(2, isqrt(p)+1))]
    M = 680*216*prod(inert)
    assert len(inert) == 1913 and (2*M).bit_length() == 25820 and M < 2**26000
    assert 256**128 < 2*255**128
    assert max(157201-2**29, 122-2**30, 104175-2**17) < -300
    assert ln(2)[1]*E0/2 < F(9999, 10000)*Z
    # Both actual cuts are separate from the continuous main length.
    X, sigma = F(401, 4), 28
    lo = X-sigma
    hi = 2*X-sigma
    n = int(2*X)-int(X)
    assert hi-lo == X and int(hi)-int(lo) == n == 100 and X/n == F(401, 400)
    return depths

def run_scaler(mean, gamma, Z, j3, j5):
    raw = (HERE/"root_s66_window_replay.py").read_bytes()
    assert sha256(raw).hexdigest() == "f9b484cc86007f5f7274e666ea140799613d942a228035e0e8a9a06805234533"
    assert git_blob(raw) == "395ed55278b15a888423fd8acbbb255abcd24b4b"
    a, test_boundary, _ = raw.decode().partition("assert gate(66")
    assert test_boundary
    changes = [
        ("BASE = 224201585006408", f"BASE = {HEAD}"),
        ("w = F(13,100)", "w = F(2,25)"),
        ("C = F(693147,10**6)*2**s", "C = ONSET_RATIO*F(693147,10**6)*2**s"),
        ("44 < L < U < 52 and Z > 2**64", "38 < L < U < 53 and 2**55 <= Z < 2**76"),
        ("2**(s-13)>4*60001+400", "ONSET_RATIO*2**(s-13)>4*60011+400"),
        ("BH=F(2880,10**18)", "BH=TEST_BH"),
        ("    payment =", "    costs[1],costs[5]=payments(F,root,ln,Z,c,u,Gs,WI,Dtest,f,V,high,costs[5])\n    payment ="),
        ("F(9,10)*c,F(3,5)*c", "F(91,100)*c,F(621,1000)*c"),
        ("root(F(3,2)*(d3+d5))", """root(sum(
            F(n,G)*min(F(140,27)/b+F(20,3)/a**2,
                       F(3,2)*(F(100,27)*H3[i]/a+F(40,9)/a**2+
                                F(5,2)*sum(H5[e][i]/3**e for e in range(4))/b))
            for i,n in enumerate(row)))"""),
        ("root(F(3,4)*PhiI)+root(F(3,2)*WI)/(F(9,10)*c)",
         "root(min(F(3,4)*PhiI,F(7,5)*WI/(F(621,1000)*c)))+root(F(3,2)*WI)/(F(91,100)*c)"),
        ("min(H3,H5)>=10**6 and max(H3,H5)>=10**9", "min(H3,H5)>=10**6"),
        ("    assert slack > 0",
         "    old_slack=slack\n    logq=F(1001,1000)*Z+K\n"
         "    slack=C-F(1025,1024)*logq-2**30*u2\n    assert slack>0 and logq<2**77*l2"),
        ("    return payment", "    return payment,costs,slack,old_slack,cs,t"),
    ]
    for old, new in changes:
        assert a.count(old) == 1, old
        a = a.replace(old, new, 1)
    ns = {"payments": marked_payments(mean, gamma), "ONSET_RATIO": ONSET_RATIO, "TEST_BH": TAIL}
    exec(compile(a,"directed_max_slope","exec"), ns)
    depths = parameter_checks(Z, j3*j3, j5*j5, ns["ln"])
    with redirect_stdout(StringIO()):
        payment, costs, slack, old_slack, cs, t = ns["gate"](77, Z, j3, j5)
    assert cs == CSTAR and t == F(1280, 2522439) and 1/t < 2**20
    assert slack//1 == 126277982939969673160
    assert old_slack//1 == -14808278335395518470364
    return payment, costs, depths, slack//1, old_slack//1

def pareto(public_receipts):
    old = ((2**75, 224201506259076), (2**76, 224201503079521), (2**77, 224201501004809))
    if public_receipts:
        head, frontier = (Path(p).read_bytes() for p in public_receipts)
        assert git_blob(head) == "8cbe203e4801f69faaef138b88f9e76e975fcf4b"
        assert git_blob(frontier) == "9e7e122577b63234663a643d529dbd2f211df5b8"
        assert f"new numerator, budget and spare ticks: {old[-1][1]} 99454298 " in head.decode()
        table = []
        for line in frontier.decode().splitlines():
            pieces = line.split()
            if (len(pieces) == 5 and pieces[0].isdigit()
                    and pieces[2].startswith("#") and pieces[4].startswith("#")):
                exponent, safe, safe_pr, physical, physical_pr = pieces
                table.append((int(exponent), int(safe), safe_pr, int(physical), physical_pr))
        assert len(table) == 42
        assert all(a[0] < b[0] and a[1] > b[1] and a[3] > b[3]
                   for a, b in zip(table, table[1:]))
        for row, (e, cap), pr in zip(table[-3:], old, ("#3291", "#3291", "#3286")):
            assert row == (e, cap, pr, cap, pr)
        assert min(row[1] for row in table if row[0] <= E0) == old[0][1]
        assert min(row[3] for row in table if row[0] <= E0) == old[0][1]
    assert old[0][0] < E0 < old[1][0] < old[2][0]
    def dominates(a, b):
        return a[0] <= b[0] and a[1] <= b[1] and a != b
    new = (E0, CAP)
    assert [dominates(new, row) for row in old] == [False, True, True]
    assert not any(dominates(row, new) for row in old)
    assert (old[0][1]-CAP, old[2][1]-CAP) == (5264752, 10485)

def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--exact", action="store_true", help="print all seven exact outward rationals")
    parser.add_argument("--public-receipts", nargs=2, metavar=("HEAD3286", "FRONTIER3308"))
    args = parser.parse_args()
    if not __debug__:
        raise SystemExit("run without -O")
    mean, gamma = marks()
    Z = (E0/2)//1
    j3, j5 = isqrt(isqrt(Z)), isqrt(isqrt((9*Z)//100))
    assert j3**4 <= Z < (j3+1)**4 and 100*j5**4 <= 9*Z < 100*(j5+1)**4
    assert (Z, j3*j3, j5*j5) == (21587961064546949548324, 146928089344, 44078162704)
    assert outward_tail(Z) == TAIL
    payment, costs, depths, slack, old_slack = run_scaler(mean, gamma, Z, j3, j5)
    encoded = json.dumps([str(x) for x in costs], separators=(",",":")) + "\n"
    digest = sha256(encoded.encode()).hexdigest()
    assert digest == "809eb650cae5df72bb7373dfddf75fcc52dac9f78cfd0d9eac35f6e2b76461d2"
    ticks = [ceil(TICKS*x) for x in costs]
    scaled = TICKS*sum(costs)
    assert ticks == [17390, 1280940, 1, 67789, 46140, 6303606, 1]
    assert F("7715863.223517") < scaled < F("7715863.223518")
    assert payment == ceil(scaled) == 7715864 < sum(ticks) == 7715867
    assert HEAD + payment + 2 == CAP
    pareto(args.public_receipts)
    print("2/7 fixed-point receipt under the pinned proof inputs")
    print("Z, H3, H5:", Z, j3*j3, j5*j5)
    print("q_Z depths (2,3,5,17); complete-Q marked omissions:", depths, (32,19))
    print("tail:", TAIL)
    print("new and old log-gate lower slack floors:", slack, old_slack)
    print("seven upward ticks:", ticks)
    print("exact-seven SHA256:", digest)
    print("sum ceiling, head, reserve, strict numerator:", payment, HEAD, 2, CAP)
    print("Pareto: earlier s75 incomparable; s76 and s77 dominated; gains 5264752 / 10485 ticks")
    if args.exact:
        print(encoded, end="")

if __name__ == "__main__":
    main()
