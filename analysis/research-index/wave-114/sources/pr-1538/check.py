from hashlib import sha256
from math import lcm
from pathlib import Path
from runpy import run_path
import sys

old, trace = sys.argv[1:]
for path, digest in [
    (old, "17cc0683829590fd8f9afe92e7ec4e6ba2f9ed12a6315cdd18be67e2da082e06"),
    (trace, "ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"),
]:
    assert sha256(Path(path).read_bytes()).hexdigest() == digest

v = run_path(old, run_name="__main__")
w = run_path(trace)
R, M, pell = (v[k] for k in ("R", "M", "power"))
assert (R, M) == (w["R"], w["M"])
assert (1, 40, 463, 16, 214832) in v["ROWS"]

ps = (3, 7, 11, 19, 23, 31, 4259, 463)
rows = {}
for p in ps:
    q = p*p
    assert pell(M, q) == (1, 0)
    y, z = pell(2*R, q)
    t = (500*z**4 + 180*z*z) % q
    if p == 463:
        assert (y, z) == (37902, 22284)
        assert (z*z % p, (100*z*z+18) % p, (t+40) % q) == (359,267,p*319)
    if p == 4259:
        assert (2*t+73) % q == p*4017

    g, u = 457**2 % p, 1
    values = []
    while True:
        x = 17*u % p
        values.append((11*x*x + (100*z*z+18)*x - 4) % p)
        u = u*g % p
        if u == 1:
            break
    rows[p] = values

assert tuple(map(len, rows.values())) == (1,3,5,1,11,5,2129,33)
assert lcm(*(len(rows[p]) for p in ps[:-1])) == 351285
assert 2107710 == 6*351285
assert rows[463][1] == 171 and pow(171,231,463) == 462

def passes(a, p):
    f = rows[p][a % len(rows[p])]
    return pow(f, (p-1)//2, p) != p-1

before = [a for a in range(33) if passes(a,7) and passes(a,23)]
after = [a for a in before if passes(a,463)]
assert len(before) == 16 and after == [0,6,7,18,22,28,30]
n5 = sum(passes(a,11) and passes(a,31) for a in range(5))
n2129 = sum(passes(a,4259) for a in range(2129))
assert (len(before)*n5*n2129, len(after)*n5*n2129) == (50736,22197)

control = [rows[p][40 % len(rows[p])] for p in ps]
assert control == [1,4,5,4,12,9,3427,136]
assert all(pow(f,(p-1)//2,p) == 1 for f,p in zip(control,ps))
print("PASS: protected 463 vetoes the entire fixed phase")
