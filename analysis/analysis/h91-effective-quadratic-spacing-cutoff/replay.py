from hashlib import sha256
from math import isqrt
from pathlib import Path
from runpy import run_path
from sys import argv

path = Path(argv[1])
assert sha256(path.read_bytes()).hexdigest() == (
    "5a1e64ef53410a871eaf9620fff63d2d1a570e44048910364d309854cf57fa70")
ns = run_path(str(path))
pell,W,E,S = (ns[k] for k in ("pell","W","E","S"))

def cutoff(R):
    return 800*(6*R+5)**2

def certified_factor(n):
    return (isqrt(n//800)-5)//6

# The worst linear-to-quadratic comparisons occur at L = 11.
L = 11
assert 2*L+3 <= 3*L and 30*L+3 <= 31*L
assert 772*L**2+17*L < 800*L**2
assert 2*pell(2)[0]-1 > 10**15

R = certified_factor(E)
assert cutoff(R) <= E < cutoff(R+1)
assert R > 10**112
print("certified factor at E",R)

t,tt = 1,10**112+1
n,ell = E+S*t,S*(tt-t)
assert n >= cutoff(10**112) and n <= ell <= 10**112*n
p = 677
assert all(p%d for d in range(2,isqrt(p)+1))
x,y = (W(pell(E+S*j,p)[1]) % p for j in (t,tt))
assert (x,y)==(27,550) and x*y%p and pow(x,338,p)!=pow(y,338,p)
print("frozen control",p,x,y)
