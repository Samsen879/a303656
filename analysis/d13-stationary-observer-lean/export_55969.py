#!/usr/bin/env python3
"""Rebuild the original signed slice and the fixed-precision observer table."""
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

receipt = json.loads(pinned(ROOT / "upstream-3314.json",
    "8b30122e6ad534670baffa06243a1488f8932cb55ab9ff4d18afe4db5bd99835"))
handoff = json.loads(pinned(ROOT / "upstream-3016-handoff.json",
    "06d4d7c12beb249ae64c687eabfaa501b5a55bb66b1fbd0e8a681847c86f3e65"))
raw = pinned(Path(sys.argv[1]),
    "9fdf22eb2ee4cecf496c91fbb6a70dc965efc0043abca8214eacff4d0dd9f27f").decode("ascii")
native = {key:int(val,16) for key,val in re.findall(r"^def (\w+) : Int := (-?0x[0-9a-f]+)$",raw,re.M)}
A,S,B,U,N,g,F,G,sigma = (native[key] for key in ("A","S","B","U","N","g","F","G","sigma"))
row = next(row for row in receipt["applied"] if row["key"] == [55969,1])
uLo,uHi = row["residue_after"][1]
denominator = handoff["denominator"]
eLo,eHi = handoff["e_inclusive"]
stride = receipt["stride"]
E = denominator*55969
if (receipt["j"],receipt["receiver"],U%2**32,receipt["residue"],stride) != (1,1694572635,1694572635,62017,279072):
    raise ValueError("wrong original signed stock chart")
if sha256(format(N,"x").encode()).hexdigest() != handoff["original_N_sha256"] or N%E:
    raise ValueError("wrong original quotient numerator")
if [uLo,uHi] not in row["residue_before"] or uLo%stride!=62017 or uHi%stride!=62017 or E*uLo%32!=1:
    raise ValueError("wrong original singleton lane")
if not E*(uLo-stride)<eLo<=E*uLo<=E*uHi<=eHi<E*(uHi+stride):
    raise ValueError("wrong physical lane endpoints")

P = 1430
step = lcm(stride,P)
last = uHi-(uHi-uLo)%step
inv = pow(uLo,-1,P)
k = (N//E)*inv%P
trace = (g*k-13*F*G*E*uLo)%P
if (sigma-trace*trace)%11 != 2 or pow(2,5,11) != 10 or not N%(E*uLo):
    raise ValueError("wrong refinement control")

print("namespace Native55969Data")
for key,val in dict(denominator=denominator,eLo=eLo,eHi=eHi,uLo=uLo,uHi=uHi,
                    stride=stride,last=last,count=(last-uLo)//step+1,quotientDigit=k,
                    inverse=inv,traceDigit=trace,remainder=N%(E*uLo)).items():
    print(f"def {key} : Int := {val}")

q = 5
M = 26*q
t = trace % M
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
for col,val in (("L",ls),("M",ms)):
    print(f"def square{col}5 : List Int := [{', '.join(str(x) for x in val)}]")
print("def rows5 : List (Int × Int) := [" + ", ".join(str(x) for x in pairs) + "]")
print("end Native55969Data")
