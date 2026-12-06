from hashlib import sha256
from math import isqrt
from pathlib import Path
from runpy import run_path

orbit = Path(__file__).with_name("frozen_orbit.py")
assert sha256(orbit.read_bytes()).hexdigest() == (
    "ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"
)
s = run_path(str(orbit))
R,M,K0,A,pell = (s[k] for k in ("R","M","K0","A","powring"))
p = 5483
assert all(p%d for d in range(2,isqrt(p)+1))
assert (267**2-10)%p == 0 and pow(11,(p-1)//2,p) == p-1
assert 4443**2-10*1405**2 == -1
assert (4443**2+10*1405**2,2*4443*1405) == (39480499,5*2496966)

m = R+M*(K0+274*A)
u,v = pell(m,p)
T = (u+5*267*v)%p
S = pow(4443+1405*267,m,p)
assert (T,S) == (4535,4358) and S*S%p == T
f = lambda x: x**16+356*x**12+49286*x**8+356*x**4+1
df = lambda x: 16*x**15+4272*x**11+394288*x**7+1424*x**3
assert f(T)%p == 0 and df(T)%p == 3689 and 2*S*df(T)%p == 1012

z = pell(2*m,p*p)[1]
assert (100*z**4+36*z*z+5)%(p*p) == p*2678
q = 4259**2
z = pell(2*m,q)[1]
assert (2*(500*z**4+180*z*z)+73)%q == 4259*4017

z = 115092
assert 362*(200*z*z+36+11*362)-16 == 30968090**2
assert 249554927749**2+159539423112**2 == 500*z**4+180*z*z+25
