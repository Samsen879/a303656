import sys
from fractions import Fraction as F
from hashlib import sha256
from math import factorial, isqrt
from pathlib import Path

ell, full = 290000000, 384928028
t, d, m = 22000000, 120000000, 25820
period = 118044000
assert F(full,20)+29*82025 < t
assert 26*1979314+18 < 52000000
assert max(3**27225, 5**10000) < 2**44000
assert period == 52000000+44000*1501
assert F(270760259111,10**12)+F(19,1000) < F(3,10)
assert 2**4520*F(1500,50)**1501/factorial(1501) < F(1,2**1484)
assert F(ell,1600)-3*m-400 == 103390
rho = (4+t-d+full-ell+1)//2
assert rho == -1535984
assert max(4+4520+44000+period-ell//2,
           2+4520+44000+period+d+t-ell,
           4520+44000+rho,
           26+m+d+t-ell//2,
           25+m+2*(d+t)-ell) < -10000

raw_terms = [41473476765812084,1081905518285647,20676774802507962,
             139839379654268854,1]
r = sum(raw_terms)
ticks = isqrt(16*r*10**18//4503**2)+2
assert r == 203071536740874548 and ticks == 400297218182577

path = Path(sys.argv[1]).resolve()/"a303656-stage-L20-ranked/replay_extra_band.py"
data = path.read_bytes()
assert sha256(data).hexdigest() == (
    "4b8ccfa0fa72a03f1f329350a1894ebe861f8e328c7bfaba52b28f6f12f54355")
s = data.decode()
effective = max(period+100000, 26+m+d+t+400,
                (full+t-d+1003)//2, (24+m+2*(d+t)+501)//2)
assert effective+230 < ell//2

def swap(source, old, new):
    assert source.count(old) == 1, old
    return source.replace(old,new,1)

for old,new in (
    ("ell = 2*(bits+231)",f"ell = {ell}"),
    ("assert ell == 769856518","assert 2*118044000+1000 < ell"),
    ("assert F(ell,1600)-3*25820-400 == F(322640259,800)",
     "assert F(ell,1600)-3*25820-400 == 103390"),
    ('f"bits, ell = {bits}, {ell}"',f'f"bits, ell = {effective}, {{ell}}"'),
    ("\nassert F(621,1000)*c > 2**28\n","\nassert F(621,1000)*c > 2**26\n"),
    ('"assert 2**28 <= c < 2**29 and F(621,1000)*c > 2**28"',
     '"assert 2**27 <= c < 2**29 and F(621,1000)*c > 2**26"'),
    ("assert 2**28 < c <","assert 2**27 < c <"),
    ("prefix.replace('29','28')","prefix.replace('29','27')"),
    ('guard.replace("29","28")','guard.replace("29","27")'),
    ("assert c>=2**28 and a>b>Z","assert c>=2**27 and a>b>Z"),
):
    s = swap(s,old,new)
old = "F(621, 1000)*F(99, 100)*c0 > 2**28"
new = old.replace("2**28","2**26")
line = f"s=swap(s,{old!r},{new!r})\n"
s = swap(s,"raw_lines = (",f"ap_line += {line!r}\nraw_lines = (")
assert s.count("9*2**28") == s.count("240,2**28") == 3
s = s.replace("9*2**28","9*2**27").replace("240,2**28","240,2**27")

rules = (
    ("costs[5]+=F(LOW,10**18)",f"costs[5]+=F(LOW+{ticks},10**18)"),
    ("ledger[5]+=Q(LOW,10**18)",f"ledger[5]+=Q(LOW+{ticks},10**18)"),
)
insert = "".join(f"edit({a!r},{b!r})\n" for a,b in rules)
setup = '            ss=edit(s,mark,filt+mark)'
anchor = '        assert str(y["ticks"]) in log.getvalue()'
check = f'        assert y["ticks"][1:5]+y["ticks"][6:] == {raw_terms!r}'
inner = f"    src=swap(src,{anchor!r},{anchor!r}+chr(10)+{check!r})"
mark = "    line='data = json.loads(read(posterior,"
lines = setup+f"\n            ss=edit(ss,mark,{(inner+chr(10)+mark)!r})"
insert += f"edit({setup!r},{lines!r})\n"
key = "asymmetric="
line = f"    b=swap(b,{key!r},{(insert+key)!r})\n"
pos = "\nrs = swap(rs,pos,\n"
s = swap(s,pos,f"\nconfig += {line!r}"+pos)
s = swap(s,"(68020556200317,43851050408272)","(120151666273683,77459193381342)")
s = swap(s,'("87737726172735720","87707221686204865")',
         '("203634608596585385","203581594171255720")')
exec(compile(s,"<full ledger with charged signed transfer>","exec"))

