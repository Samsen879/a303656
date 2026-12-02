import sys
from ctypes import c_ulong
from fractions import Fraction as F
from hashlib import sha256
from math import ceil, factorial, isqrt
from pathlib import Path

path = Path(sys.argv[1]).resolve() / "a303656-stage-L20-ranked/replay_L20_exact_full_q.py"
raw = path.read_bytes()
assert sha256(raw).hexdigest() == (
    "071d66cde05af6deec21885a75012347fc687df397c8d1b285750700fdc05b60"
)
src = raw.decode()
defs, mark, _ = src.partition("q = product(prime_powers(2**26))")
assert mark
exec(defs)
divexact = bind("divexact", [P, P, P])
gcd = bind("gcd", [P, P, P])
cmp_ui = bind("cmp_ui", [P, c_ulong], c_int)
cmp = bind("cmp", [P, P], c_int)
mod_ui = bind("fdiv_ui", [P, c_ulong], c_ulong)

def strip(value, support):
    steps = []
    while True:
        d = op(gcd, value, support)
        if cmp_ui(byref(d.z), 1) == 0:
            return value, tuple(steps)
        steps.append(d.bit_length())
        value = op(divexact, value, d)

def mobius_band(base, high, low):
    mu = [1]*(high+1)
    composite = bytearray(high+1)
    for p in range(2, high+1):
        if composite[p]:
            continue
        composite[p::p] = b"\1"*(high//p)
        for n in range(p, high+1, p):
            mu[n] *= -1
        for n in range(p*p, high+1, p*p):
            mu[n] = 0
    mu[0] = 0
    for n in range(2, high+1):
        mu[n] += mu[n-1]
    weights = [(d, mu[high//d]-mu[low//d]) for d in range(1, high+1)]
    pos = product(Integer((base**d-1)**v) for d, v in weights if v > 0)
    neg = product(Integer((base**d-1)**(-v)) for d, v in weights if v < 0)
    return op(divexact, pos, neg)

H, T = 27225, 2**28
r3 = reservoir(3, H)
small5 = reservoir(5, 9000)
D = op(divexact, reservoir(5, 10000), small5)
assert (r3.bit_length(), D.bit_length()) == (357097712, 13411390)
if "--mobius" in sys.argv[4:]:
    for x, base, hi, lo in ((D, 5, 10000, 9000), (r3, 3, H, 0)):
        y = mobius_band(base, hi, lo)
        assert cmp(byref(x.z), byref(y.z)) == 0

d, g3 = strip(D, r3)
d, g5 = strip(d, small5)
qt = product(prime_powers(T))
R, gt = strip(d, qt)
assert (qt.bit_length(), R.bit_length(), g3, g5, gt) == (
    387272489, 13395334, (2943,), (), (13114,)
)

# Native inert controls above and below the protected-prime cutoff.
for p, a, b, qa, qb, removed in (
    (285529759, 95176586, 9937, (2, 19, 523, 4789), (19, 523), True),
    (67516079, 33758039, 9151, (7, 17, 31, 9151), (9151,), False),
):
    assert p % 4 == 3 and all(p % i for i in range(2, isqrt(p)+1))
    for base, order, primes in ((3, a, qa), (5, b, qb)):
        n = order
        for v in primes:
            assert all(v % i for i in range(2, isqrt(v)+1))
            while n % v == 0:
                n //= v
        assert n == 1 and pow(base, order, p) == 1
        assert all(pow(base, order//v, p) != 1 for v in primes)
    assert a > H and 9000 < b <= 10000
    assert (mod_ui(byref(R.z), p) == 0) == removed

bits = 523994786-R.bit_length()+1
ell = 2*(bits+231)
assert (bits, ell) == (510599453, 1021199368)
assert F(ell, 8192)-(4*25820+400) == F(21481601, 1024)
assert 904**3 < H**2 and 165**2 == H
assert sum(F(11**j, factorial(j)) for j in range(41)) > H+13625
ln2_upper = F(693148, 10**6)
assert 2*sum(F(1, (2*j+1)*3**(2*j+1)) for j in range(8)) + F(
    9, 4*17*3**17
) < ln2_upper
assert F(104, 5)**3 < 9001 and F(259, 50)/F(104, 5) < F(1, 4)
assert F(487, 200)**6 < F(1, 4)**6*40*H
norm = F(891, 3700)*(
    (11+F(137, 100))*(F(1, H*9001)+F(1, 4*904*165))
    + 3*(28*ln2_upper+F(13625, T)+F(137, 100))/T
)
extra = ceil(F(R.bit_length(), 28)*norm/(T-1)*10**24)
assert extra == 9019253511962215

s = src[src.index("import sys\nfrom fractions"):]

def replace(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new, 1)

replace("assert ell < 250*2**22 and 249*2**21 < bits-1",
        "assert ell//2 > bits+230")
replace("assert F(ell, 2**13)-(4*25820+400) == F(99321737, 4096)",
        "assert F(ell, 2**13)-(4*25820+400)==F(21481601,1024)")
slot = 's = swap(s, "(56744262141173,36581425812560)"'
bmark, hook = "    bmark = ", "asymmetric="
old = "scalers(NEWPAID[L],NEWPAY[L])"
new = f"scalers(NEWPAID[L]+{extra},NEWPAY[L])"
edit = f"edit({old!r},{new!r})\n"
line = f"    b=swap(b,{hook!r},{(edit+hook)!r})\n"
injection = "    base += " + repr(line) + "\n" + bmark
replace(slot, f"s = swap(s,{bmark!r},{injection!r})\n" + slot)
replace("(56893936708614,36677918196458)", "(57754668166629,37232815745083)")
replace('("73308707369706295","73276159105366689")',
        '("75340392234590825","75307377412945921")')
exec(compile(s, "<whole-prime thinning>", "exec"), {"bits": bits})
