import sys
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from math import isqrt
from pathlib import Path

ell, qbits, full = 293000000, 292119629, 384928028
t, d, m = 22000000, 115000000, 25820
c = F(99,100)*F(693147,10**6)*ell
assert c > 2**27 and F(621,1000)*c > 2**26
assert (1+F(20*37**2,9*2**27))*(32+F(240,2**27))*F(50,27)/F(157,50)**2 < F(61,10)

def orbit(b, q):
    out = [1]
    while (x := b*out[-1] % q) != 1:
        out.append(x)
    return out

rows = []
for q in (8,13,533):
    A, B = orbit(3,q), orbit(5,q)
    f = Counter((a+b)%q for a in A for b in B)
    u, v, fmax = len(A), len(B), max(f.values())
    R = max(sum(f[(a+b)%q] for b in B) for a in A)
    C = max(sum(f[(a+b)%q] for a in A) for b in B)
    rows.append((u,v,fmax,R,C))
    if q != 8:
        assert R*(F(1,v)+F(1,64))**2 < F(fmax,v)
        assert C*(F(1,u)+F(1,64))**2 < F(fmax,u)
assert rows == [(2,2,1,2,2),(3,4,2,7,5),(24,20,5,51,58)]

n = 2**20
prime = bytearray(b"\1")*n
prime[:2] = b"\0\0"
for p in range(2,isqrt(n-1)+1):
    if prime[p]:
        prime[p*p::p] = b"\0"*((n-1-p*p)//p+1)
assert sum(prime) == 82025
assert F(full,20)+29*sum(prime) < t and 1+full < 2**29
assert 7+qbits+800 < ell
r = (3+t-d+full-ell+1)//2
raw = (26+m+d+t-ell//2,71+r,24+m+2*(d+t)-ell,42+r)
signed = (-368,28-ell//2,490+(qbits-ell+1)//2,24+qbits-ell)
assert raw == (-9474154,-535913,-18974156,-535942)
assert signed == (-368,-146499972,-439695,-880347)
assert max(raw+signed) < -360
assert F(ell,1600)-3*25820-400 == 105265

path = Path(sys.argv[1]).resolve()/"a303656-stage-L20-ranked/replay_extra_band.py"
data = path.read_bytes()
assert sha256(data).hexdigest() == (
    "4b8ccfa0fa72a03f1f329350a1894ebe861f8e328c7bfaba52b28f6f12f54355")
s = data.decode()
effective = max((qbits+1001)//2, 26+m+d+t+400,
                (full+t-d+1003)//2, (24+m+2*(d+t)+501)//2)
assert effective+230 < ell//2

def swap(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old,new,1)

swap("ell = 2*(bits+231)", f"ell = {ell}")
swap("assert ell == 769856518", "assert 292119629+801 < ell")
swap("assert F(ell,1600)-3*25820-400 == F(322640259,800)",
     "assert F(ell,1600)-3*25820-400 == 105265")
swap('f"bits, ell = {bits}, {ell}"', f'f"bits, ell = {effective}, {{ell}}"')
swap("\nassert F(621,1000)*c > 2**28\n",
     "\nassert F(621,1000)*c > 2**26\n")
swap('"assert 2**28 <= c < 2**29 and F(621,1000)*c > 2**28"',
     '"assert 2**27 <= c < 2**29 and F(621,1000)*c > 2**26"')
old = "F(621, 1000)*F(99, 100)*c0 > 2**28"
new = old.replace("2**28","2**26")
line = f"s=swap(s,{old!r},{new!r})\n"
swap("raw_lines = (", f"ap_line += {line!r}\nraw_lines = (")
swap("assert 2**28 < c <", "assert 2**27 < c <")
swap("prefix.replace('29','28')", "prefix.replace('29','27')")
swap('guard.replace("29","28")', 'guard.replace("29","27")')
swap("assert c>=2**28 and a>b>Z", "assert c>=2**27 and a>b>Z")
assert s.count("9*2**28") == s.count("240,2**28") == 3
s = s.replace("9*2**28","9*2**27").replace("240,2**28","240,2**27")
swap("(68020556200317,43851050408272)", "(119439862382829,77000303238339)")
swap('("87737726172735720","87707221686204865")',
     '("201182431092862578","201129722563349507")')
exec(compile(s,"<early exact raw and signed replay>","exec"))

