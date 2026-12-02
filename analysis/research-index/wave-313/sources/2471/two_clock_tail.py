from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
from functools import cache
from math import gcd, isqrt, prod
import sys

kind, L = sys.argv[1], int(sys.argv[2])
assert kind in ("a", "p") and L in (1700, 1750)
W = Path(sys.argv[3] if len(sys.argv)>3 else "a303656-codex-audit/updates/wave-309").resolve()
S = W/"sources/updates/wave-295/sources"

def read(name, digest):
    data = (S/name).read_bytes()
    assert sha256(data).hexdigest() == digest
    return data.decode()

def edit(s, old, new):
    assert s.count(old) == 1, old
    return s.replace(old, new, 1)

a = read("inherited-independent-tail.py",
         "f39d52fda5ff7ca28fd547cf27da2b53c5385affd834c98cfb2b8f633c58a6f1")
p = read("s62_tail.py",
         "4fa6be5a0101803f6a0f9af01d94217c5a8e6a7cd2557bc85a850ae452a58ab5")
p = p.split("\nZ,H3,H5,LZ =")[0]
for old, new in (
    ("assert LZ>40 and ln(F(H3))[0]>F(251,12)", "assert LZ>40 and H3>=10**8"),
    ("+OFFSET)*mass", "+offset(n))*mass"),
    ("+OFFSET)/(N+1)", "+offset(N+1))/(N+1)"),
    ("[[order//gcd(order,r-1) for p,order in marks] for r in reps]",
     "[list(thresholds(r)) for r in reps]"),
    ("assert all(mod%d==0 for _,d in marks)", "assert mod==5040"),
    ("assert all(d<=N for _,d in marks)", "assert N>=1"),
    ("assert len(rows)==116", "assert len(rows)>=116"),
):
    a=edit(a,old,new)
for old, new in (
    ("logup(F(sphi))+constant)", "logup(F(sphi))+offset(n))"),
    ("+constant)/(n0+1)", "+offset(n0+1))/(n0+1)"),
    ("assert all(MOD%d==0 and d<=n0 for _,d in MARKS)", "assert MOD==5040"),
    ("tuple(d//gcd(d,r-1) for _,d in MARKS)", "thresholds(r)"),
):
    p=edit(p,old,new)

def prime(r):
    return all(r%d for d in range(2,isqrt(r)+1))

def order(b,r):
    return next(j for j in range(1,r) if pow(b,j,r)==1)

M = [(r,gcd(5040,order(3,r)),gcd(5040,order(5,r)) if r!=5 else 1)
     for r in range(5,1201,4) if prime(r)]
assert len(M)==95
P0=2*prod(r for r in range(3,35802,4) if prime(r))
assert (P0*prod(r for r,_,_ in M)).bit_length()==26619
E0=F(7453457874,10**9)
assert 3*prod(F(r,r-1) for r in range(7,35802,4) if prime(r))>E0>F(37,5)

@cache
def thresholds(h):
    return tuple(max(a//gcd(a,h-1),b//gcd(b,h-1)) for _,a,b in M)

ns=dict(__name__="audit", thresholds=thresholds)
exec(a if kind=="a" else p,ns)

def loglo_power(x):
    n=x.numerator.bit_length()-x.denominator.bit_length()
    if x<F(2)**n:
        n-=1
    t=1-F(2)**n/x
    return n*ns["L2"]+sum(t**j/j for j in range(1,65))

loglo=(lambda x:ns["ln"](x)[0]) if kind=="a" else loglo_power
Z=(35 if L==1750 else 34)*2**54
H3,H5=17500**2,12500**2
alpha=F(891,500)/E0
marks=[(r,1) for r,_,_ in M]
ns.update(TEN=marks, MARKS=marks, ALPHA=alpha, alpha=alpha,
          offset=lambda j:alpha/10+F(251,100)/(E0*loglo(F(2197*H3*j,2000))))
assert loglo(F(Z))>40
assert loglo(F(3))-F(7,10)/H3>F(2197,2000)
assert 27000*F(7,10)+1<F(H3,1000)
if kind=="a":
    result=ns["for_point"](Z,H3,H5,sub=24 if L==1750 else 48)
else:
    result=ns["tail"](Z,H3,H5,loglo(F(Z)),True)
expect={(1750,"a"):2749764897,(1750,"p"):2743222589,
        (1700,"a"):2792953735,(1700,"p"):2800411762}
assert result[-1]==expect[L,kind]
print(L,kind,result)
