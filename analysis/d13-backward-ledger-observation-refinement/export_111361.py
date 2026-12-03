#!/usr/bin/env python3
"""Regenerate one physical CRT slice and its complete modular shortlists."""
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

rec = json.loads(pinned(ROOT / "upstream-3323.json",
    "428acc2d8c633ac91d007ae4fc20439fe947e4fe330fe8734038fd09968bfe95"))
handoff = json.loads(pinned(ROOT / "upstream-3016-handoff.json",
    "06d4d7c12beb249ae64c687eabfaa501b5a55bb66b1fbd0e8a681847c86f3e65"))
raw = pinned(Path(sys.argv[1]),
    "9fdf22eb2ee4cecf496c91fbb6a70dc965efc0043abca8214eacff4d0dd9f27f").decode("ascii")
native = {key:int(val,16) for key,val in re.findall(r"^def (\w+) : Int := (-?0x[0-9a-f]+)$",raw,re.M)}
A,S,B,U,N,g,F,G,sigma = (native[key] for key in ("A","S","B","U","N","g","F","G","sigma"))
if (rec["j"],rec["key"],rec["receiver"],U%2**32) != (1,[111361,17],1694572635,1694572635):
    raise ValueError("wrong original signed chart")
if sha256(format(N,"x").encode()).hexdigest() != handoff["original_N_sha256"]:
    raise ValueError("wrong original quotient numerator")

band = next(b for b in rec["bands"] if b["state"] == 77)
denominator = handoff["denominator"]
E,uLo,uHi = rec["E"],*band["height"]
eLo,eHi = handoff["e_inclusive"]
stride = 279072  # Original D in the pinned upstream manifest.
if E != denominator*111361 or N%E or uLo%stride!=band["u_residue"] or (
    uHi%stride!=band["u_residue"] or E*uLo%32!=17) or not (
    E*(uLo-stride)<eLo<=E*uLo<=E*uHi<=eHi<E*(uHi+stride)):
    raise ValueError("wrong exact scale or endpoint")
P = 1040
step = lcm(stride,P)
last = uHi-(uHi-uLo)%step
inv = pow(uLo,-1,P)
k = (N//E)*inv%P
trace = (g*k-13*F*G*E*uLo)%P

print("namespace Native111361Data")
for key,val in dict(denominator=denominator,eLo=eLo,eHi=eHi,uLo=uLo,uHi=uHi,
                    stride=stride,last=last,count=(last-uLo)//step+1,
                    quotientDigit=k,inverse=inv,traceDigit=trace).items():
    print(f"def {key} : Int := {val}")

def lean_list(xs):
    return "[" + ", ".join(str(x) for x in xs) + "]"

for q in (4,8,40):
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
    for column,values in (("L",ls),("M",ms)):
        print(f"def square{column}{q} : List Int := {lean_list(values)}")
    print(f"def rows{q} : List (Int × Int) :=")
    print("  [" + ",\n   ".join(", ".join(str(x) for x in pairs[i:i+8]) for i in range(0,len(pairs),8)) + "]")
print("end Native111361Data")
