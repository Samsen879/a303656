from hashlib import sha256
from math import gcd, isqrt, lcm
from pathlib import Path
from runpy import run_path

orbit = Path(__file__).with_name("frozen_orbit.py")
assert sha256(orbit.read_bytes()).hexdigest() == (
    "ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"
)
src = run_path(str(orbit))
R,M,K,T,pell = (src[x] for x in ("R","M","K","T","powring"))

def squarefree(n):
    for p in range(2,isqrt(n)+1):
        while n % (p*p) == 0:
            n //= p*p
    return n

def unit(h):
    root = isqrt(h)
    a,m,d = root,0,1
    x0,x,y0,y = 0,1,1,0
    while True:
        x0,x = x,a*x+x0
        y0,y = y,a*y+y0
        if x*x-h*y*y == 1:
            return x,y
        m = d*a-m
        d = (h-m*m)//d
        a = (root+m)//d

for a in range(1,100):
    h = squarefree(a*(200+11*a))
    if h not in (1,10):
        x,y = unit(h)
        assert x*x-h*y*y == 1 and 1 < x < 2**369

w,m = 2552059,1276000
step = lcm(5,w*w-1)
assert step == 6513005139480 and pow(w,448000,m) == 1
assert pell(2*M*T*step,w*m) == (1,0)

def check(z):
    a,b = 5*z+w,5*z-w
    D = a*a+b*b
    F = D*(200*z*z+36+11*D)-16
    v,rem = divmod(F,100)
    assert gcd(a,b) == 1 and D%40 == 2 and rem == 0
    assert [v%p for p in (8,5,11,29)] == [1,1,3,1]
    return F

check(pell(2*(R+M*K),w*m)[1])
q = 4259**2
z = pell(2*(R+M*K),q)[1]
assert (2*(500*z**4+180*z*z)+73)%q == 4259*4017

y,z = 1,0
for _ in range(12):
    y,z = 39480499*y+250*2496966*z,2496966*y+39480499*z
assert y*y-250*z*z == 1
F = check(z)
e,N,b = 2*w*w,37500,2600*w*w+1800
assert (2*N*z*z+b)**2-4*N*F == 4*((100*e-900)**2+16*N)
assert isqrt(F)**2 != F
