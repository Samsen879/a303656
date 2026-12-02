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
source = raw.decode()
defs, marker, _ = source.partition("q = product(prime_powers(2**26))")
assert marker
exec(defs)
divexact = bind("divexact", [P, P, P])
gcd = bind("gcd", [P, P, P])
cmp_ui = bind("cmp_ui", [P, c_ulong], c_int)
mod_ui = bind("fdiv_ui", [P, c_ulong], c_ulong)

def strip(value, support):
    steps = []
    while True:
        d = op(gcd, value, support)
        if cmp_ui(byref(d.z), 1) == 0:
            return value, tuple(steps)
        steps.append(d.bit_length())
        value = op(divexact, value, d)

def bands(base, low, high):
    proper = [[] for _ in range(high+1)]
    for d in range(1, high//2+1):
        for n in range(2*d, high+1, d):
            proper[n].append(d)
    phi = [1]*(high+1)
    power = 1
    for n in range(1, high+1):
        power *= base
        phi[n], rem = divmod(power-1, prod(phi[d] for d in proper[n]))
        assert rem == 0
    return tuple(product(Integer(x) for x in row)
                 for row in (phi[1:low+1], phi[low+1:]))

H, T = 25800, 2**29
lo3, d3 = bands(3, H, 27225)
lo5, d5 = bands(5, 1500, 10000)
assert tuple(x.bit_length() for x in (lo3, d3, lo5, d5)) == (
    320691135, 36406578, 1588623, 68992162
)
D = op(lcm, d3, d5)
r, g3 = strip(D, lo3)
r, g5 = strip(r, lo5)
assert (D.bit_length(), r.bit_length(), g3, g5) == (
    105397943, 105365324, (32509,), (111,)
)
qT = product(prime_powers(T))
R, gt = strip(r, qT)
assert (qT.bit_length(), R.bit_length(), gt) == (774535279, 105228126, (137198,))

for p, a, b, qa, qb, removed in (
    (560232823, 25878, 560232822, (2,3,19,227), (2,3,19,227,21649), True),
    (538421251, 179473750, 3625, (2,5,29,4951), (5,29), True),
    (92993431, 25810, 15498905, (2,5,29,89), (5,29,89,1201), False),
):
    assert p % 4 == 3 and all(p % i for i in range(2, isqrt(p)+1))
    for base, k, primes in ((3, a, qa), (5, b, qb)):
        n = k
        for v in primes:
            assert all(v % i for i in range(2, isqrt(v)+1))
            while n % v == 0:
                n //= v
        assert n == 1 and pow(base, k, p) == 1
        assert all(pow(base, k//v, p) != 1 for v in primes)
    assert (mod_ui(byref(R.z), p) == 0) == removed

assert 523994786-R.bit_length()+1 == 418766661 < 423000000
ell = 849346562
assert F(ell, 8192)-(4*25820+400) == F(1,4096)
assert 873**3 < H**2 and 160**2 < H and F(493,200)*H > 250**2
assert F(57,5)**3 < 1501 and F(259,50)/F(57,5) < F(91,200)
assert F(487,200)**6 < F(91,200)**6*40*H and 40*H < 1501**2
assert F(4,5*29)+F(40*H,T) < F(9,200)
assert F(1099,1000)+F(21056,H) < 2
ln2_upper = F(693148,10**6)
assert 2*sum(F(1,(2*j+1)*3**(2*j+1)) for j in range(8))+F(
    9,4*17*3**17
) < ln2_upper
assert sum(F(51,5)**j/factorial(j) for j in range(41)) > H
norm = F(891,3700)*(
    F(66,5)*(F(1,H*1501)+F(91,200*873*160))
    + 3*(29*ln2_upper+3)/T
)
extra = ceil(F(d3.bit_length()+d5.bit_length(),29)*norm/(T-1)*10**24)
assert extra == 70862336433948874

s = source[source.index("import sys\nfrom fractions"):]

def replace(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new, 1)

replace("ell = 2*(bits+231)", "ell = 849346562")
replace("assert ell < 250*2**22 and 249*2**21 < bits-1",
        "assert ell//2 > bits+230")
replace("assert F(ell, 2**13)-(4*25820+400) == F(99321737, 4096)",
        "assert F(ell, 2**13)-(4*25820+400)==F(1,4096)")
replace(' == F(693147,10**6)")', ' > 0")')
slot = 's = swap(s, "(56744262141173,36581425812560)"'
bmark, hook = "    bmark = ", "asymmetric="
old = "scalers(NEWPAID[L],NEWPAY[L])"
new = f"scalers(NEWPAID[L]+{extra},NEWPAY[L])"
edit = f"edit({old!r},{new!r})\n"
tag = """    raw=edit(raw,'"assert c>=2**55 and a>b>Z"','"assert c>=2**29 and a>b>Z"')"""
tag2 = tag + '\n    raw = edit(raw,"F(1,27226)","F(1,25801)")'
line = (
    f"    b=swap(b,{hook!r},{(edit+hook)!r})\n"
    f"    b=swap(b,{tag!r},{tag2!r})\n"
)
injection = "    base += " + repr(line) + "\n" + bmark
replace(slot, f"s = swap(s,{bmark!r},{injection!r})\n" + slot)
replace("(56893936708614,36677918196458)", "(64292381092760,41447562212307)")
replace('("73308707369706295","73276159105366689")',
        '("90854873009036294","90818329473230228")')
exec(compile(s, "<two-reservoir thinning>", "exec"), {"bits":423000000})
