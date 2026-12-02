from math import isqrt
from pathlib import Path
from hashlib import sha256
from runpy import run_path
assert sha256(Path("verify.py").read_bytes()).hexdigest()=="ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"
v=run_path("verify.py")
R,M,pell=(v[k] for k in ("R","M","powring"))
assert 2*R>10**110
r=185
L=275*r**4+90*r*r-4
assert 10*r*r==342250 and L==322124502121
assert (275+90-4)>2
for p,want in [(7,2),(19,5),(31,20),(4259,3210)]:
    Z=pell(2*R,p*p)[1]
    assert pell(M,p*p)==(1,0)
    x=5*r*r
    u=(11*x*x+(100*Z*Z+18)*x-4)%p
    assert u==want and pow(u,(p-1)//2,p)==1
    if p==4259:
        assert (2*(500*Z**4+180*Z*Z)+73)%(p*p)==p*4017
# Rigorous crude logarithm ceilings ln 185<6, ln 10<7/3,
# coefficient B <= 40 ell implies 1+ln B < 6+ln ell.
assert 16*10**18*7*(6+56)<7*10**21
assert 16*10**18*(1+10**80)*(6+257)*10**8<10**110
# Conservative Matveev absolute field/dimension factor (sqrt(3)<2, ln 4<2).
assert 2*30**6*3**4*2*4**2*3<10**16
print("protected unit residues and explicit Matveev numerical comparisons pass")
