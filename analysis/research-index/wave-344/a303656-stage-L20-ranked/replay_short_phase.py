# python3 -I -B - . full hex < replay.py
import sys
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import floor, isqrt
from pathlib import Path

ell, qbits = 584240000, 292119629
lo, hi = F(693147, 10**6), F(693148, 10**6)
c = F(99, 100) * lo * ell
assert 2**28 < c and F(621, 1000)*c > 5*2**25+16
assert F(621, 1000)*F(99, 100)*hi*ell < 2**28
assert F(91, 100)*c-16 > 6*2**25
assert F(ell, 1600)-3*25820-400 == 287290
errors = (4+22+25820+60000000+50000000-ell//2,
          73+(50000000-60000000)//2,
          22+32+384928028-ell, 3+22+qbits-ell//2)
assert errors == (-182094154, -4999927, -199311918, -346)

X, q = F(443, 4), 8
labels = [3**u+5**v for u, v in product(range(4), range(3))]
N, K = floor(2*X)-floor(X), len(labels)
assert N == 111 and N-X == F(1, 4)
assert labels.count(28) == 2 and max(labels) < X/2 and q*q < X
physical, modular = [0]*q, [0]*q
for s in labels:
    assert floor(2*X-s)-floor(X-s) == N
    z = isqrt(floor(2*X-s))
    for u, v in product(range(-z, z+1), repeat=2):
        n = u*u+v*v+s
        if X < n <= 2*X:
            physical[n % q] += 1
    for u, v in product(range(q), repeat=2):
        modular[(u*u+v*v+s) % q] += 1
test = [(1,0),(0,1),(-1,0),(0,1),(0,-1),(1,0),(-1,0),(0,1)]
def pair(counts):
    return tuple(sum(x*f[i] for x, f in zip(counts, test)) for i in (0, 1))
T, U = pair(physical), pair(modular)
assert (T, U) == ((-8, 988), (-16, 176))
assert (X/N-1)*U[0] != 0
for pi in (F(157,50), F(22,7)):  # Squared error is convex in 1/pi.
    err = sum((F(t,1)/(pi*K*X)-F(u,K*q*q))**2 for t,u in zip(T,U))
    assert err < 25*q*q/X

path = Path(sys.argv[1]).resolve()/"a303656-stage-L20-ranked/replay_extra_band.py"
raw = path.read_bytes()
assert sha256(raw).hexdigest() == (
    "4b8ccfa0fa72a03f1f329350a1894ebe861f8e328c7bfaba52b28f6f12f54355")
s = raw.decode()

def swap(source, old, new):
    assert source.count(old) == 1, old
    return source.replace(old, new, 1)

s = swap(s, "ell = 2*(bits+231)", f"ell = {ell}")
s = swap(s, "assert ell == 769856518", f"assert ell//2 > {qbits}+230")
s = swap(s, 'f"bits, ell = {bits}, {ell}"', f'f"bits, ell = {qbits}, {{ell}}"')
s = swap(s, "assert F(ell,1600)-3*25820-400 == F(322640259,800)",
         "assert F(ell,1600)-3*25820-400 == 287290")
s = swap(s, "\nassert F(621,1000)*c > 2**28\n",
         "\nassert F(621,1000)*c > 5*2**25+16\n")
s = swap(s, '"assert 2**28 <= c < 2**29 and F(621,1000)*c > 2**28"',
         '"assert 2**28 <= c < 2**29 and F(621,1000)*c > 5*2**25+16"')
old = "F(621, 1000)*F(99, 100)*c0 > 2**28"
new = old.replace("2**28", "5*2**25+16")
line = f"s=swap(s,{old!r},{new!r})\n"
s = swap(s, "raw_lines = (", f"ap_line += {line!r}\nraw_lines = (")
s = swap(s, "(68020556200317,43851050408272)", "(79841520354312,51471832565546)")
s = swap(s, '("87737726172735720","87707221686204865")',
         '("108525134425997140","108489492684870818")')
exec(compile(s, "<two-length phase and conductor split>", "exec"))

