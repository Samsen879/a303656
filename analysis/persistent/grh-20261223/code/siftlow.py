# Replay in the GRH directory: TMPDIR="$PWD/.work" python3 -I -B -S code/siftlow.py
from collections import defaultdict
from fractions import Fraction as F
from math import ceil, floor, isqrt
from pathlib import Path

ROOT = Path("code/receipts")
P, Z, E = 10**18, 10**12, 10**24
G = F(74415236937793817, P)
Q0 = F(3209330057144010, P)
V0 = F(916771493375372, P)
Z0 = F(1450543439587601, P)
A0 = F(915824368320, 10**15)
L0 = F(95757180879718, P)
D10 = F(158267629721354937, P)
direct = [
    # K, last band, floor, shift, first bonus band (25 never), share in 1e-5
    (4096, 20, 8, 6, 25, 553),
    (1024, 19, 8, 6, 17, 139),
    (4096, 21, 7, 7, 25, 553),
    (4096, 21, 7, 8, 25, 10000),
    (4096, 22, 6, 10, 25, 25000),
    (16384, 22, 6, 9, 25, 2211),
    (16384, 22, 6, 10, 25, 2211),
]
angular = [
    # K, last band, floor, sum, B, H
    (4096, 20, 5, 15, 55, 97),
    (4096, 21, 5, 16, 55, 97),
    (4096, 22, 5, 14, 55, 23),
    (1024, 22, 4, 12, 55, 11),
    (1024, 19, 5, 14, 55, 97),
    (4096, 21, 5, 14, 255, 97),
    (4096, 22, 4, 12, 1023, 97),
]


def rows(name):
    return [line.split() for line in (ROOT / (name+".txt")).read_text().splitlines()]


def read():
    mean, eps, var, small = {}, {}, {}, {}
    for tag, *parts in rows("siftdir"):
        if tag == "mean":
            mean[int(parts[0])] = F(int(parts[1]), P)
        elif tag == "J":
            small[int(parts[0])] = F(int(parts[1]), P)
        elif tag == "diag_mu":
            diag = F(int(parts[0]), P)
    for tag, *parts in rows("siftdir_var"):
        if tag == "upper":
            k = int(parts[0])
            eps[k] = F(int(parts[1]), 100000)
            var[k] = F(int(parts[4]), P)
        elif tag == "mixed_per_K":
            one = F(int(parts[1]), P)
    cost = {k: mean[k]+var[k]+k*one for k in eps}
    high = {}
    for r in rows("bridgesift"):
        if len(r) == 7 and r[0].isdigit():
            l, h = map(int, r[:2])
            if h == 2*l and h >= 2**19 and not h & (h-1):
                high[h.bit_length()-1] = F(int(r[-1]), P)
    assert sorted(high) == list(range(19, 25))
    edge, = [F(int(r[-1]), P) for r in rows("siftcost_edge") if
             r[:4] == ["row", "40", "160", "300"]]
    assert edge == F(559376663317212, P)
    outside = {q: edge+sum(high[j] for j in range(q+1, 25)) for q in range(18, 25)}
    return cost, eps, small, diag, outside


def tables():
    factors = F(4, 9*2**114)
    common, anyend, mat = defaultdict(int), defaultdict(int), defaultdict(int)
    prev = None
    for name in ("main", "matrix"):
        data = rows("siftlow_"+name)
        assert data[0] == ["base", "385", "12", "480", "364", "26", "52"]
        assert data[-1] == ["end", "193", "1077818"]
        groups = []
        for tag, *parts in data[1:-1]:
            if tag == "group":
                if groups and name == "main":
                    assert expected == 27
                b, a, c, n, length = map(int, parts)
                assert (b-1) < (a**12).bit_length() <= b
                assert (c**12).bit_length() == b and length == 460-b
                j = (b+11)//12
                groups.append((b, a, c, n, length))
                expected = 0
            elif tag == "score":
                k, x, y = map(int, parts)
                assert name == "main" and 0 <= x <= y and k == expected <= 26
                common[j, k] += x
                anyend[j, k] += y
                expected += 1
            else:
                assert tag == "entry" and name == "matrix"
                k, r, s, v = map(int, parts)
                assert 8 <= k <= 24 and 0 <= r <= s and r+s <= 26
                assert (k, r, s) not in mat and v > 0
                mat[k, r, s] = (1+(r != s))*v
        assert name != "main" or expected == 27
        assert sum(r[3] for r in groups) == 1077818
        assert [r[0] for r in groups] == list(range(96, 289))
        if prev:
            assert groups == prev
        else:
            assert len(data) == 2+193*28
        prev = groups
    return common, anyend, mat, factors


def mass():
    low, raw, low2, tails = [0, 0], {}, [0, 0], defaultdict(list)
    for tag, *parts in rows("siftlow_mass"):
        h, b, *v = map(int, parts)
        if tag == "mass":
            down, *up = v
            low[h] += down
            raw[h, b] = up
        else:
            assert tag == "tail"
            u, w, a, *z = v
            assert len(z) == 27 and z == sorted(z, reverse=True)
            assert u <= w and a >= 0
            low2[h] += u*a*a
            tails[h, (b+127)//128].append((w, z))
    assert len(raw) == 34 and all(len(x) == 27 for x in raw.values())
    scale = (F(1, 3*2**100), F(4, 9*2**100))
    print("lower", *(floor(low[i]*scale[i]*P) for i in range(2)))
    print("lower_same_q_pairs", *(floor(low2[i]*scale[i]**2*(1 << 30)*P) for i in range(2)))
    return low, raw, low2, tails


def root(x, up):
    z = x*E*E
    s = isqrt(floor(z))
    assert s*s <= z < (s+1)*(s+1)
    return F(s+int(up and s*s != z), E)


def limit(m):
    # Respect the printed upward price.
    m = F(ceil(m*P), P)
    assert m >= A0*V0/(Z0-V0)
    def rad(up):
        return root(Q0+A0+m+2*root(A0*(Z0-V0), up)+2*root(m*V0, up), up)
    price = ceil(m*P)
    low = floor((1+root(V0/m, False))/(2*rad(True))*Z)
    slope = ceil((1+root(V0/m, True))/(2*rad(False))*Z)
    reserve = floor((D10-L0-rad(True))*Z-(slope-low)*m)
    assert 0 < slope-low <= 2 and reserve > 0
    return price, reserve, slope


def checks():
    cost, eps, small, diag, outer = read()
    both, either, mat, coef = tables()
    low, raw, low2, tails = mass()
    for i, (k, j, c, d, bonus, share) in enumerate(direct, 1):
        theta = F(share, 100000)
        assert eps[k] <= theta <= 1
        b = F(1, 2)+eps[k]
        bands = range(8, j+1)
        t = {z: max(c, z-d+int(z >= bonus)) for z in bands}
        x = sum(both[z, t[z]] for z in bands)*coef
        y = sum(either[z, t[z]] for z in bands)*coef
        m = (cost[k]+theta**2*G+(1-theta**2)*(b*small[1]+outer[j])
             +(1-theta)*(x+theta*y))
        ratio = [1-F(sum(raw[h, z][t[z]] for z in bands), low[h]) for h in range(2)]
        print("D"+str(i), ceil(outer[j]*P), ceil(x*P), ceil(y*P), *limit(m),
              *(floor(10**6*f) for f in ratio))
    for i, (k, j, c, u, B, H) in enumerate(angular, 1):
        beta = F(1, H)
        assert eps[k] <= beta and 3 <= H <= 97
        bands = range(8, j+1)
        t = {z: max(c, z-13) for z in bands}
        x = sum(either[z, t[z]] for z in bands)*coef
        y = sum(v for (z, r, s), v in mat.items() if
                z in t and r > t[z] and r+s <= u)*coef
        m = cost[k]+beta*G+(1-beta)*(small[B]+diag+outer[j]+x+y)
        ratios = []
        for h in range(2):
            a = 0
            for z in bands:
                t0 = t[z]
                for w, q in tails[h, z]:
                    val = q[t0]**2
                    for r in range(t0+1, u-t0):
                        val -= (q[r-1]-q[r])*(q[t0]-q[u-r])
                    assert val >= 0
                    a += w*val
            ratios.append(1-F(a, low2[h]))
        print("A"+str(i), ceil(outer[j]*P), ceil(x*P), ceil(y*P), *limit(m),
              *(floor(10**6*f) for f in ratios))


if __name__ == "__main__":
    checks()
