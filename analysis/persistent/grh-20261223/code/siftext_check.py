# Replay from here: TMPDIR="$PWD/.work" python3 -I -B -S code/siftext_check.py
from fractions import Fraction as F
from math import gcd, isqrt, prod
from pathlib import Path


def ceildiv(a, b):
    assert a >= 0 and b > 0
    return (a+b-1)//b


def primes(n):
    s = bytearray([1])*(n+1)
    for p in range(2, isqrt(n)+1):
        if s[p]:
            s[p*p::p] = bytes((n-p*p)//p+1)
    return [p for p in range(3, n+1, 2) if s[p]]


def diagonal():
    # v odd, 3|v, P+(v)<q and q v >= 2^40. All rejection conditions dropped.
    U, scale, n = 8, 1 << 64, 320
    a = [scale] + [0]*n
    groups = {}
    ps = primes((1 << 22)-1)
    for p in ps:
        b = (p**U).bit_length()
        entry = groups.setdefault(-p if p <= 4093 else b, [p, b, 0, 0])
        entry[2] += ceildiv(2*scale, p)
        entry[3] += ceildiv(scale, p*p)
    bound = 0
    for p, b, s, w in groups.values():
        y = [0]*(n+1)
        if p <= 4093:
            if p > 241:
                bound += ceildiv(w*a[n-b], scale)
            y[0] = ceildiv(a[0], p-1)
            for j in range(1, n+1):
                h = max(0, j-b)
                y[j] = ceildiv(a[h]+y[h], p)
            f, r = (4, 3) if p <= 31 else (2, 1)
            a = [(0 if p == 3 else x)+ceildiv(f*z, r) for x, z in zip(a, y)]
        else:
            y[0] = ceildiv(scale*a[0], scale-s)
            for j in range(1, n+1):
                y[j] = a[j]+ceildiv(s*y[max(0, j-b)], scale)
            a = y
            bound += ceildiv(w*a[n-b], scale)
    print("diagonal", "primes", len(ps), "groups", len(groups),
          "upper_1e18", ceildiv(bound*10**18, scale))
    return F(bound, scale)


def small():
    ps = primes(241)

    def factor(n):
        d = {}
        for p in ps:
            if n%p:
                continue
            e = 0
            while n%p == 0:
                n //= p
                e += 1
            d[p] = e
        if n > 1:
            d[n] = 1
        return d

    def i(p):
        return F(4, 3) if p <= 31 else F(2)

    def tilt(p):
        f = i(p)
        r = F(32+p.bit_length()-1 if p != 3 else 66, 32)
        return max(r, F(-(-32*p//(p-f)), 32))

    def val(n):
        return prod(i(p) for p in factor(n))

    def j(e):
        return prod((p/i(p)-1 if a == 1 else F((p-1)*p**(a-1))/i(p))
                    for p, a in factor(e).items())

    def c(p, k):
        return i(p)/p**k * (1+tilt(p)*(k-(i(p)+k-1)/p))

    checks = 0
    for p in ps:
        b, f = tilt(p), i(p)
        assert b*(1-f/p) >= 1 and b*f < p
        for k in range(1, 13):
            assert c(p, k) == f/p**k*(1+sum(
                b*j(p**a)*f/p**a for a in range(1, k+1)))
            assert c(p, k) == f/p**k*(1+b*((1-F(1, p))*(k+F(1, p-1))-f/p))
            checks += 1
    pairs = rows = count = 0
    for q in primes(61):
        if q < 17:
            continue
        v = [x for x in range(3, 2**16//q+1, 6)
             if 2**12 <= q*x < 2**16 and max(factor(x)) < q
             and gcd(2*q*x+1, 5*7*11*13) == 1]
        count += len(v)
        w = {x: F(val(x), x) for x in v}
        a = sum(w[x]*w[y]*gcd(x, y)/val(gcd(x, y)) for x in v for y in v)
        pairs += len(v)**2
        d = {}
        for x in v:
            for e in range(1, x+1):
                if x%e == 0:
                    d.setdefault(e, []).append(x)
        rows += len(d)
        assert a == sum(j(e)*sum(w[x] for x in xs)**2 for e, xs in d.items())
        b = sum(j(e)*sum(w[x] for x in xs if e*e >= x)**2 for e, xs in d.items())
        m = sum(prod(c(p, h) for p, h in factor(x).items()) for x in v)
        D = prod(1+tilt(p)**2*i(p)*(p+1-i(p))/p**2 for p in ps if p < q)
        assert m*m <= a*D and m*m <= 4*b*D
    print("tiny exact", "local", checks, "labels", count, "pairs", pairs, "rows", rows)


def read(name, k):
    out = {}
    root = Path(__file__).resolve().parent/"receipts"
    for line in (root/name).read_text().splitlines():
        a = line.split()
        if not a[0].isdigit():
            continue
        z, price, *bands = map(int, a)
        assert len(bands) == k and price == sum(bands) and z not in out
        out[z] = F(price, 10**18)
    return out


def main():
    small()
    diag = diagonal()
    assert diag < F(29, 100000)
    z = read("siftext.txt", 15)
    cap = read("siftext_cap.txt", 11)
    assert list(z) == [p for p in primes(163) if p >= 7]
    assert list(cap) == [23, 29, 31, 37, 41]
    b = F(101611277229, 10**12)
    print("budget^2 ceiling_1e18", -(-10**18*b*b//1))
    for label, a in [("offdiag163", z[163]-diag), ("blind29", z[29]/4),
                     ("centered_offdiag29", F(511, 512)*z[29]/4-diag),
                     ("cap41", cap[41])]:
        print(label, "lower_1e18", a*10**18//1)
        assert a > b*b
    for p in (23, 163):
        h = isqrt(z[p]*10**36//1)
        print("deletion", p, "fraction_floor_1e9", (1-b*10**18/h)*10**9//1)
    assert 77**6 < 2**38 and 79**6 < 2*77**6
    lo = 2*sum(F(1, (2*t+1)*3**(2*t+1)) for t in range(5))
    assert lo > F(693,1000) and 1/(4*lo) < F(361,1000)
    assert (F(3, 4)+F(1, 2**19))*F(39, 38) < F(77, 100)
    assert (F(1, 2)+F(1, 2**19))*F(39, 38) < F(514, 1000)
    assert (2*F(361, 1000))**2*77 < (38*lo/4)**2
    print("explicit comparisons OK")


if __name__ == "__main__":
    main()
