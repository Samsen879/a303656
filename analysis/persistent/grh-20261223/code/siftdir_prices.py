# Replay from here: TMPDIR="$PWD/.work" python3 -I -B -S code/siftdir_prices.py
from fractions import Fraction as F
from math import ceil, floor, isqrt
from pathlib import Path


def read(name):
    return [row.split() for row in Path("code/receipts/"+name).read_text().splitlines()]


u = 10**18
M = read("siftdir.txt")
V = read("siftdir_var.txt")
A = F(74415236937793817, u)
b = F('.101611277229')
amt = lambda r: F(int(r), u)
diag, = [amt(r[1]) for r in M if r[0] == 'diag_mu']
mixed, = [[amt(t) for t in r[1:]] for r in V if r[0] == 'mixed_per_K']
means = {int(r[1]): [amt(t) for t in r[2:]] for r in M if r[0] == 'mean'}
low = {int(r[1]): amt(r[2]) for r in M if r[0] == 'J'}
v = {int(r[1]): [amt(t) for t in r[3:]] for r in V if r[0] == 'upper'}
eps = {int(r[1]): F(int(r[2]), 10**5) for r in V if r[0] == 'upper'}
assert set(v) == set(means) == set(eps) == {256, 1024, 4096, 16384}
for k in sorted(v):
    assert v[k][0] <= v[k][1] <= v[k][2] <= v[k][3]
    n = means[k][1]+v[k][2]
    z = isqrt((10**24*n.numerator-1)//n.denominator)+1
    assert b**2 > n and (z-1)**2 < 10**24*n <= z*z
    print('nonzero', k, ceil(n*u), z, floor((b*b-n)*u))
assert v[16384][3] > b*b


def row(which, k, B, H, t):
    beta = F(1, H)
    delta = (1-beta)/t
    upper = (1-beta)*(low[B]+diag)+beta*A
    if which != "zero":
        j = ["res", "mid", "all"].index(which)
        upper += means[k][0]+v[k][j]+min(mixed[0]*k, mixed[1]*k+max(0, eps[k]-beta)*A)
    density = upper+delta*(A-low[B])
    assert upper < density < b*b
    print("payment", which, k, B, H, t, ceil(upper*u), floor((b*b-upper)*u),
          ceil(density*u), floor((b*b-density)*u))


for args in [
    ("zero", 0, 25, 9, 169),
    ("all", 256, 9, 9, 169),
    ("all", 1024, 55, 11, 169),
    ("all", 4096, 55, 15, 121),
    ("all", 4096, 55, 23, 32),
    ("all", 4096, 55, 97, 16),
    ("all", 4096, 255, 21, 225),
    ("all", 4096, 1023, 97, 169),
    ("res", 16384, 55, 97, 169),
]:
    row(*args)

data = read("siftdir_real.txt")
for tag in ('table', 'pairs', 'center'):
    a = [tuple(map(int, x[2:])) for x in data if x[0] == tag]
    print("sample", tag, *map(sum, zip(*a)))
