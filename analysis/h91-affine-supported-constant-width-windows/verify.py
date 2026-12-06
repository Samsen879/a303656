from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path

orbit = Path(__file__).with_name("frozen_orbit.py")
assert sha256(orbit.read_bytes()).hexdigest() == (
    "ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"
)
s = run_path(str(orbit))
R,M,K,T,pell = (s[a] for a in ("R","M","K","T","powring"))
m,mod = 1276000,24009216000
assert pell(320*M*T,mod) == (1,0) and R > 2000000
z0 = pell(2*(R+M*K),mod)[1]
assert z0 == 4063559808 and z0 % (672*7) == 0
assert mod % (672*m) == 0

def F(z,D):
    return D*(200*z*z+36+11*D)-16

z = z0 + mod*10**62
n = m+57
p,q = 53*(z//672)-73458*n, z//56-25207*n
X = 24*z//7-3775296*n
D = 2*X*X+50
assert 10**24*n**3 <= z and gcd(n,z//56) == 1
assert gcd(p,q) == 7 and gcd(X+5,X-5) == 1 and D%40 == 2
v,rem = divmod(F(z,D),100)
assert rem == 0 and [v%a for a in (8,5,11,29)] == [1,1,9,1]

p,q = p//7,q//7
d = 2*p*q
center = (200*z*z+36)*q*q
N = p*p-11*q*q
B = (p*p+11*q*q)*D+center
J = N*D-center
assert abs(J)*q <= z*N and z//q == 392
assert d*d*F(z,D) == B*B-J*J-16*d*d
assert 0 < J*J+16*d*d < 2*B-1 and isqrt(F(z,D))**2 != F(z,D)

z = 115092
assert F(z,362) == 30968090**2
assert 249554927749**2+159539423112**2 == 500*z**4+180*z*z+25
