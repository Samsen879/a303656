# Replay here: TMPDIR="$PWD/.work" python3 -I -B -S code/siftreal_partition.py
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

X = 118000
Y = 2**17
S = 1 << 64
DEC = 10**18
BUDGET = 101611277229**2
FILTER = (5, 7, 11, 13, 17, 19, 23)


def ceil(x):
    return -(-x.numerator//x.denominator)


def up8(n, d):
    a = isqrt(isqrt(isqrt(n*S**8//d)))+1
    assert (a-1)**8*d <= n*S**8 < a**8*d
    return F(a, S)


def gen(p, z):
    i = F(4, 3) if p <= 31 else F(2)
    B = F(max(ceil(32*p/(p-i)), 66 if p == 3 else 31+p.bit_length()), 32)
    t = z/(p-z)
    C = int(p != 3)+i*t*(1+B*(1-i/p+(1-F(1, p))*t))
    D = 1+B**2*i*(p+1-i)/p**2
    return C, D


def localcheck():
    for p in [3, 5, 17, 31, 37, 101]:
        i = F(4, 3) if p <= 31 else F(2)
        C, D = gen(p, F(1))
        assert C > 0 and D > 1
        start = int(p == 3)
        exact = i*(p+1)/(p-1)**2 if start else 1+i*(3*p-1)/(p-1)**2
        t = F(0)
        for a in range(start, 13):
            for b in range(start, 13):
                J = p**min(a, b)/(i if min(a, b) else F(1))
                t += (i if a else 1)*(i if b else 1)*J/(p**(a+b))
        assert 0 < exact-t < F(1, 10000)


def main():
    localcheck()
    table = bytearray(Y)
    a = ceil(F(4*S, 3))
    c = d = rankin = S
    rho = {l: [0]*l for l in FILTER}
    loc = {}
    weight = upper = n = 0
    for p in range(3, Y, 2):
        if table[p]:
            continue
        for v in range(p*p, Y, 2*p):
            table[v] = 1
        if p != 3:
            i = F(4, 3) if p <= 31 else F(2)
            a = ceil(a*(1+i*(3*p-1)/(p-1)**2))
        if p <= X:
            C, D = gen(p, F(1))
            c = int(c*C)
            d = ceil(d*D)
            rankin = ceil(rankin*gen(p, up8(1, p))[0])
            if p in rho:
                loc[p] = C
        else:
            n += 1
            z = S//(p*p)
            weight += z
            upper += ceil(F(S, (p-1)**2))
            for l in FILTER:
                rho[l][p%l] += z
    ok = 1-sum(max(v)/(weight*loc[l]) for l, v in rho.items())
    assert ok > 0
    trunc = ceil(rankin*up8(2**40, X))
    remain = int(c*ok)-trunc
    assert remain > 0
    lower_price = weight*remain**2*DEC//(d*S*S)
    upper_price = ceil(F(a*upper*DEC, S*S))
    print("split", X, "end", Y, "primes", n, "unit", S)
    print("weight", weight, "maxclasses", *(max(rho[l]) for l in FILTER))
    print("c_down", c, "D_up", d, "tail_up", trunc, "remain_down", remain)
    print("old_table_slice_down", lower_price, "actual_slice_up", upper_price)

    old = {}
    for row in (Path(__file__).resolve().parent/"receipts"/"bridgesift.txt").read_text().splitlines():
        fields = row.split()
        if fields[0].isdigit():
            old[int(fields[1])] = int(fields[-1])
    after = sum(v for b, v in old.items() if b > Y)
    assert sum(v for b, v in old.items() if b > 9973) == 33673178319733564
    original = old[65536]+old[131072]
    assert original*10**6 > BUDGET
    print("32768 131072 old", original)
    x = 9973
    print("payment blocks x y price spare_floor")
    for y, v in [(16384, old[16384]), (32768, old[32768]),
                 (X, original-lower_price), (2**24, after+upper_price)]:
        assert 0 < v*10**6 < BUDGET
        print(x, y, v, BUDGET//10**6-v)
        x = y


if __name__ == "__main__":
    main()
