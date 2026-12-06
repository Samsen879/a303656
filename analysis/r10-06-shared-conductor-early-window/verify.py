#!/usr/bin/env python3
"""Independent exact receipt audit. Python 3.10+, standard library."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, product
from math import gcd, isqrt
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
UNIT = 10**18
HEAD = 224201493278458


def ceil(x):
    return -(-x.numerator // x.denominator)


def sqrt_box(x, decimal_places=108):
    unit = 10**decimal_places
    a = isqrt(x.numerator * unit**2 // x.denominator)
    lo = F(a, unit)
    hi = lo if lo**2 == x else F(a + 1, unit)
    assert lo**2 <= x <= hi**2
    return lo, hi


def gauss(q):
    return tuple(F(sum((i*i + j*j - r) % q == 0
                       for i in range(q) for j in range(q)), q)
                 for r in range(q))


def gram_controls():
    alpha, beta = F(43, 50), F(1, 30)
    n8, n5 = gauss(8), gauss(5)
    assert n8 == (1, 2, 2, 0, 1, 2, 0, 0)
    assert n5 == (F(9, 5),) + (F(4, 5),)*4
    even = (0, 2, 4, 6)
    sigma = (-1, 1, -1, 1)
    for u, v in product(range(2), repeat=2):
        assert sigma[((3**u + 5**v) % 8)//2] == (-1)**u
    odd_signs = {r: {(-1)**c for c, d in product(range(2), repeat=2)
                     if n8[(r-3**c-5**d) % 8] > 0}
                 for r in (1, 3, 5, 7)}
    assert odd_signs == {1: {-1}, 3: {1}, 5: {-1}, 7: {1}}

    def gap(x, signs):
        y = [sum(n8[(r-i) % 8]*x[j] for j, i in enumerate(even))
             for r in range(8)]
        z = [sum(n8[(r-i) % 8]*x[j]*sigma[j] for j, i in enumerate(even))
             for r in range(8)]
        lhs = (alpha+beta)**2*sum(w*w for w in y) - sum(
            (alpha*y[r]-beta*signs[r]*z[r])**2 for r in range(8))
        rhs = (alpha*beta*sum((y[r]+signs[r]*z[r])**2 for r in even)
               +4*beta*(5*alpha+beta)*sum(x)**2
               +4*beta*(3*alpha-beta)*sum(a*b for a,b in zip(x,sigma))**2)
        return lhs, rhs

    vectors = [tuple(int(i in support) for i in range(4))
               for size in (1,2) for support in combinations(range(4), size)]
    for phases in product((-1, 1), repeat=4):
        signs = {**{r: s for r, (s,) in odd_signs.items()},
                 **dict(zip(even, phases))}
        for x in vectors:
            lhs, rhs = gap(x, signs)
            assert lhs == rhs >= 0
    signs = {**dict.fromkeys(even, 1), **{r: -s for r,(s,) in odd_signs.items()}}
    assert gap((1,-1,1,-1), signs)[0] == -F(16, 225)
    for c, expected in enumerate(((1,-1,1,0),(-1,1,0,0))):
        def b5(r):
            return F(2,3) if r % 5 in (3**c % 5, -3**c % 5) else F(1)
        for u in range(4):
            def actual(v):
                return sum(b5(r)*n5[(r-3**u-5**v) % 5]
                           for r in range(5))/5
            assert actual(1) == alpha-beta*(-1)**((u-c) % 2)
            assert actual(0)-actual(1) == F(expected[u],15)
    reserve = 4*F(2,75)*F(2,5)/F(3,5)**2 - (F(1,5)/F(621,1000))**2
    assert reserve == F(28528,1928205)
    print('mod8 Gram matrices: 16; reversed odd phase: -16/225; mod5 reserve squared margin:', reserve)


def native_orbit(q, base):
    seen, sequence = set(), []
    value = 1
    while value not in seen:
        sequence.append(value)
        seen.add(value)
        value = value*base % q
    return sequence[sequence.index(value):]


def parseval_control():
    q = 2520
    cycles = tuple(native_orbit(q, b) for b in (3,5))
    masses = Counter((u+v) % q for u,v in product(*cycles))
    size = sum(masses.values())
    energies = {}
    for d in range(1, q+1):
        if q % d:
            continue
        compressed = Counter()
        for r, count in masses.items():
            compressed[r % d] += count
        quotient = F(d*sum(count**2 for count in compressed.values()), size**2)
        energies[d] = quotient - sum(e for k,e in energies.items() if d % k == 0)
        assert 0 <= energies[d] <= sum(gcd(k, d) == 1 for k in range(d))
    K2 = F(size**2, sum(count**2 for count in masses.values()))
    assert sum(energies.values()) == q/K2 and K2 >= len(cycles[0])
    assert all(energies[2*d] == e for d,e in energies.items() if d % 2)
    print('native Parseval control Q, orbit lengths, total energy:', q, tuple(map(len,cycles)), q/K2)


def endpoint(r10, r9):
    lower = sum((F(2, (2*k+1)*3**(2*k+1)) for k in range(104)), F())
    upper = lower + F(18, 8*209*3**209)
    assert lower < upper < F(7,10)
    z = 2**55
    root = isqrt(z)
    h3, h5 = isqrt(root)**2, isqrt(isqrt(9*z//100))**2
    assert (root, h3, h5) == (189812531, 189805729, 56942116)
    assert h3*h3 > F(6849,6850)**2*z
    assert F(55,2)*lower - F(1,6849) > 19
    L = F(1001,1000)*z + F(167,500)*h3*h3 + F(49,100)*h5*h5
    assert L == F(24843179893882023351,500)
    assert F(999,1000)*z < L < F(203,125)*z
    assert 55*lower-F(1,999)>38
    assert 78*upper < 55
    rho = F(6849,6850)*(1-F(11,19000))
    assert rho == F(130055661,130150000)
    sigma = F(253,500)
    tau = 1-sigma
    theta = (F(2,3)-sigma)/tau
    assert theta == F(241,741)
    assert 38*tau > 26*upper and F(154966,2**26) < F(1,400)
    divisor = 1 + F(501,500)*(sigma/tau+1/(38*tau*(tau-F(10,69))))+F(1,400)
    assert divisor < F(1091,500)
    assert 1011**500*125**247*2**165 > 1000**500*203**247
    saving = theta*rho - (1-theta)*F(1091,500)*F(1011,38000)
    assert saving == F(2297136323,8036762500)>F(1429,5000)
    assert (rho/2-F(499,1000))*2**27 > F(55,2)
    assert (F(1,1000)-F(24,38000))*z > 5
    k, r, u = F(107,250), 2**27, F(7,10)
    scale_c, min_L, max_L = 2**55, F(999,1000), F(203,125)
    # Mass in the exponential saving, base-2 overhead, natural overhead.
    a = F(2,3)
    branches = (
        ((F(1429,5000)-a*k)*r, 10+F(7,6)*26000, 0),
        ((F(499,1000)-k/2)*r, 10+13000, 0),
        (((a+F(1,2048))*F(499,1000)-max_L/2048-a*k/r)*scale_c,
         15+131072+F(7,6)*26000, 0),
        ((F(499,2000)-k/(2*r))*scale_c, 16+13000, 0),
        ((F(13,16)*min_L-k/r)*scale_c, 786446+39000, 165),
        ((min_L-k/r)*scale_c/8192, 1+4*26001, F(39*7,3)),
    )
    margins = [mass-(overhead+40+223)*u-extra for mass,overhead,extra in branches]
    assert min(margins) == margins[0] == F(51513133,1250)>0
    assert 6*F(1,2**223)<F(1,2**220)
    assert r10['C'] == ceil(L-k*root)
    assert r10['C']-(L-k*root) == F(283,500)
    for row in (r9,r10):
        assert (row['E']-1)*upper < row['C'] < row['E']*lower
    for p,b in ((5,3),(17,3),(17,5)):
        assert pow(b, (p-1)//2, p) == p-1
        assert pow(b, p-1, p*p) != 1
        v = 1
        while p**v <= z:
            v += 1
        assert (p-1)*p**(v-1) > max(h3,h5)
    for numerator, signed_delta in ((1000001,F(1,1000000)),
                                    (1000003,-F(1,1000004))):
        X = F(numerator,4)
        N = (2*X)//1-X//1
        lengths = []
        for b in (3,5):
            exponent = 0
            while (4*b**exponent)**100*X.denominator**99 <= X.numerator**99:
                exponent += 1
            lengths.append(exponent)
        assert lengths == [10,7]
        labels = [3**u+5**v for u,v in product(*map(range,lengths))]
        assert labels.count(28) == 2 and all(2*s<=X for s in labels)
        assert X/N-1==signed_delta
        for s in labels:
            assert (2*X-s)//1-(X-s)//1==N
            assert (2*X-s)-(X-s)==X
    print('six endpoint branches: min log margin =', min(margins), '; both floor branches and 70 labels passed')


def tail_and_ledger(r10,r9,b):
    R, q = [list(map(F,r10[k])) for k in ('tails','joint_budgets')]
    ordinary, centered = [list(map(F,r10[k])) for k in ('ordinary','centered')]
    assert len(R)==63 and len(q)==len(ordinary)==len(centered)==62
    assert R[-1]==0 and all(a>=b for a,b in zip(R,R[1:]))
    assert list(map(F,(r10['Gamma3'],r10['Gamma5']))) == [
        F(1875717831120033,2500000000000000),F(7497703731600581,10**16)]
    m = F(6504068,6868085)*F(67,75)
    for d,e,upper in zip(ordinary,centered,q):
        dl,dh = sqrt_box(d)
        el,eh = sqrt_box(e)
        assert (m*dh+eh)**2 <= upper
        assert upper-(m*dl+el)**2 < F(1,10**80)

    # Choose the longest prefix of minimum cost per unit mass from scratch.
    # After exhausting it, repeat on the untouched suffix.
    start, x, ends, slopes, cost = 0, [], [], [], F()
    while start < len(q):
        energy = F()
        candidates = []
        for stop in range(start+1,len(R)):
            energy += q[stop-1]
            mass = R[start]-R[stop]
            if mass:
                candidates.append((energy/mass, -stop, energy, mass))
        slope, negative_stop, energy, mass = min(candidates)
        stop = -negative_stop
        x.extend(e/slope for e in q[start:stop])
        ends.append(stop)
        slopes.append(slope)
        cost += 2*sqrt_box(energy*mass)[1]
        start = stop
    assert ends==r10['pool_ends']==list(range(9,63))
    assert all(a<=b for a,b in zip(slopes,slopes[1:]))
    assert all(sum(x[j:])<=R[j] for j in range(len(R)))
    assert all(sum(x[j:])==R[j] for j in (0,*ends))
    assert cost<=F(r10['joint_price'])<cost+F(1,10**80)
    bridge=1+F(1,10**18)
    other_signed=F(r10['split5_transient'])+F(r10['centered5_transient'])
    assert F(r10['fees'][5])==bridge*(F(r10['joint_price'])+other_signed)
    for row in (r9,r10):
        fees = list(map(F,row['fees']))
        ticks = [ceil(UNIT*f) for f in fees]
        T = UNIT*sum(fees)
        assert ticks==row['ticks']
        assert T<row['total_payment']==ceil(T)
        assert HEAD+ceil(T)+2==row['cap']
    assert r9['cap']==224254626443762 and r10['cap']==224253923505229
    assert sum(r10['ticks'])-r10['total_payment']==3
    assert r9['E']-r10['E']==71746499 and r9['cap']-r10['cap']==702938533
    ex = F(b['rational_E'])*b['exponent_scale']
    assert r10['E']<ex<b['integer_E']==ceil(ex)
    assert b['cap']==224201500981391<r10['cap']
    print('shared tail: bands=62 constraints=63 pools=54 active_first_stop=9')
    print('R9:',r9['C'],r9['E'],r9['cap'])
    print('R10:',r10['C'],r10['E'],r10['total_payment'],r10['cap'])
    print('R10 individual ceilings:',*r10['ticks'])
    print('B:',b['integer_E'],b['cap'])


def main():
    for line in (ROOT/'SHA256SUMS').read_text().splitlines():
        wanted,name=line.split('  ',1)
        assert sha256((ROOT/name).read_bytes()).hexdigest()==wanted
    certificate = b''.join((ROOT/f'certificate.part{i}.txt').read_bytes() for i in (1,2,3))
    if sha256(certificate).hexdigest() != 'e43faa2b21fbb1e8337576e61b4c93113926883ba118c18765e70cea4c52ba77':
        raise ValueError('wrong reassembled certificate digest')
    d=json.loads(certificate)
    gram_controls()
    parseval_control()
    endpoint(d['R10'],d['R9'])
    tail_and_ledger(d['R10'],d['R9'],d['B'])
    cold=json.loads((ROOT/'cold_receipt.json').read_text())
    assert cold['manifest_files']==230 and cold['cold_histogram_rebuilt']
    assert len(cold['stages'])==27
    print('PASS_INDEPENDENT_R10_06_AUDIT')


if __name__=='__main__':
    main()
