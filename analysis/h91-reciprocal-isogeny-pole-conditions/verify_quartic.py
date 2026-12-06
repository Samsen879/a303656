#!/usr/bin/env python3
"""Independent exact checks of the two polar factors and quartic obstruction."""
from pathlib import Path
from runpy import run_path
from math import gcd

s=run_path(str(Path(__file__).with_name("verify.py")))
add,times,bden=s["add"],s["times"],s["bden"]
P,T,PP=s["P"],s["T"],s["PP"]

for sign in (1,-1):
    x,y=times(2)
    Q=(x,sign*y)
    a=x.numerator
    b=bden(Q)
    assert gcd(a,b)==1 and x.denominator==b*b
    B0,B1=a-3080*b*b,10*b*b
    assert (B0,B1)==(-4399,40)
    assert B0*B0+11*B1*B1==4401**2
    assert (B0+B1*57)%163==0 and (B0-B1*57)%163
    assert (57*57+11)%163==0 and s["valuation"](B0*B0+11*B1*B1,163)==2
    Qp=(y*y/(x*x),sign*y*(1-s["B"]/(x*x)))
    first=bden(add(Qp,PP,s["AA"]))
    assert first==bden(add(Q,P))*bden(add(add(Q,P),T))
    if sign<0:
        assert first==1
    second=bden(add(Qp,T,s["AA"]))
    assert second==4401
    assert s["valuation"](bden(add(Q,Q)),163)==1
    assert s["valuation"](bden(Q)*bden(add(Q,T)),163)==0
print("Verified separate polar factors at ±2P and the exact exponent-two prime ideal over 163.")
