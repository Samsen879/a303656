#!/usr/bin/env python3
"""Read only pinned bytes and derive the exact state-1 CRT slice."""
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent

def pinned(path, expected):
    data = path.read_bytes()
    if sha256(data).hexdigest() != expected:
        raise ValueError(f"unexpected source bytes for {path}")
    return data

source = json.loads(pinned(ROOT / "upstream-3329.json",
    "aaf15afa0c45358110e1beaac4a2e66d6546b3bb4016a752e1a5eec99611fc8f"))
handoff = json.loads(pinned(ROOT / "upstream-3016-handoff.json",
    "06d4d7c12beb249ae64c687eabfaa501b5a55bb66b1fbd0e8a681847c86f3e65"))
native = pinned(Path(sys.argv[1]),
    "9fdf22eb2ee4cecf496c91fbb6a70dc965efc0043abca8214eacff4d0dd9f27f").decode("ascii")
nums = {k:int(v,16) for k,v in re.findall(r"^def (\w+) : Int := (-?0x[0-9a-f]+)$",native,re.M)}
if (source["j"],source["key"],source["state"],source["receiver"],source["whole_key_excluded"]) != (
    1,[443713,17],1,handoff["receiver_U_tag"],False):
    raise ValueError("unexpected signed chart")
N, g, F, G, A, S, U, sigma = (nums[k] for k in ("N","g","F","G","A","S","U","sigma"))
if sha256(format(N,"x").encode()).hexdigest() != handoff["original_N_sha256"] or (
        U % 2**32 != source["receiver"] or S != g*F*G*N):
    raise ValueError("wrong receiver")
denominator = handoff["denominator"]
E = source["E"]
eLo,eHi = handoff["e_inclusive"]
uLo,uHi = source["signed_band"]
stride = 279072
if E != denominator*443713 or N % E or not (
    E*(uLo-stride)<eLo<=E*uLo<=E*uHi<=eHi<E*(uHi+stride)) or not (
    uLo % stride == uHi % stride == source["u_residue"] and E*uLo%32==17):
    raise ValueError("unexpected physical chart")

def slice_of(modulus, residue):
    u_residue = residue*pow(E,-1,modulus) % modulus
    first = uLo + stride*((u_residue-uLo)*pow(stride,-1,modulus)%modulus)
    step = stride*modulus
    last = uHi-(uHi-first)%step
    return first,last,(last-first)//step+1

K,J=g*N,13*F*G
p=41
m=p*p
a,b0,b1,c=(-J*J)%m,(sigma+2*K*J)%m,(sigma+52*A+2*K*J)%m,(-K*K)%m
first,last,count=slice_of(p,1)
digits=range(1,m,p)
def table(b):
    return [r for r in digits if (a*r**4+b*r*r+c)%m==0]
lower,upper=table(b0),table(b1)
if len(lower)!=1 or len(upper)!=1 or lower==upper:
    raise ValueError("unexpected projected collision")
print("namespace Native443713Data")
for key,val in dict(denominator=denominator,eLo=eLo,eHi=eHi,uLo=uLo,uHi=uHi,stride=stride,
                    first=first,last=last,count=count,a=a,b0=b0,b1=b1,c=c,
                    lowerAddress=slice_of(m,lower[0])[0],upperAddress=slice_of(m,upper[0])[0]).items():
    print(f"def {key} : Int := {val}")
print("end Native443713Data")
