import sys
from fractions import Fraction as F
from hashlib import sha256
from math import isqrt, prod
from pathlib import Path

root = Path(sys.argv[1]).resolve() / "a303656-stage-L20-ranked"

def pin(name, digest):
    raw = (root / name).read_bytes()
    assert sha256(raw).hexdigest() == digest, name
    return raw.decode()

two = pin("replay_L20_two_reservoirs.py",
          "e16c5285fb68f79d4f0ad2c9f7fa7a024298bc8e4d73c93109cf3a5dad2d8063")
source = pin("replay_L20_exact_full_q.py",
             "071d66cde05af6deec21885a75012347fc687df397c8d1b285750700fdc05b60")
cut = two.index("s = source[source.index(")
if "--verify-modulus" in sys.argv[4:]:
    exec(compile(two[:cut], "<frozen modulus receipt>", "exec"), {})
s = two[cut:]

def patch(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new, 1)

bits, ell = 418766661, 837533784
assert ell == 2*(bits+231)
m0 = 216*prod(p for p in range(7,35802,4)
              if all(p%d for d in range(2,isqrt(p)+1)))
assert (2*680*m0).bit_length() == 25820
assert F(ell,8192)-4*25820-400 == -F(1476597,1024)
assert F(ell,1600)-3*25820-400 == F(89119723,200)
spectral = F(3,4)+F(1003,4004)*F(99,100)+F(2,1536)+F(2,2**17)
boundary = 1-F(1,1536)+F(1,2**17)
assert 1-F(1,1600)-spectral == F(28247,447283200)
assert 1-F(1,1600)-boundary == F(181,9830400)
assert 8*(10**27*2**36+288*2**18) < 10**39
c = F(99,100)*F(693147,10**6)*ell
assert c >= 2**29 and F(621,1000)*c > 2**28
d7 = (1+F(20*37**2,9*2**29))*(32+F(240,2**29))*F(50,27)/F(157,50)**2
assert d7 < F(61,10)

patch('"ell = 849346562"', f'"ell = {ell}"')
patch('"assert F(ell, 2**13)-(4*25820+400)==F(1,4096)"',
      '"assert F(ell,1600)>3*25820+400"')
patch('{"bits":423000000}', f'{{"bits":{bits}}}')
slot = 'injection = "    base += "'
old_adapt = "assert F(ell, 2**13) > 4*25820+400"
new_adapt = "assert F(ell,1600)>3*25820+400"
before = "sys.argv = sys.argv[:4]"
adapt = f"s=swap(s,{old_adapt!r},{new_adapt!r})\n"
low = "F(L*2**50,2**13)>4*25820+400"
low_new = "F(L*2**50,1600)>3*25820+400"
old, new = '"4*25820+400")', '"3*25820+400")'
cfg = (
    f"    assert b.count({low!r})==2 and b.count({old!r})==2\n"
    f"    b=b.replace({low!r},{low_new!r}).replace({old!r},{new!r})\n"
)
caller = "    r = edit(replay,"
test = '    assert replay.count("ell(s)/2**13")==2'
call = '    r = edit(replay.replace("ell(s)/2**13","ell(s)/1600"),'
rawline = f"    raw = edit(raw,{caller!r},{test!r}+chr(10)+{call!r})"
patch(slot, (
    f"replace({before!r},{(adapt+before)!r})\n"
    f"line += {cfg!r}\n"
    f"line += f\"    b=swap(b,{{tag2!r}},{{(tag2+chr(10)+{rawline!r})!r}})\\n\"\n"
    + slot
))
patch("(64292381092760,41447562212307)", "(64808659171515,41780397289062)")
patch('("90854873009036294","90818329473230228")',
      '("91804941101385107","91768117852231864")')
exec(compile(s, "<weighted AP replacement>", "exec"),
     {"source": source, "extra": 70862336433948874})
