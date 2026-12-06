import sys
from ctypes import c_ulong
from fractions import Fraction as F
from hashlib import sha256
from math import ceil, factorial
from pathlib import Path

root = Path(sys.argv[1]).resolve() / "a303656-stage-L20-ranked"

def pin(name, digest):
    raw = (root / name).read_bytes()
    assert sha256(raw).hexdigest() == digest, name
    return raw.decode()

H, T = 24400, 2**29
band_bits, removed_bits = 33859934, 33838634

if "--verify-band" in sys.argv[4:]:
    exact = pin("replay_L20_exact_full_q.py",
                "071d66cde05af6deec21885a75012347fc687df397c8d1b285750700fdc05b60")
    exec(exact.split("q = product(prime_powers(2**26))")[0])
    divexact = bind("divexact", [P, P, P])
    gcd = bind("gcd", [P, P, P])
    cmp = bind("cmp", [P, P], c_int)
    cmp_ui = bind("cmp_ui", [P, c_ulong], c_int)

    def strip(value, support):
        steps = []
        while True:
            d = op(gcd, value, support)
            if cmp_ui(byref(d.z), 1) == 0:
                return value, tuple(steps)
            steps.append(d.bit_length())
            value = op(divexact, value, d)

    top = 25800
    proper = [[] for _ in range(top+1)]
    for d in range(1, top//2+1):
        for n in range(2*d, top+1, d):
            proper[n].append(d)
    phi = [1]*(top+1)
    power = 1
    for n in range(1, top+1):
        power *= 3
        phi[n], rem = divmod(power-1, prod(phi[d] for d in proper[n]))
        assert rem == 0
    low3 = product(Integer(x) for x in phi[1:H+1])
    band = product(Integer(x) for x in phi[H+1:])
    assert (low3.bit_length(), band.bit_length()) == (286831201, band_bits)

    mu = [1]*(top+1)
    composite = bytearray(top+1)
    for p in range(2, top+1):
        if composite[p]:
            continue
        composite[p::p] = b"\1"*(top//p)
        for n in range(p, top+1, p):
            mu[n] *= -1
        for n in range(p*p, top+1, p*p):
            mu[n] = 0
    mu[0] = 0
    for n in range(2, top+1):
        mu[n] += mu[n-1]
    weights = [(d, mu[top//d]-mu[H//d]) for d in range(1, top+1)]
    num = product(Integer((3**d-1)**w) for d,w in weights if w > 0)
    den = product(Integer((3**d-1)**(-w)) for d,w in weights if w < 0)
    mobius_band = op(divexact, num, den)
    assert cmp(byref(mobius_band.z), byref(band.z)) == 0
    full5 = reservoir(5, 10000)
    assert full5.bit_length() == 70580784
    r, g3 = strip(band, low3)
    r, g5 = strip(r, full5)
    assert (r.bit_length(), g3, g5) == (33859145, (14,), (777,))
    qt = product(prime_powers(T))
    r, gt = strip(r, qt)
    assert (qt.bit_length(), r.bit_length(), gt) == (
        774535279, removed_bits, (20511,)
    )

lam, C, V = F(200,191), F(493,200), 48*H
lo, hi, eps = F(693147,10**6), F(693148,10**6), F(27,10000)
assert H > 29**3 and V < 1100**2 and C*H > 200**2 and C**3 < 16
assert F(4,5*29)+F(V,T) < F(9,200)
assert 1/(F(159,200)*F(319,200))+F(8,5)*lam < C
assert F(43,2)**3 < 10001 and F(259,50)/F(43,2) < F(241,1000)
assert F(102,10)**6 < V and F(241,2435)*F(102,10)*F(995,1000) > 1
assert F(995,1000)**2+lam*F(10001*1100,4*T)*F(995,1000)**3 < 1
assert F(1099,1000)+F(21056,H) < 2
assert sum(F(51,5)**j/factorial(j) for j in range(41)) > H
e_upper = sum(F(1,factorial(j)) for j in range(9))+F(10,9*factorial(9))
assert e_upper**10 < H and 841**3 < H**2 and 156**2 < H

def z_upper(eta):
    left, right = 0, 2**40
    while right-left > 1:
        mid = (left+right)//2
        z = F(mid,2**40)
        if z*z+eta*z**3 >= 1:
            right = mid
        else:
            left = mid
    return F(right,2**40)

def price(p):
    z = z_upper(lam*F(10001*156,4*p))
    return F(891,3700)*(
        F(66,5*29)*(F(1,10001*H)+F(241,1000*841*156)*z)/(p-1)
        +2*lam*(hi+F(3,29))/(p*(p-1))
    )

step = F(band_bits,512)
add = ceil(step*sum(price(T+max(0,(i*step*lo-2*eps*T)/(1+eps)))
                    for i in range(512))*10**24)
assert add == 12560791574484172
assert 363352844221111871+add == 375913635795596043

bits = 418766661-removed_bits+1
ell = 2*(bits+231)
assert ell == 769856518
assert F(ell,1600)-3*25820-400 == F(322640259,800)
c = F(99,100)*lo*ell
assert 2**28 < c < F(99,100)*hi*ell < 2**29
assert F(621,1000)*c > 2**28
assert (1+F(20*37**2,9*2**28))*(32+F(240,2**28))*F(50,27)/F(157,50)**2 < F(61,10)

rs = pin("replay_retained_saturation.py",
         "df0fd6940c7c22a7e6c77f66d01795818cbfe1d1ff63d12fca587383fd69635e")

def swap(s, old, new):
    assert s.count(old) == 1, old
    return s.replace(old, new, 1)

edits = (
    ("bits, ell = 418766661, 837533784", f"bits, ell = {bits}, {ell}"),
    ("assert ell == 2*(bits+231)", "assert ell//2 > bits+230"),
    ("assert F(ell,8192)-4*25820-400 == -F(1476597,1024)",
     "assert F(ell,8192)<4*25820+400"),
    ("assert F(ell,1600)-3*25820-400 == F(89119723,200)",
     "assert F(ell,1600)>3*25820+400"),
    ("assert c >= 2**29 and F(621,1000)*c > 2**28",
     "assert 2**28 <= c < 2**29 and F(621,1000)*c > 2**28"),
    ("9*2**29","9*2**28"), ("240,2**29","240,2**28"),
    ("(64808659171515,41780397289062)", "(68020556200317,43851050408272)"),
)
slot = "slot = 'patch(slot, ('"
rs = swap(rs, slot, "".join(f"patch({a!r},{b!r})\n" for a,b in edits)+slot)
prefix = "assert F(99, 100)*c0 >= 2**29 and"
ap_line = f"s=swap(s,{prefix!r},{prefix.replace('29','28')!r})\n"
raw_lines = (
    '\n    raw = edit(raw,"assert c>=2**29 and a>b>Z","assert c>=2**28 and a>b>Z")'
    '\n    raw = edit(raw,"F(1,25801)","F(1,24401)")'
)
guard = "assert c>=2**29 and F(621,1000)*c>Z"
config = "".join(f"    b=swap(b,{a!r},{b!r})\n" for a,b in (
    (guard,guard.replace("29","28")), ("9*2**29","9*2**28"), ("240,2**29","240,2**28")
))
pos = 'patch(slot, f"rawline'
rs = swap(rs,pos,
          f"patch(slot, 'adapt += '+{repr(ap_line)!r}+chr(10)"
          f"+'rawline += '+{repr(raw_lines)!r}+chr(10)+slot)\n"
          f"config += {config!r}\n"+pos)
rs = swap(rs, """f'"extra": {extra}'""", f"""f'"extra": {{extra+{add}}}'""")
rs = swap(rs, '("81668190088043456","81639088196204888")',
              '("87737726172735720","87707221686204865")')
exec(compile(rs,"<additional protected base-3 band>","exec"))

