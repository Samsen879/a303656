from hashlib import sha256
from math import isqrt
from pathlib import Path
from runpy import run_path

b = Path(__file__).resolve().parent
o = b/"verify_frozen.py"
n = b/"verify_nine.py"
assert sha256(o.read_bytes()).hexdigest() == "ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"
assert sha256(n.read_bytes()).hexdigest() == "17cc0683829590fd8f9afe92e7ec4e6ba2f9ed12a6315cdd18be67e2da082e06"
d = run_path(str(o))
R, M, K, T, pell = (d[k] for k in ("R","M","K","T","powring"))
run_path(str(n))
E, S = 2*(R+M*K), 2*M*T
z = pell(E,4259**2)[1]
assert pell(S,4259**2) == (1,0)
assert (2*(500*z**4+180*z*z)+73)%4259**2 == 4259*4017

p,t = 1439,719
assert p%4 == 3 and all(p%d for d in range(2,isqrt(p)+1))
assert pow(11,(p-1)//2,p) == p-1

def W(z):
    return 100*z**4+36*z*z+5

def char(z):
    return pow(z%p,(p-1)//2,p)

a,b = pell(S,p)
start = x,z = pell(E,p)
rows = []
for j in range(t):
    if W(z)%p == 0:
        r = -(100*z*z+18)*pow(22,-1,p)%p
        rows.append((j,z,r,char(r)))
    x,z = (a*x+250*b*z)%p,(a*z+b*x)%p
    assert ((x,z)==start) == (j==t-1)
assert rows == [(205,905,767,1),(327,685,672,1438),
                (335,754,672,1438),(457,534,767,1)]

q = p**3
assert pell(S*t*p*p,q) == (1,0)
a,b = pell(S*t,p*p)
assert (a,b) == (1,p*826)
for j, _, _, _ in rows:
    x,z = pell(E+S*j,p*p)
    slope = ((400*z**3+72*z)*x*(b//p))%p
    assert slope
    index = j+t*(-(W(z)//p)*pow(slope,-1,p)%p)
    if j not in (205,327):
        continue
    z = pell(E+S*index,q)[1]
    w = W(z)%q
    h = {205:932,327:808}[j]
    assert 0 < w and w%(p*p) == 0 and (p*h)**2%q == 5*w%q
    assert (index,z,w) == {
        205:(1010400,194664508,1567535797),
        327:(915614,1171047373,1604808775)
    }[j]
    if j == 205:
        y = 2631546374
        assert (11*y**4+(100*z*z+18)*y*y-4)%q == 0
    else:
        assert char(-(100*z*z+18)*pow(22,-1,p)) == p-1
    print(index,z,w)
