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

assert 2*pell(2)[0]-1 > 2**52
cap = 10**6
assert 2+4*cap*(2*cap+2) < 26*E
assert 820**2+17600 == 690000
assert pell(E,5) == (1,3) and pell(S,5) == (1,0)
assert (1+3**2)%5 == 0 and W(3)%5 == 4
assert W(0) == 5 and target(0)+25 == 3**2+4**2

lifts = []
for p,d,t,want in (
    (5483,2741,1790,(2806,4992,3903,10699913,686)),
    (65267,32633,8118,(55953,37887,45534,1485919140,48059)),
):
    assert p%4 == 3 and all(p%i for i in range(2,isqrt(p)+1))
    assert pell(S*d,p) == (1,0)
    assert pell(S*d*p*p,p**3) == (1,0)

    def read(j,e):
        return W(pell(E+S*j,p**e)[1])%p**e

    u,v = read(t,2),read(t+d,2)
    assert u%p == v%p == 0 and u
    slope = (v-u)//p%p
    j = -(u//p)*pow(slope,-1,p)%p
    T = t+d*j
    w = read(T,3)
    assert w and w%(p*p) == 0
    result = (u//p,slope,j,T,w//p**2)
    assert result == want
    lifts.append((T,d*p*p))
    print("lift",p,*result)

(A,M),(B,N) = lifts
assert gcd(M,N) == 1
C = A+M*((B-A)*pow(M,-1,N)%N)
assert (C,M*N) == (7746345092202937268419016,11454861165570559458861613)
for p,c in ((5483,686),(65267,48059)):
    assert W(pell(E+S*C,p**3)[1])%p**3 == c*p*p
assert 5483*65267 == 357858961
print("combined phase",C,M*N,"mandatory m divisor",5483*65267)
