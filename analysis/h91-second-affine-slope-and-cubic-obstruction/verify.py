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
m,mod = 1276000,34013056000
assert mod == 26656*m and pell(320*M*T,mod) == (1,0)
assert pell(320*M*T,24009216000) == (1,0)
z0 = pell(2*(R+M*K),mod)[1]
assert z0 == 32074311808 and z0%26656 == 0 and (z0//56)%5 == 3
assert gcd(1214753,m) == 1 and R > 2000000

def F(z,D):
    return D*(200*z*z+36+11*D)-16

z,n = z0+mod*10**64,2490753
p,q = 333*(z//3808)-2615382*n,z//56-954247*n
X = 136*(z//49)-120647232*n
D = 2*X*X+50
assert n%m == 1214753 and 10**30*n**3 <= z
assert gcd(n,z//56) == 1 and gcd(p,q) == 7
assert gcd(X+5,X-5) == 1 and D%40 == 2
v,rem = divmod(F(z,D),100)
assert rem == 0 and [v%a for a in (8,5,11,29)] == [1,1,4,1]
p,q = p//7,q//7
d = 2*p*q
center = (200*z*z+36)*q*q
J = (p*p-11*q*q)*D-center
B = (p*p+11*q*q)*D+center
assert z//q == 392 and 0 < J*J+16*d*d < 2*B-1
assert d*d*F(z,D) == B*B-J*J-16*d*d
assert isqrt(F(z,D))**2 != F(z,D)

z = 115092
assert F(z,362) == 30968090**2
assert 249554927749**2+159539423112**2 == 500*z**4+180*z*z+25
