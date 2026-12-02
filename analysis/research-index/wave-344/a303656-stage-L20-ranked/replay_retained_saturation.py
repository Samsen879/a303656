import sys
from fractions import Fraction as F
from hashlib import sha256
from math import ceil
from pathlib import Path

root = Path(sys.argv[1]).resolve() / "a303656-stage-L20-ranked"

def pin(name, digest):
    raw = (root / name).read_bytes()
    assert sha256(raw).hexdigest() == digest, name
    return raw.decode()

H, Z, T = 25800, 2**26, 2**29
eps = F(27, 10000)
L2, U2 = F(693147, 10**6), F(693148, 10**6)
near_bits = 118823

if "--verify-near" in sys.argv[4:]:
    exact = pin("replay_L20_exact_full_q.py",
                "071d66cde05af6deec21885a75012347fc687df397c8d1b285750700fdc05b60")
    exec(exact.split("q = product(prime_powers(2**26))")[0])
    gcd = bind("gcd", [P, P, P])

    def segment():
        sieve = bytearray(T//2)
        for p in range(3, isqrt(T)+1, 2):
            if not sieve[p//2]:
                i = p*p//2
                sieve[i::p] = b"\1"*((len(sieve)-1-i)//p+1)
        block = []
        for i in range(Z//2, len(sieve)):
            if not sieve[i]:
                block.append(2*i+1)
                if len(block) == 256:
                    yield Integer(prod(block))
                    block.clear()
        if block:
            yield Integer(prod(block))

    prime_product = product(segment())
    r3, r5 = reservoir(3, 27225), reservoir(5, 10000)
    assert tuple(x.bit_length() for x in (prime_product, r3, r5)) == (
        677695000, 357097712, 70580784
    )
    assert op(gcd, prime_product, op(mul, r3, r5)).bit_length() == near_bits

def log_bounds(x):
    y = (x-1)/(x+1)
    low = 2*sum(y**(2*j+1)/(2*j+1) for j in range(16))
    return low, low + 2*y**33/(33*(1-y*y))

assert L2 < log_bounds(F(2))[0] < log_bounds(F(2))[1] < U2
K = 322279758*U2
v_near = F(near_bits, 26*(Z-1))
v_far = F(T,T-1)*(2*eps+(1+eps)*
                  log_bounds(1+K/((1+eps)*T))[1])/(29*L2)
assert ceil((v_near+v_far)*10**12) == 17651397136
assert v_near+v_far < F(19,1000)

lam = F(200,191)
assert F(493,200)**3 < 16 and 2*lam > 1
assert 10**6 < 40*H < 1020**2 and F(91,487)*9 > 1
assert F(9,10)**2+lam*F(1501*1020,4*T)*F(9,10)**3 < 1
assert F(2407,1000) > F(13,10) and F(13,10)**3 > 2

def z_upper(eta):
    left, right = 0, 2**40
    while right-left > 1:
        mid = (left+right)//2
        z = F(mid, 2**40)
        if z*z+eta*z**3 >= 1:
            right = mid
        else:
            left = mid
    return F(right, 2**40)

def price(p, saturate=True):
    z = z_upper(lam*F(1501*160,4*p)) if saturate else 1
    return F(891,3700)*(
        F(66,5*29)*(F(1,1501*H)+F(91,200*873*160)*z)/(p-1)
        + 2*lam*(U2+F(3,29))/(p*(p-1))
    )

step = F(105398740,512)
prices = [T+max(0,(i*step*L2-2*eps*T)/(1+eps)) for i in range(512)]
supplement = ceil(step*sum(price(p) for p in prices)*10**24)
assert supplement == 66715759225497833
assert ceil(step*sum(price(p,False) for p in prices)*10**24) == 66719409384093308
old_affine = 22402026693381137
affine = ceil(F(400,573)*old_affine)
extra = supplement-(old_affine-affine)
assert affine == 15638413049480724
assert 303400698639514451+extra == 363352844221111871

s = pin("replay_L20_weighted_ap.py",
        "d19d0e6d2ba677125224afa07d4897c6c18ea0d90770e0e3c5f1f866bdf1f698")

def patch(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new, 1)

slot = 'patch(slot, ('
terminal = (
    '\n    raw = edit(raw,"F(47,500)*PhiI","F(19,1000)*PhiI")'
    '\n    raw = edit(raw,"Q(47,500)*PhiI","Q(19,1000)*PhiI")'
)
config = ""
for old, new in (
    ("infl = F(943,10000)", "infl = F(19,1000)"),
    ("omega=Q(943,10000)", "omega=Q(19,1000)"),
    ("1-F(592,10000)", "1-F(19,1000)"),
    ("1-Q(592,10000)", "1-Q(19,1000)"),
):
    config += f"    b=swap(b,{old!r},{new!r})\n"
patch(slot, f"rawline += {terminal!r}\ncfg += {config!r}\n"+slot)
patch('"extra": 70862336433948874', f'"extra": {extra}')
patch('("91804941101385107","91768117852231864")',
      '("81668190088043456","81639088196204888")')
exec(compile(s, "<saturation and retained Euler>", "exec"))

