import sys
from hashlib import sha256
from pathlib import Path
from math import isqrt
from fractions import Fraction as F

Z = 2**26
sieve = bytearray(Z//2)
sieve[0] = 1
for p in range(3, isqrt(Z)+1, 2):
    if not sieve[p//2]:
        start = p*p//2
        sieve[start::p] = b"\1"*((len(sieve)-1-start)//p+1)
pi, small, extra = 1+sieve.count(0), 1+sieve[:2**15].count(0), 25
for p in range(3,isqrt(Z)+1,2):
    if not sieve[p//2]:
        power=p*p
        while power<=Z:
            extra+=1
            power*=p
assert (pi,small,extra) == (3957809,6542,1190)
assert 3**26 < 2**42
assert pi+extra+29*small+F(384928028-96817985,26) == F(30459745,2)
assert F(30459745,2) < 15230000
assert F(621,1000)*F(99,100)*F(693147,10**6)*158000000 > Z

p = Path(sys.argv[1]).resolve()/"a303656-stage-L20-ranked/replay_signed_bonferroni.py"
data = p.read_bytes()
assert sha256(data).hexdigest() == (
    "a6e9f1087eae97fea97db73e15ae2d0d317b23a539aa564f80d2bf7b14c021ab")
s = data.decode()

def swap(old,new,n=1):
    global s
    assert s.count(old)==n, old
    s=s.replace(old,new)

swap("ell, full = 290000000, 384928028", "ell, full = 158000000, 384928028")
swap("t, d, m = 22000000, 120000000, 25820", "t, d, m = 15230000, 20000000, 25820")
swap("assert F(full,20)+29*82025 < t","assert F(30459745,2) < t")
swap("103390","20890",2)
a = s.index("rho = ")
b = s.index("raw_terms = ",a)
swap(s[a:b],'''assert period+120007 < ell
rho = (max(2+t-d,32+2*t-ell)+2)//2
raw = (26+m+d+t-ell//2,71+rho,25+m+2*(d+t)-ell,42+rho)
A, k = 48520, 60000
polynomial = (A+9-k,A+5-ell//2,A+9+58+k+(period-ell+1)//2,
              A+2+period+d+t-ell,A+1+rho)
assert rho == -2384998
assert raw == (-43744154,-2384927,-87514155,-2384956)
assert polynomial == (-11471,-78951475,-19869413,-4677478,-2336477)

''')
swap("[41473476765812084,1081905518285647,20676774802507962,\n             139839379654268854,1]",
     "[49525385103374710,1630330358738954,37951042359033602,300123035367681250,1]")
swap("203071536740874548 and ticks == 400297218182577",
     "389229793188828517 and ticks == 554193058944644")
swap("max(period+100000, 26+m+d+t+400,\n                (full+t-d+1003)//2, (24+m+2*(d+t)+501)//2)",
     "max((period+120200)//2,(period+d+t+60000)//2,\n"
     "                26+m+d+t+400,(24+m+2*(d+t)+501)//2)")
swap("assert 2*118044000+1000 < ell","assert 118044000+120007 < ell")
swap("(120151666273683,77459193381342)","(171137252831315,110329021052723)")
swap('("203634608596585385","203581594171255720")',
     '("390012872434453566","389938079858667856")')
for old,new in (
    ("assert 2**27 <= c <", "assert 2**26 <= c <"),
    ("assert 2**27 < c <", "assert 2**26 < c <"),
    ("prefix.replace('29','27')","prefix.replace('29','26')"),
    ('guard.replace("29","27")','guard.replace("29","26")'),
    ("assert c>=2**27 and a>b>Z","assert c>=2**26 and a>b>Z"),
    ('"9*2**27"','"9*2**26"'),
    ('"240,2**27"','"240,2**26"'),
):
    swap(old,new)
exec(compile(s,"<coefficient-weighted denominator pairs>","exec"))

