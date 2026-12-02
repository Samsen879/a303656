import sys
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from math import isqrt
from pathlib import Path

H, Z = 27225, 2**26
V, C, lam = 40*H, F(493, 200), F(200, 191)
assert F(39, 25)**2 < C and F(39, 25)*165 > 250
assert V < 10000**2 and F(4, 5)+F(V, Z) < 1
assert F(2, 75)+F(V, Z) < F(9, 200) and F(8, 5)*V < Z
assert 1/(F(199, 250)*F(399, 250))+F(8, 5)*lam < C
assert 2*lam < 3 and F(4, 3)**2*C**3 < F(259, 50)**2
assert F(43, 2)**3 < 10000 and F(259, 50)/F(43, 2) < F(241, 1000)
assert F(241, 1000)**6*V > F(2407, 1000)**6

p, r, k = 67400639, 821959, 20
assert p > Z and 7*H < r < V and r == 19*43261 and r*82 == p-1
for q in (19, 43261, p):
    assert all(q % d for d in range(2, isqrt(q)+1))
for b in (3, 5):
    assert pow(b, r, p) == 1
    assert all(pow(b, r//q, p) != 1 for q in (19, 43261))
lo, hi, scale = 0, 1 << 50, 10**9
while lo+1 < hi:
    mid = (lo+hi)//2
    if k*mid**3 <= r*r*scale**3:
        lo = mid
    else:
        hi = mid
z0, z1 = F(lo, scale), F(hi, scale)
assert C*k*z1+lam*F(r*r, p)*k < r

def dimensions(shift):
    a = (F(4, 5)*z0+shift)//1
    m = (F(8, 5)*z0)//1
    assert a == (F(4, 5)*z1+shift)//1 and m == (F(8, 5)*z1)//1
    b = r//a
    return a, b, m, a-1+r*(b-1)

assert dimensions(0) == (2586, 317, 5172, 259741629)
assert dimensions(F(r*r, p)) == (12609, 65, 5172, 52617984)
u, counts = 1, Counter()
for _ in range(1, r):
    u = u*3 % p
    counts[pow(u-1, r, p)] += 1
assert (len(counts), max(counts.values())) == (82, 10214)
assert sum(sorted(counts.values(), reverse=True)[:20]) == 202698
assert sum(c*c for c in counts.values()) == 8239835514

def swap(s, old, new):
    assert s.count(old) == 1, old
    return s.replace(old, new, 1)

path = Path(sys.argv[1]).resolve() / "a303656-stage-L20-ranked/replay_L20_several_cosets.py"
raw = path.read_bytes()
assert sha256(raw).hexdigest() == (
    "f00231f07fe62fda9faeeec13d8f329479569e99b4a87eef8a515eb1268a5263"
)
s = raw.decode()
for old, new in (
    ("296393318913945052", "272299321605990201"),
    ("""(610412199560590,187354981059239,80323211936589,
        0,0,0,16054912836514,10711199977306,7410107674759,125113924325)""",
     """(610412199560590,187354981059239,80323211936589,
        41049692460544,23307534609410,14299071137829,
        9299640517512,6331523146931,4460074628856,76708863378)"""),
    ("295480927186975730", "271322406968069323"),
    ("327559218858420858", "303400698639514451"),
    ("row=gm*(w-w*w/2+w*w*w/3)*vh",
     "vh=min(vh,F(241*N,2407*isqrt(h*N*N)))\n"
     "            row=gm*(w-w*w/2+w*w*w/3)*vh"),
    ("""return max(F(240,2407)/root(x,2)[t],1/root(dom*dom,3)[t])
        return 1/root(x*x,3)[t]""",
     """old=max(F(240,2407)/root(x,2)[t],1/root(dom*dom,3)[t])
        else:
            old=1/root(x*x,3)[t]
        return min(old,F(241,2407)/root(x,2)[t])"""),
):
    s = swap(s, old, new)

paid = '("71993296574051809","71961178851412779")'
if "early" in sys.argv[4:]:
    ell = 251*2**22
    c0 = F(693147, 10**6)*ell
    assert c0/2-F(1003,1000)*Z-F(29658580089,100)-230*F(7,10) > 900000
    assert F(ell, 2**13) > 4*25820+400
    assert F(99, 100)*c0 >= 2**29 and F(621, 1000)*F(99, 100)*c0 > 2**28
    base = """    assert b.count("F(1,1048576)")==2
    b=b.replace("F(1,1048576)","F(251,268435456)")
    b=swap(b,'"1/1048576"','"251/268435456"')
    b=swap(b,"8234311","900000")
    b=swap(b,"(56100970643092,36166707939866)","(56744262141173,36581425812560)")
"""
    bmark = '    return swap(b, "assert v[-1]+1==NEWPAID[L]",'
    old = 'zip(("t3", "t5"), R)'
    new = 'zip(("t3", "t5"), (F(0), F(0)))'
    proj = f"src=swap(src,{old!r},{new!r})\n"
    hook = 'return swap(s,last,'
    inject = f"s=swap(s,{bmark!r},{(base+bmark)!r})\n"
    inject += f"s=swap(s,{hook!r},{(hook+repr(proj)+'+')!r})\n"
    slot = 'slot = "s = swap(s,step,add+step)"'
    s = swap(s, slot, f"extra+={('patch+='+repr(inject)+chr(10))!r}\n"+slot)
    paid = '("73065207732379122","73032740681268712")'
s = swap(s, '("73652879513998205","73620761791359174")', paid)
exec(compile(s, "<adaptive-coset replay>", "exec"), {"__name__": "audit"})
