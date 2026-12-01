from itertools import combinations
from math import gcd, isqrt, prod

def sq(n):
    return isqrt(n)**2 == n

def private(ns):
    level = list(map(abs, ns))
    layers = [level]
    while len(level) > 1:
        level = [level[j]*level[j+1] if j+1 < len(level) else level[j]
                 for j in range(0, len(level), 2)]
        layers.append(level)
    remainders = level
    for level in layers[-2::-1]:
        remainders = [remainders[j//2] % (a*a) for j, a in enumerate(level)]
    out = []
    for a, z in zip(layers[0], remainders):
        assert z % a == 0
        g = gcd(a, z//a)
        out.append(a//gcd(a, pow(g, a.bit_length(), a)))
    return out

def certify(ns):
    ns = sorted(set(ns))
    assert all(ns)
    core = [n for n, u in zip(ns, private(ns)) if sq(u)]
    B = set(map(abs, core)) - {1}
    while True:
        for a, b in combinations(sorted(B), 2):
            g = gcd(a, b)
            if g > 1:
                B = (B - {a, b}) | ({g, a//g, b//g} - {1})
                break
        else:
            break
    basis = sorted(b for b in B if not sq(b))

    pivots, input_rows = {}, []
    for i, n in enumerate(core):
        x, v = abs(n), 0
        for j, b in enumerate(basis):
            while x % b == 0:
                x //= b
                v ^= 1 << j
        assert sq(x)
        sign, mask = int(n < 0), 1 << i
        input_rows.append((v, sign))
        while v:
            j = v.bit_length()-1
            if j not in pivots:
                pivots[j] = (v, sign, mask)
                break
            w, t, z = pivots[j]
            v, sign, mask = v^w, sign^t, mask^z
        if not v and sign:
            out = [n for i, n in enumerate(core) if mask >> i & 1]
            m = prod(out)
            assert m < 0 and sq(-m)
            return out, None

    dual = 0
    for j, (v, sign, _) in sorted(pivots.items()):
        dual |= (sign ^ ((dual & v).bit_count() % 2)) << j
    assert all((dual & v).bit_count() % 2 == s for v, s in input_rows)
    return None, (core, len(basis), len(pivots), dual)

C, rem = divmod(3**540+5**270+7986363-3**113-5**200, 441*39929)
assert rem == 0 and C.bit_length() == 832 and not sq(C)
T = 39929*C
s = isqrt(T)
assert not sq(T) and gcd(C, 39929) == 1
ps = (3, 37, 41, 1627, 67362697,
      114399845016951322909879911366867541743002035181)
rs = (1, 22, 14, 554, 57403127,
      62116241460059386400502626236697586857177715760)
r, rem = divmod(25000**2*(3**113-7986363)+8*5**70+1, 9)
assert rem == 0 and r == prod(ps)

O = [(1, 0)]
for p, z in zip(ps, rs):
    assert 0 < z < p and (z*z-T) % p == 0
    O += [(D*p, R+D*((a-R)*pow(D, -1, p) % p))
          for D, R in O for a in (z, -z)]
assert len(set(O)) == 729

front = set()
for D, R in O:
    x = s-(s-R) % D
    assert 0 < x <= s < x+D
    front.update((x*x-T, (x+D)**2-T))

ids = [(644,20267),(651,20034),(659,18633),(660,1527),(663,13336),
       (667,5907),(676,20173),(683,20128),(684,3847),(685,8449),
       (691,18611),(692,1603),(695,564),(695,13318),(701,9595),
       (702,16780),(704,22784),(708,20009),(715,19836),(723,18843),
       (724,1615),(726,3919),(727,13476),(727,19215)]

def norm(j, i):
    D, R = O[j]
    u, Q = -R, D
    for _ in range(i+1):
        a = (s+u)//Q
        u = a*Q-u
        Q, z = divmod(T-u*u, Q)
        assert z == 0 and Q > 0
    return (-1)**(i+1)*D*Q

ns = front | {norm(j, i) for j, i in ids}
assert len(front) == 1081 and sum(x < 0 for x in front) == 545
assert len(ns) == 1100 and all(gcd(C, n) == 1 for n in ns)
w, (core, k, rank, dual) = certify(ns)
assert w is None and (len(core), k, rank, dual) == (10, 8, 5, 144)
assert not front.intersection(core)

assert certify([-7, 8, 56])[0] == [-7, 8, 56]
assert 136**2-8*52**2 == -56**2
assert certify([-20, -17, 4, 15])[0] is None  # Norms in Q(sqrt(21))
print("frontier complete", len(front), len(core), k, rank, dual)
