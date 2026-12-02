"""Independent Wave 321 exact controls, using only the Python standard library."""
from collections import Counter
from functools import cache
from hashlib import sha256
from itertools import combinations_with_replacement, permutations, product
from math import gcd, isqrt, prod
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent


def hole_partitions():
    infinity, hole, outside = 0, 1, 5
    assignments = list(permutations(range(3)))
    passing = Counter()
    # Any additional denominator-root direction is interchangeable with 'outside'.
    for holes, pole in (((hole, hole), infinity), ((hole, infinity), hole)):
        for directions in permutations(set(range(5)) - {pole}, 3):
            for rows in product(assignments, repeat=3):
                columns = [
                    Counter((holes + (direction,))[row[c]]
                            for direction, row in zip(directions, rows))
                    for c in range(3)
                ]
                for roots in combinations_with_replacement(range(6), 2):
                    denominator = Counter((infinity,))
                    for root in roots:
                        denominator[root] += 2
                    if any(any(denominator[k] < c[k] or (denominator[k]-c[k]) % 2
                               for k in range(6)) for c in columns[1:]):
                        continue
                    assert holes == (hole, infinity) and infinity in directions
                    assert roots == (infinity, hole)
                    assert columns[0][hole] == 1
                    assert sorted(c[hole] for c in columns[1:]) == [0, 2]
                    assert sorted(c[infinity] for c in columns[1:]) == [1, 3]
                    passing[directions.index(infinity)] += 1
    assert set(passing) == {0, 1, 2}
    count = tuple(passing[i] for i in range(3))
    print("2504 homogeneous partition controls", count)


def pell():
    # Successive unit matrices, avoiding the source replay's ring helper.
    def clock(a, b, u, v, d, p):
        return ((a*u+d*b*v) % p, (a*v+b*u) % p)

    a, b = 1, 0
    for _ in range(5):
        a, b = 19*a+60*b, 6*a+19*b
    assert (a, b) == (39480499, 12484830)
    assert all(isqrt(1+10*k*k)**2 != 1+10*k*k for k in range(1,6))
    u, v = a, b//5
    assert u*u-250*v*v == 1
    w = 145136801226917022041956472894336429954
    masks = {}
    radicands = {}
    for p, period in ((59, 4), (103, 8)):
        squares = {i*i % p for i in range(p)}
        orbit = [(1, 0)]
        for _ in range(period-1):
            orbit.append(clock(*orbit[-1], u, v, 250, p))
        assert len(set(orbit)) == period
        assert clock(*orbit[-1], u, v, 250, p) == orbit[0]
        for j in range(period):
            assert clock(*orbit[j], u, -v, 250, p) == orbit[j-1]

        def residues(offset):
            # Formula in tau = b^2, sigma = ab, after expansion.
            return tuple((11*(a*b+offset)**2
                         + (200*b*b+36)*(a*b+offset)-16) % p
                         for a,b in orbit)

        radicands[p] = residues(w)
        masks[p] = [sum((r not in squares) << j
                        for j,r in enumerate(residues(offset)))
                    for offset in range(p)]
    assert radicands[59][::2] == (18,18)
    assert radicands[103][1::2] == (10,85,10,85)
    direct = [w0 for w0 in range(59*103)
              if (17*masks[59][w0 % 59] | masks[103][w0 % 103]) == 255]
    paired = [w0 for w0 in range(59*103)
              if masks[59][w0 % 59]&5 == 5 and masks[103][w0 % 103]&170 == 170]
    assert w % 6077 == 1179 and w % 6077 in paired
    assert len(direct) == 2352
    print("2505 mod 59/103 radicands", radicands)
    print("2505 fully covered/strict even-odd offset classes", len(direct), len(paired))


def valuation(n, p):
    assert n
    j = 0
    while not n % p:
        n //= p
        j += 1
    return j


def integer_root(n, degree):
    x = 1 << ((n.bit_length()+degree-1)//degree)
    while True:
        y = ((degree-1)*x+n//x**(degree-1))//degree
        if y >= x:
            assert x**degree <= n < (x+1)**degree
            return x
        x = y


def det_mod(rows, p):
    rows = [list(row) for row in rows]
    d = 1
    for i in range(len(rows)):
        k = next((k for k in range(i,len(rows)) if rows[k][i] % p), None)
        if k is None:
            return 0
        if i != k:
            rows[i], rows[k] = rows[k], rows[i]
            d = -d
        pivot = rows[i][i] % p
        d = d*pivot % p
        for k in range(i+1,len(rows)):
            factor = rows[k][i]*pow(pivot,-1,p) % p
            rows[k] = [(u-factor*v) % p for u,v in zip(rows[k],rows[i])]
    return d % p


def determinant():
    b_head, c_head = 3**92378, 3**22610
    a_stock = (b_head-c_head)//2
    s_stock = (b_head+c_head)//2
    alpha, beta = 52*a_stock, 52*s_stock
    assert valuation(a_stock,13) == 1 and s_stock % 13
    axes_raw = (ROOT/"sources"/"2506"/"axes.json").read_bytes()
    saved_hashes = (
        "377ec15ccdd8bcb22be93df46a0e4c71a1b926467e03ea70330ca44d5091715d",
        "c8b967d05e091b3013506d9b094ac76dc764717ea8dd9bb599f608352e1b3544",
    )
    fixtures = json.loads(axes_raw)
    @cache
    def phi(j):
        divisors = {k for k in range(1,isqrt(j)+1) if j%k==0}
        divisors |= {j//k for k in divisors}
        divisor_product = prod(phi(k) for k in sorted(divisors-{j}))
        result, rem = divmod(3**j-1,divisor_product)
        assert not rem
        return result

    for fixture, cap_hash in zip(fixtures,saved_hashes):
        a = int(fixture["a_hex"],16)
        d = fixture["q"]*3**fixture["ell"]*prod(phi(j) for j in fixture["J"])
        b, ra = divmod(a_stock,a)
        t, rd = divmod(s_stock,d)
        assert not ra and not rd
        l, r, m, n = b-13*a, t-13*d, b+13*a, t+13*d
        assert m*m-l*l == alpha and n*n-r*r == beta
        assert (l|r|m|n) % 2 == 0 and l % 13 and (3*l+2*r) % 13 == 0
        sigma = l*l+r*r
        delta, rem = divmod(sigma,26)
        assert not rem and delta > 0
        u = b_head + delta
        assert (u % 64,u % 3) == (27,2) and u*u <= 2*b_head*b_head+25
        assert sha256(format(u,"x").encode()).hexdigest() == fixture["expected_U_hex_sha256"]
        shifts = (0, alpha, -sigma, -sigma-beta)
        vp = sum(valuation(shifts[j]-shifts[i],13)
                 for i in range(4) for j in range(i+1,4))
        assert vp == 7+sum(valuation(u+c,13) for c in (b_head,-b_head,c_head,-c_head))
        height = 1 + integer_root(13**vp*sigma**3//5,10)
        assert 5*(height-1)**10 <= 13**vp*sigma**3 < 5*height**10
        up = 32*(isqrt(sigma//2)//height+1)
        assert sha256(format(up,"x").encode()).hexdigest() == cap_hash
        print("2506 circles and exact height-box control", u % 2**32, vp, cap_hash)

    # Column normalization and combination coefficients give an explicit
    # leading determinant; an address collision gives a zero digit.
    p = 13
    rows = [(1,l,*[pow(l,-r,p) for r in (1,3,5)]) for l in range(1,6)]
    digits = tuple(-pow(256,-1,p)*det_mod(r,p) % p
                   for r in (rows,rows[:4]+rows[3:4]))
    assert digits == (6,0)
    print("2506 unrestricted / repeated unit address leading digits", *digits)


if __name__ == "__main__":
    hole_partitions()
    pell()
    determinant()

