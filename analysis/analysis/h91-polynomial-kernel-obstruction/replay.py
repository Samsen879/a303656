from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path
from sys import argv

path = Path(argv[1])
assert sha256(path.read_bytes()).hexdigest() == (
    "5a1e64ef53410a871eaf9620fff63d2d1a570e44048910364d309854cf57fa70")
ns = run_path(str(path))
pell,W,target,E,S = (ns[k] for k in ("pell","W","target","E","S"))

p = 31
assert all(p%d for d in range(2,isqrt(p)+1))
assert 14**2%p == 10 and gcd(4*40*44*440,p) == 1
for j,r,want in ((0,19,29),(1,12,26),(2,12,22)):
    assert r*r%p == (-11)%p
    c = (178+40*r)%p
    value = (c*c-4,2-c,-2-c)[j]%p
    assert value == want and pow(value,15,p) == 30
    print("nonsquare",j,r,value)

assert 178**2+17600 < 223**2
assert (15*22500**4*10**6)**8 < 10**203
assert 2**59*690**3*10**203 < E
assert W(0) == 5 and target(0)+25 == 3**2+4**2

p,m,t = 65267,32633,8118
assert p%4 == 3 and all(p%d for d in range(2,isqrt(p)+1))
assert pell(S*m,p) == (1,0)
assert pell(S*m*p,p*p) == (1,0)

def read(t,e):
    return W(pell(E+S*t,p**e)[1])%p**e

a,b = read(t,2),read(t+m,2)
assert a == p*55953 and b%p == 0
assert (b-a)//p%p == 37887
j = -(a//p)*pow(37887,-1,p)%p
T = t+m*j
assert (j,T) == (45534,1485919140)
assert read(T,3) == 48059*p*p
assert pell(S*m*p*p,p**3) == (1,0)
print("squareful phase",T,m*p)
print("valuation two phase",T,m*p*p)
print("valuation one control",t,a//p)
