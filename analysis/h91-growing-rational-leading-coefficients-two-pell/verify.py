from hashlib import sha256
from math import gcd
from pathlib import Path
from runpy import run_path

orbit = Path(__file__).with_name("frozen_orbit.py")
assert sha256(orbit.read_bytes()).hexdigest() == (
    "ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"
)
s = run_path(str(orbit))
R,M,K,T,pell = (s[x] for x in ("R","M","K","T","powring"))
p,w,m,J = 5483,2552059,1276000,6513005139480
c,ell0,S = m*w,2*(R+M*K),2*M*T*J
assert pell(S,c) == (1,0) and pow(w,448000,m) == 1
assert gcd(S//2,2741*p) == gcd(c,p) == 1
assert ell0 > 10**116
assert pow(10,(p-1)//2,p) == 1 and pow(11,(p-1)//2,p) == p-1
assert pell(ell0,p**4)[1] == 209001395829585

for j in (4,5):
    d = p**j
    q = 2741*d
    r = (-(ell0//2)*pow(S//2,-1,q)) % q
    n = d**4+(r-d**4)%q
    ell = ell0+S*n
    assert ell%((p-1)*d) == 0 and d**4 <= ell
    for i in range(4,j+1):
        b = p**i
        z = pell(ell,b*c)[1]
        assert z%b == 0
        A = 5*b+c
        x = A*(z//b)
        assert gcd(A,b) == 1 and x%c == 5*z%c and gcd(x,w) == 1
        D = 2*(x*x+w*w)
        F = D*(200*z*z+36+11*D)-16
        v,rem = divmod(F,100)
        assert D%40 == 2 and rem == 0
        assert [v%t for t in (8,5,11,29)] == [1,1,3,1]
        H = 100*b*b+11*A*A
        assert H < 500*b*b and pow(H,(p-1)//2,p) == p-1
    q = 4259**2
    z = pell(ell,q)[1]
    assert (2*(500*z**4+180*z*z)+73)%q == 4259*4017
