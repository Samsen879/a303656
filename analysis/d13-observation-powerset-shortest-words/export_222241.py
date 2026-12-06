#!/usr/bin/env python3
"""Regenerate the state-20 signed CRT window and three joint label tables."""
from hashlib import sha256
import json
from math import lcm
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent

def pinned(path, expected):
    data = path.read_bytes()
    if sha256(data).hexdigest() != expected:
        raise ValueError(f"unexpected bytes for {path}")
    return data

rec = json.loads(pinned(ROOT / "upstream-3295.json",
    "d0bee6fdd1b731995d029639be2c663807009c84f93269bf232ecc633650a5c8"))
handoff = json.loads(pinned(ROOT / "upstream-3016-handoff.json",
    "06d4d7c12beb249ae64c687eabfaa501b5a55bb66b1fbd0e8a681847c86f3e65"))
raw = pinned(Path(sys.argv[1]),
    "9fdf22eb2ee4cecf496c91fbb6a70dc965efc0043abca8214eacff4d0dd9f27f").decode("ascii")
native = {key:int(val,16) for key,val in re.findall(r"^def (\w+) : Int := (-?0x[0-9a-f]+)$",raw,re.M)}
A,S,B,U,N,g,F,G,sigma = (native[key] for key in ("A","S","B","U","N","g","F","G","sigma"))
if (rec["j"],rec["key"],rec["receiver"],U%2**32,rec["key_excluded"]) != (1,[222241,1],1694572635,1694572635,False):
    raise ValueError("wrong original signed chart")
if sha256(format(N,"x").encode()).hexdigest() != handoff["original_N_sha256"]:
    raise ValueError("wrong original quotient numerator")

band = next(b for b in rec["open_singleton_bands"] if b[0] == 20)
_,uLo,uHi,stride,_,owners = band
denominator = handoff["denominator"]
E = rec["E"]
eLo,eHi = handoff["e_inclusive"]
if owners != [30,33] or E != denominator*222241 or N%E or (uHi-uLo)%stride or (
    E*uLo%32!=1) or not E*(uLo-stride)<eLo<=E*uLo<=E*uHi<=eHi<E*(uHi+stride):
    raise ValueError("wrong physical state-20 band")

P = 728
step = lcm(stride,P)
last = uHi-(uHi-uLo)%step
inv = pow(uLo,-1,P)
k = (N//E)*inv%P
trace = (g*k-13*F*G*E*uLo)%P

print("namespace Native222241Data")
for key,val in dict(denominator=denominator,eLo=eLo,eHi=eHi,uLo=uLo,uHi=uHi,
                    stride=stride,last=last,count=(last-uLo)//step+1,
                    quotientDigit=k,inverse=inv,traceDigit=trace,
                    remainder=N%(E*uLo)).items():
    print(f"def {key} : Int := {val}")

for q in (7,14,28):
    M = 26*q
    t = trace%M
    lower,upper = [(sigma-t*t+delta)%M for delta in (0,52*A)]
    ls = [x for x in range(M) if x*x%M==lower]
    ms = [x for x in range(M) if x*x%M==upper]
    pairs = []
    for l in ls:
        for m in ms:
            if (m-l)%26 or (m+l)%2 or (3*l+2*t)%26 or (3*t-2*l)%26:
                continue
            a,x,y = (m-l)//26,(3*l+2*t)//26,(3*t-2*l)//26
            if (2*(x*x+y*y)-(U-B))%(2*q) or (
                2*((x+3*a)**2+(y-2*a)**2)-(U-(S-A)))%(2*q):
                continue
            pairs.append((l,m))
    for column,values in (("L",ls),("M",ms)):
        print(f"def square{column}{q} : List Int := [{', '.join(str(x) for x in values)}]")
    print(f"def rows{q} : List (Int × Int) :=")
    print("  [" + ",\n   ".join(", ".join(str(x) for x in pairs[i:i+8]) for i in range(0,len(pairs),8)) + "]")
print("end Native222241Data")
