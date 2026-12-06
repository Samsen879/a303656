#!/usr/bin/env python3
from ast import Assign, Name, literal_eval, parse
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
from runpy import run_path

root = Path(__file__).resolve().parent
fixture = root / "h91_first_joint_odd_veto.py"
assert sha256(fixture.read_bytes()).hexdigest() == "d7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c"
data = run_path(str(fixture))
data["frozen_controls"]()
E,S,pell,W = (data[k] for k in ("E","S","pell","W"))
origin = root / "h91_crossphase.py"
assert sha256(origin.read_bytes()).hexdigest() == "5a1e64ef53410a871eaf9620fff63d2d1a570e44048910364d309854cf57fa70"
literal = {node.targets[0].id:literal_eval(node.value)
           for node in parse(origin.read_bytes()).body
           if isinstance(node,Assign) and isinstance(node.targets[0],Name)
           and node.targets[0].id in {"E","S","BASE"}}
assert (literal["E"],literal["S"],literal["BASE"]) == (E,S,data["GAMMA"])
t0 = 64631324164245514393583497656027420890866667
step = 280022543739129545452861894442299335787885807
C = 10079*1439*90227
Q = 1621*C*C
A,B = E+S*t0,S*step
for p,e,u in ((10079,2,6247),(1439,2,1006),(90227,2,79139),(1621,1,1224)):
    m = p**(e+1)
    assert pell(B,m)==(1,0) and W(pell(A,m)[1])%m==p**e*u
assert pell(B,88)==(1,0) and W(pell(A,88)[1])*pow(Q,-1,88)%88==9
assert pell(A,3)==pell(B,3)==(1,0) and W(0)*pow(Q,-1,3)%3==2
for p in (3,31,37):
    assert pell(E,p) == pell(S,p) == (1,0)

def mod(x,p):
    return x.numerator*pow(x.denominator,-1,p)%p

c = Fraction(128,143)
assert c**3>Fraction(1,2) and mod(c,3)==1
assert 143%3==2 and (143-128)%9==6 and 3441==3*31*37
assert mod(c,31*37)==mod(Fraction(85,86),31*37)
assert all(c != z for z in (Fraction(85,86),Fraction(11,12),Fraction(48,49)))
for p in (31,37):
    assert mod(1/(2*(1-c)),p)==43%p

# At 3 the square root s=5 mod 9 has alpha+2 of valuation exactly 1.
assert (5**2+11)%9==0 and (-176+40*5)%9==6 and (-180+40*5)%3==2
assert [r for r in range(3) if (r**3+4*r)%3==0]==[0]
assert all(11*d%3==2 for d in (1,10))
assert (2+11)%3==1

M = (1,356,49286,356,1)
def poly(x,u,p):
    return sum(c*u**i for i,c in enumerate(x))%p

# A simple u=30 place splits E0/B0. u=6 screens the classes 11 and 110.
for u,r in ((30,21),(6,32)):
    assert poly(M,u,37)==0
    assert poly(tuple(i*M[i] for i in range(1,5)),u,37)
    assert [y for y in range(37) if (y**3-9*y+u)%37==0]==[r]
    assert (3*r*r-9)%37
assert all(pow(x,18,37)==1 for x in (10,30))
assert all(pow(32*pow(x,-1,37),18,37)==36 for x in (11,110))

# Positive controls in the complete residue algebras at 31 and 37.
def raw_mul(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return out

def rem(a,f,p):
    a=list(a)+[0]*max(0,len(f)-1-len(a))
    d=len(f)-1
    for i in range(len(a)-1,d-1,-1):
        for j in range(d):
            a[i-d+j]-=a[i]*f[j]
    return tuple(x%p for x in a[:d])

for p,r,w,fac in (
    (31,(0,15,12,11),(21,9,12,12),((-3,1),(-21,1),(1,8,1))),
    (37,(25,29,25,-1),(3,32,28,32),tuple((-u,1) for u in (30,21,6,31))),
):
    product=[1]
    for f in fac:
        product=raw_mul(product,f)
    assert tuple(x%p for x in product)==tuple(x%p for x in M)
    if p==31: assert pow(29,15,31)==30
    inv=pow(43,-1,p)
    beta=-42*inv
    r2=rem(raw_mul(r,r),M,p)
    r3=rem(raw_mul(r2,r),M,p)
    z=(0,1,0,0)
    assert all((x-4*beta*y-inv**2*t)%p==0 for x,y,t in zip(r3,r,z))
    assert tuple(x%p for x in r) == rem([0]+[11*t for t in raw_mul(w,w)],M,p)
    derivative=(3*r2[0]-4*beta,*(3*x for x in r2[1:]))
    assert all(any(rem(w,f,p)) and any(rem(derivative,f,p)) for f in fac)

print("All original controls, native denominator lock, positive 31/37, ramified-3 obstruction.")
