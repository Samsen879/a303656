"""Here: TMPDIR="$PWD/.work" python3 -I -B -S code/fullmass.py | cmp - code/receipts/fullmass.txt"""
from fractions import Fraction as F
from functools import lru_cache
from math import ceil, gcd, prod
from pathlib import Path
import sys

CODE = Path(__file__).resolve().parent
sys.path.insert(0, str(CODE))
from scaledchain import (read_blocks, rebuild, price, root_above, COMMON, NEW, OLD,
                         M, Z, UNIT, CAP, HIGH, PARITY)
from topcut import dy

Q = 1 + F(1, 2**220)
V0, V1 = 177, 197
A = F('.3691')
B = F('2.47')
V88, V47 = F('.350512'), F('.353948')
ZERO47 = F('2.243')
DELTA = F('.0011')
RATIO = F('.89')


@lru_cache(None)
def small_log(x):
    """Two rational endpoints on [1,2], by geometric domination of the remainder."""
    x = F(x)
    assert 1 <= x <= 2
    t = (x-1)/(x+1)
    n = 24
    lo = 2*sum(t**(2*k+1)/(2*k+1) for k in range(n))
    return lo, lo+2*t**(2*n+1)/((2*n+1)*(1-t*t))


L, U = small_log(2)


@lru_cache(None)
def up(x):
    x = F(x)
    e = x.numerator.bit_length()-x.denominator.bit_length()
    y = x / (F(2)**e)
    if y < 1:
        y *= 2
        e -= 1
    return small_log(y)[1]+e*(U if e >= 0 else L)


def down(x):
    return -up(1/F(x))


def direct():
    assert F('.693147') < L <= U < F('.693148')
    assert 256*L > V0 and 283*U < V1
    assert F('.505913') < F('.506') and V88 < F('.35056')
    assert B*F('.899') < F('2.221') and 2*(B*F('.899'))**2 < F('3.141')**2
    assert up(20)-F('.899')*6*L < -F('.74')
    assert up(15)+up(20)/2 < F('4.21') and F('.101')*F('4.21') < F('.74')
    # Relative to c times the degree. At 3 the one-power cases use exact exponents.
    r3, r5, r7 = (up(F(p, p-1))/down(p) for p in (3, 5, 7))
    assert min(1-F(1, 6)-r3, 2-F(5, 6)-r3) > F('.45')
    assert min(1-(F(1, 2)+r3)/2, 2-(F(3, 2)+r3)/2) > F('.45')
    assert min(1-F(1, 4)-r5, 2-F(3, 4)-r5) > F('.45') > 3*F('.101')
    assert F(1, 6)+r7 < F(1, 4)
    assert F(5, 4)*up(3)+up(5)/2+up(F(15, 8)) < F('2.81')
    assert F(7, 4)*(F(1, 6)-F(125, 8*256))-F('2.81')/V0 > F('.16') > F('.101')*F(4, 3)
    assert (1+1/(18*L))/(2**18-1) < F('.01')
    for j, t in ((287, 18), (335, 21), (389, 24), (443, 28), (539, 32)):
        assert F('.99')*t > F('.101')*j/2
    for j, y, m in ((768, 19, 49), (288, 11, 66)):
        assert y >= F(j, m) and 1-F(1, m) < F('.99')
    assert 64*15 < 60*V0
    assert Q*(F('.35056')+F(1, 2**257)+F('2.221')/120) < A
    print("direct: relative savings .45 log H, 1.75 log H - 2.81, .99 log p; 5 cutoffs PASS")


def mother():
    # 3|C already gives 2/3. Check both nonempty groups at every small grid point.
    assert F('.841')**4 > F(1, 2) and 90**2 < 2**13
    assert ((1+F('.841'))/2+F(3, 90))**3 < RATIO
    grid = [(n, c) for n in range(210, 260) for c in (0, 1)]
    worst = [None, None]
    count = 0
    for n, cls in grid:
        xs = [x for x in range(33, 91, 2)
              if (x % 3 == 0) == bool(cls) and (1<<(n-10)) < x**40 <= (1<<n)]
        if not xs:
            continue
        mass = sum(F(1, x*sum(gcd(t, x) == 1 for t in range(1, x+1))) for x in xs)
        v = (sum(xs)/mass)**40 / (1<<(3*n))
        assert v < RATIO**40
        worst[cls] = max(worst[cls] or (F(), 0), (v, n))
        count += 1
    def ceil_ppm(val):
        i, j = 0, 10**6
        while i+1 < j:
            m = (i+j)//2
            if val <= F(m, 10**6)**40:
                j = m
            else:
                i = m
        return j
    print("mother: nonempty groups", count, "max ceiling x1e6 at 40h",
          *((ceil_ppm(v), n) for v, n in worst))
    assert RATIO*B < F('2.221') and V88 < F('.35056')
    assert Q*(F('.35056')+F(1, 2**257)) < F('.95')*A
    assert Q*F('2.221')/A < F('6.02')
    assert up(960)+up(20)/2 < F('12.1')*L
    assert up(960) < F('6.9')
    assert Q*F('2.221')*(F(4, 3)+F('6.9')/V0) < F('3.07')
    assert F('6.02')*(F(1, 2)+F('5.1')/256) < F('3.15')
    assert F('6.02')/256 < F('.027')
    assert F('3.07')*F('.24')*3 < 6*A


def sieve():
    # Same two gain lists as paidcheck.actual, including every candidate, not just minima.
    packs = []
    for mode in (0, 4):
        seen = set()
        for j0 in (226, 256):
            for s in range(5):
                path = CODE/'receipts'/f'exact{j0}_{s}_{mode}.txt'
                for line in path.read_text().splitlines():
                    if not line.startswith('gain '):
                        continue
                    l, b, j, old, new, gap = map(int, line.split()[1:])
                    if j < 256:
                        continue
                    assert 256 <= j <= 283 and 20 <= l <= 55 and 18 <= b <= 48
                    assert 0 <= gap == old-new and (l,b,j) not in seen
                    h = F(l+1,4)+F(j-256,40)
                    assert 5 <= h-F(1,4) < h <= 17
                    assert (j-1).bit_length()+ceil(2*h) <= 42
                    assert F(j,2)+2*h+6 >= 101
                    seen.add((l,b,j))
        packs.append(seen)
    assert packs[0] == packs[1] and len(packs[0]) == 2240
    print("sieve: identical parameter sets, gain rows per mode", len(packs[0]))
    # Joint pole, J and bad-prime-power error. The support length ratio is <4.
    assert 2*50**47 < 51**47
    assert 2*F('1.02')**2 < 4
    assert Q*(F(1, 2)+F('2.04')*283)/(V0*(1<<128)) < F(1, 10**32)
    assert Q*V88 < F('.350513') < A*F('.95')
    assert (Q*V47-A*F('.95'))*F(3, 2) < F('.004956')
    assert up(F(180, V0))+up(20)/2 < F('1.52') < 3*L
    # r in [1/8,1], then excess slope for r>1 and for L_g.
    q0 = F('.004956')*8+Q*ZERO47/2
    q1 = F('.004956')+Q*ZERO47*(F(1, 2)+F('1.52')/V0)
    assert max(q0, q1) < F('1.162') < A*F('3.15')-F(1, 10**32)
    assert Q*ZERO47*U/V0 < A*F('.027')
    assert Q*B*F(3, 2)*U/V0 < A*F('.041')
    # r<=1/8. For 5|C retain the factor .8. Otherwise use (3791).
    neg = up(F(300, 8*V0))
    assert neg+up(20)/2 < 0
    saving = F(11, 6)*5*L
    cases = (F(4, 5)/2,
             F(1, 2)+(neg-saving+F(3, 2)*up(3))/V1,
             F(1, 2)+(neg+up(20)/2-saving)/V1)
    assert Q*B*max(cases) < F('1.158')
    # Mean log a for a|R_g and the joint main-term coefficient at non-coprime d.
    tested = 0
    for i in range(4):
        primes = (3, 7, 11, 13, 17) if i == 1 else (3, 5, 7, 11, 13)
        for g in range(6):
            R = prod(primes[:g])
            divs = [prod(p for k,p in enumerate(primes[:g]) if (s>>k)&1) for s in range(1<<g)]
            assert R <= 2**16 and prod(divs)**2 == R**(1<<g)
            assert sum(a <= R for a in divs) == 1<<g
            for d in (1, 3, 7, 15, 25, 77, 225, 441, 875):
                for c in (33, 35, 37, 39, 65, 81, 105, 121, 125, 243, 385):
                    if ((i == 0 and (c % 3 or not d % 3)) or
                        (i in (1, 3) and not (c*d) % 3) or (i == 2 and d % 3)):
                        continue
                    for b in ((3, 5, 15) if i == 1 else (3,)):
                        main = F()
                        for s, a in enumerate(divs):
                            deg = a*a*prod(p if c % p == 0 else p-1
                                           for p in primes[:g] if a % p == 0 and d % p)
                            m = c*d*a//gcd(d, a)
                            lam = F(1)
                            if i in (1, 3):
                                if b == 5 and m % 5 == 0:
                                    lam = F()
                                elif b == 5 or m % b:
                                    lam = F(1, 2)
                            main += (-1)**s.bit_count()*lam/deg
                        gamma = prod((1-F(1, p**3) for p in primes[1:g]), start=F(1))
                        if g:
                            gamma *= 1-F(1, (27, 18, 9, 9)[i])
                        assert 0 <= main <= gamma/(1 if i in (0, 2) else F(2))
                        tested += 1
    print("sieve: main tests", tested, "r<=1/8 ceilings x1e6",
          *(ceil(Q*B*t*10**6) for t in cases),
          "large-r endpoints", *(ceil(t*10**6) for t in (q0, q1)))
    # Omitted high powers. The short alternative uses (3792) without the sieve.
    assert Q*(V47+F(1,2**257))/A < F('.959')
    assert up(F(180, V0)) < F('.02')
    assert F('.009')*F(3, 2)+Q*ZERO47*(F(1, 2)+F('.02')/V0)/A < F('3.15')
    assert Q*B/A < F('6.70') and 300 < 2**9
    alt = F('6.70')*F('1.623')*F('1.0125')*(F(3, 4)+(9+64+F(3, 2)*17+F(1, 8)-F(7, 2))/256)
    assert alt < F('12.5')
    print("high powers: alternative integral ceiling x1e6", ceil(alt*10**6))


def schur():
    assert Q*(V88+F(1,2**257)) < (1-DELTA)*F('.351')
    assert Q*B*RATIO < (1-DELTA)*F('2.222')
    assert Q*(V88+F(1,2**257)+B*RATIO/128) < (1-DELTA)*A
    assert 300 < 64*V0
    assert 3**(128-20) > F(5, 2)**128  # g_t(3)>3/2, for t<=20.
    assert F('.002625')/99 < DELTA*F(3, 4)/20
    # Form the unrounded (2608) constants, then test the travel of each excess.
    r = [min(F(1), dy((384-k)*128)*F(k+1,384)**5*(1+F(1, 2**47)))
         for k in range(384,640)]+[F()]
    min_rel = F(1)
    for k in range(384, 640):
        value = r[k-384]
        f = (1+F(32, 2**(k//32)))/k
        assert 0 < f < F('.002625')
        a = value*f
        e = value-r[k-383]-a
        assert e > value/20 and a/99 < DELTA*F(3, 4)*e
        min_rel = min(min_rel, (DELTA*F(3, 4)*e - a/99)/value)
    pairs = 0
    lower = 360
    for j in range(256, 768):
        x = (j*F('.693148'))**2
        bits = (ceil(x)-1).bit_length()
        assert 2**(bits-1) < x <= 2**bits
        for a in range(14+ceil(F(j-256, 40))):
            z = 0 if not a else 5 if a == 1 else 3*(a+1)
            u = min(360, j-a-80, (j-bits)//2-z-10)
            assert u >= 66
            lower = min(lower, u)
            pairs += 1
    # Test both sides of the dyadic cut with squarefree odd sample divisors.
    sample = (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79)
    tested = large = 0
    for l in range(1, len(sample)+1):
        for offset in range(len(sample)+1-l):
            seq = sample[offset:offset+l]
            w = prod(seq)
            b = w.bit_length()
            if b>=66 and 100*w > 89*2**b:
                assert 3*w > 2**b and max(seq) > 3
                large += 1
            for k in range(384, 640):
                u = b + k//8
                if u < 66:
                    continue
                if (w**8 << (k+1)) <= 1<<(8*u) and ((100*w)**8 << (k+1)) > 89**8 << (8*u):
                    assert ((3*w)**8 << (k+1)) > 1<<(8*u)
                    assert max(seq)**8 <= 1<<min(8*u, k+1)
                    tested += 1
    assert tested and large
    print("Schur: pairs", pairs, "minimum u", lower, "bins", len(r)-1,
          "reserved gap/R floor x1e12", int(min_rel*10**12), "sample large/short", large, tested)


def closing():
    assert Z==10**28 and M==10**8 and UNIT==10**12 and CAP==F(1, 5)
    assert HIGH == F('.008146564760') and OLD == F('.000192225784')
    assert COMMON == sum(F(x) for x in ('.000369633','.00005277','.0000011','.00000141',
                       '.000652790895'))+F(1,2**22)+F(1,2**90)+F(1,10**15)+F(1,10**24)
    assert NEW == F('.000003191568350')+F('.000037002502')
    data = [rebuild(*row) for row in read_blocks()]
    assert len(data)==4
    print("full | cash ceiling x1e18 | norm ceiling x1e18 | grid x1e12 | strict slack floor x1e18")
    limits=[]
    for tag, col in zip(PARITY, data, strict=True):
        # This uses only the arithmetic, not (3671) or (3672) at theta=1.
        cash, left, row = col
        grid, slack = price(F(1), col)
        square = left + row
        gap = CAP - cash - F(grid, UNIT)
        assert gap > 0 and gap**2 > square >= (gap - F(1, UNIT))**2
        v, w = ceil(cash*10**18), ceil(root_above(square)*10**18)
        assert v+w+grid*10**6 < 2*10**17
        print(tag, v, w, grid, slack)
        limits.append(grid)
    assert min(limits)==limits[2]==101611277229
    print("common sufficient grid x1e12", min(limits))
    print("PASS")


if __name__ == '__main__':
    direct()
    mother()
    sieve()
    schur()
    closing()
