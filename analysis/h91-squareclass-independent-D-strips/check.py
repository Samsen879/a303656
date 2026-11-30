from hashlib import sha256
from math import gcd
from pathlib import Path
from runpy import run_path

assert sha256(Path("verify.py").read_bytes()).hexdigest() == (
    "ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"
)
s = run_path("verify.py")
R,M,K,T,pell = (s[name] for name in ("R","M","K","T","powring"))

assert pell(2*M*T,60) == (1,0)
z = pell(2*(R+M*K),60)[1]
assert (z % 3,z % 4,z % 5) == (0,0,3)

m,t = 8621932000,6757
assert pell(10*M*T,m) == (1,0)
z = pell(2*(R+M*K),m)[1]
x,a = divmod(30*z+7*t,29)
y,b = divmod(70*z-3*t,29)
assert a == b == 0 and gcd(x,y) == 1 and 7*x-3*y == 2*t
D = x*x+y*y
kD = 29*D-200*z*z
assert D % 40 == 2 and kD == 2*t*t == 91314098
v2,rem = divmod(D*(200*z*z+36+11*D)-16,100)
assert rem == 0 and [v2 % q for q in (8,5,11,29)] == [1,1,9,1]
assert R*R > 9000000*(1+kD)**3
from fractions import Fraction as Q
for z in range(7):
    for e in range(-4,5):
        D=40*z*z+e
        F=D*(200*z*z+36+11*D)-16
        S=160*z*z+Q(27*e+36,8)
        assert F==S*S-Q((5*e-36)**2+1024,64)
        assert 1600*(F-(S-Q(1,4))**2)==256*(500*z*z+1)-(25*e-234)**2
        D=Q(200*z*z+e,29)
        F=D*(200*z*z+36+11*D)-16
        S=Q(400*z*z,29)+Q(51*e,1160)+Q(9,10)
        assert F==10*S*S-Q((e-36)**2,160)-16
print("exact polynomial and protected controls pass")

