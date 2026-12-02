import builtins
import sys
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from math import floor, isqrt
from pathlib import Path

root = Path(sys.argv[1]).resolve()
stage = root / "a303656-stage-L20-ranked"

def pin(path, digest):
    raw = path.read_bytes()
    assert sha256(raw).hexdigest() == digest
    return raw.decode()

def edit(source, old, new):
    assert source.count(old) == 1, old
    return source.replace(old, new)

logs = {}
exec(pin(root / "a303656-codex-audit/updates/wave-309/sources/2458/guards.py",
         "93b950853e110326211bdaba0c08620b9998d8bd118aca83004cc3a02a6aa706"), logs)

rank = pin(stage / "replay_L20_ranked.py",
           "dc6e8853c16b259d6991399e4e6401c7522485ff5f6d58c168019becc5ecd7b5")
rank = edit(rank, "    M,T,mass8 = F(0),F(0),F(0)",
            "    M,T,mass8 = F(0),F(0),F(0)\n    atoms=[]")
rank = edit(rank, "                T += (new-mass)*F(K*Z,s)",
            "                T += (new-mass)*F(K*Z,s)\n"
            "                if new>mass:\n"
            "                    atoms.append((j,g,F(K*Z,s),new-mass))")
rank = edit(rank, "    return (M,T),mass8", "    return (M,T),mass8,atoms")
ns = {"__name__": "audit"}
exec(rank, ns)

c0 = F(99,100)*F(693147,10**6)*79000000
factor8 = F(1,2)+F(1,2**50)
clip_saving, centered_saving = F(0), F(0)
for base, ratio, transient, expected in (
    (3,F(91,100),16,8328), (5,F(621,1000),11,7805),
):
    A = c0*ratio
    row, _, atoms = ns["ranked_axis"](
        logs["ln"], ns["PANEL"], base, ns["C0"]*ratio)
    assert len(atoms) == expected
    assert (sum(m for j,g,x,m in atoms),
            sum(x*m for j,g,x,m in atoms)) == row
    for j,g,x,m in atoms:
        w = factor8 if j == 2 else 1
        tau = transient if g else 0
        linear = x/(4*A*A)
        clipped = min(linear,1/A)
        first = max(F(0),1/A-(1-F(tau)/A)**2/x)
        centered = min(linear,max(first,F(7,40)/A))
        assert 0 <= centered <= clipped <= linear
        clip_saving += 2*m*w*(linear-clipped)
        centered_saving += 2*m*w*(clipped-centered)

assert floor(10**18*clip_saving) == 897124164086
assert floor(10**18*centered_saving) == 36032180710
refund = floor(10**18*(clip_saving+centered_saving))
assert refund == 933156344796

Z,p,L = 2**26,67108837,33683213
k = p-1
assert p < Z < 4*p and k == 4*3*19*294337
assert all(q % d for q in (p,294337) for d in range(2,isqrt(q)+1))
assert pow(5,k,p) == 1
assert all(pow(5,k//q,p) != 1 for q in (2,3,19,294337))
A5 = c0*F(621,1000)
unit = F(1,L)-F(1,k)
padded = F((L-1)*(k-L+1),k*L*L)
assert unit > F(499,500)*Z/(4*A5*A5)
assert unit > F(7,40*L)
assert padded-unit == F(85863,25379640997306219222828)

source = pin(stage / "replay_progression_79.py",
             "69f30e574aabcbbef04b1179c3c9d452b8440468ae5f82f07d20aada2d4ec24a")
needle = "F(42428424785203,87500000)/B5**2+F(425307290921,500000)/(F(91,100)*c)**2"
source = edit(source, needle, needle+f"+F({refund},10**18)")
for old,new in (
    ("63121848986264066,2834846124128939,75902084718067203,790923670441019985,1",
     "63121848986264066,2834846124128939,75902084718067203,519242850232999418,1"),
    ("932782450269480194 and ticks == 4933878068580176",
     "661101630061459627 and ticks == 4153673380393445"),
    ('("938052566545123008","937942340085041229")',
     '("665591541648915710","665481315188833931")'),
):
    source = edit(source, old, new)

patch = {
    "25+m+2*(d+t)-ell,42+rho": "56+m+2*t-ell",
    "(-8644154,-184927,-17314155,-184956)": "(-8644154,-184927,-48514124)",
    "(24+m+2*(d+t)+501)//2": "(56+m+2*t+501)//2",
}
before = builtins.compile
seen = Counter()

def patched(src,name,*args,**kwargs):
    if name == "<first-cycle phase refund and signed ledgers>":
        assert isinstance(src,str)
        for old,new in patch.items():
            src = edit(src,old,new)
            seen[old] += 1
    return before(src,name,*args,**kwargs)

builtins.compile = patched
try:
    exec(compile(source,"<rank prefix reprice>","exec"),{"__name__":"__main__"})
finally:
    builtins.compile = before
assert seen == Counter({old:1 for old in patch})
