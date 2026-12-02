import sys
from fractions import Fraction as F
from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path

Z, ell = 2**26, 125000000
c = F(99,100)*F(693147,10**6)*ell
B = F(621,1000)*c
assert c > Z and B > 2**25+16
assert F(3,4)*Z < B < F(4,5)*Z
assert F(ell,1600)-3*25820-400 == 265
assert 33**2 < 4*40*7
band = sum((Z-r)//30-(15*Z//16-1-r)//30
           for r in range(1,30) if gcd(r,30)==1)
assert band == 1118481 and 11*band == 12303291

def log_bounds(n):
    z = F(n-1,n+1)
    lo = 2*sum(z**(2*j+1)/(2*j+1) for j in range(80))
    return lo, lo+2*z**161/(161*(1-z*z))

lo2, hi2 = log_bounds(2)
lengths = []
for base in (3,5):
    lo, hi = log_bounds(base)
    left = (F(99,100)*ell*lo2-2*hi2)//hi+1
    right = (F(99,100)*ell*hi2-2*lo2)//lo+1
    assert left == right
    lengths.append(left)
assert lengths == [78077556,53296224]
p = 67108837
assert 15*Z//16 <= p <= Z and gcd(p,30) == 1
assert p-1 == 4*3*19*294337
for q in (p,294337):
    assert all(q%i for i in range(2,isqrt(q)+1))
assert pow(5,p-1,p) == 1
assert all(pow(5,(p-1)//q,p) != 1 for q in (2,3,19,294337))
assert lengths[1] < p-1 < lengths[0]
assert F(1,lengths[1])-F(1,p-1) == F(1151051,298053962986272)

path = Path(sys.argv[1]).resolve()/"a303656-stage-L20-ranked/replay_signed_bonferroni.py"
data = path.read_bytes()
assert sha256(data).hexdigest() == (
    "a6e9f1087eae97fea97db73e15ae2d0d317b23a539aa564f80d2bf7b14c021ab")
s = data.decode()
def swap(old,new,n=1):
    global s
    assert s.count(old)==n, old
    s=s.replace(old,new)

swap("ell, full = 290000000, 384928028","ell, full = 125000000, 384928028")
swap("t, d, m = 22000000, 120000000, 25820","t, d, m = 15230000, 17000000, 25820")
swap("assert F(full,20)+29*82025 < t","assert F(30459745,2) < t")
swap("period = 118044000","period = 91644000")
swap("103390","265",2)
swap(s[s.index("rho = "):s.index("raw_terms = ")],'''assert period+80007 < ell
rho = (max(2+t-d,32+2*t-ell)+2)//2
raw = (26+m+d+t-ell//2,71+rho,25+m+2*(d+t)-ell,42+rho)
A, k = 29720, 40000
polynomial = (A+9-k,A+5-ell//2,A+9+58+k+(period-ell+1)//2,
              A+2+period+d+t-ell,A+1+rho)
assert rho == -884998
assert raw == (-30244154,-884927,-60514155,-884956)
assert polynomial == (-10271,-62470275,-16608213,-1096278,-855277)

''')
swap("[41473476765812084,1081905518285647,20676774802507962,\n             139839379654268854,1]",
     "[53494874452202683,1946034007959600,47970117541818472,411200975127138950,1]")
swap("203071536740874548 and ticks == 400297218182577",
     "514612001129119706 and ticks == 1061582866683901")
swap("max(period+100000, 26+m+d+t+400,\n                (full+t-d+1003)//2, (24+m+2*(d+t)+501)//2)",
     "max((period+80200)//2,(period+d+t+60000)//2,\n"
     "                26+m+d+t+400,(24+m+2*(d+t)+501)//2)")
swap("assert 2*118044000+1000 < ell","assert 91644000+80007 < ell")
swap("(120151666273683,77459193381342)","(195696308552165,126162030290963)")
swap('("203634608596585385","203581594171255720")',
     '("515934208247931462","515848951517521045")')
for old,new in (
    ("assert 2**27 <= c <", "assert 2**26 <= c <"),
    ("assert 2**27 < c <", "assert 2**26 < c <"),
    ("prefix.replace('29','27')","prefix.replace('29','26')"),
    ('guard.replace("29","27")','guard.replace("29","26").replace(">Z",">2**25+16")'),
    ("assert c>=2**27 and a>b>Z","assert c>=2**26 and a>b>2**25+16"),
    ('"9*2**27"','"9*2**26"'),
    ('"240,2**27"','"240,2**26"'),
    ("period == 52000000+44000*1501","period == 52000000+44000*901"),
    ("2**4520*F(1500,50)**1501/factorial(1501) < F(1,2**1484)",
     "2**2720*F(900,50)**901/factorial(901) < F(1,2**884)"),
    ("4503**2","2703**2"),
    ('new = old.replace("2**28","2**26")','new = old.replace("2**28","2**25+16")'),
):
    swap(old,new)
swap('F(621,1000)*c > 2**26','F(621,1000)*c > 2**25+16',2)

mark = "def prefix(F, r, c, S, Phi):"
lines = [
    "    B5 = F(621,1000)*c",
    "    assert F(3,4)*2**26 < B5 < F(4,5)*2**26",
    "    Phi -= F(12303291,150)/B5**2",
    "    assert Phi > 0",
]
replacement = repr(mark)+"".join("+chr(10)+"+repr(line) for line in lines)
repl = f"\n    raw = edit(raw,{mark!r},{replacement})"
end = 'exec(compile(s,"<full ledger with charged signed transfer>","exec"))'
hook = f's = swap(s,"guard = ","raw_lines += " + repr({repl!r}) + chr(10) + "guard = ")\n'
swap(end,hook+end)
exec(compile(s,"<first-cycle phase refund and signed ledgers>","exec"))
