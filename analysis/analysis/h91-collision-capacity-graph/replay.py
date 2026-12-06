from fractions import Fraction
from hashlib import sha256
from math import comb, isqrt
from pathlib import Path
from runpy import run_path
from sys import argv

path = Path(argv[1])
assert sha256(path.read_bytes()).hexdigest() == (
    "5a1e64ef53410a871eaf9620fff63d2d1a570e44048910364d309854cf57fa70")
ns = run_path(str(path))
pell, W, E, S = (ns[k] for k in ("pell", "W", "E", "S"))

r = Fraction(1, 1000)
def lo(r):
    return 1-178*r-r*r
def hi(r):
    return 1+178*r+r*r

rb, rib = hi(r*r)/lo(r), hi(r)/lo(r*r)
a0, a1 = 17600*r*r/lo(r)**2, 17600*r**4/lo(r*r)**2
ss = (2/(2-a0-a1))**2
assert rb < Fraction(122,100) and rib < Fraction(118,100)
assert a0 < Fraction(27,1000) and a1 < Fraction(1,10**6)
assert ss < Fraction(103,100)
assert 1+rb**2*ss+2*r*r*(1+ss)+r**4*(1+ss*rib**2) < 4

L = 11
assert 30*L+3 <= 31*L and 772*L**2+17*L < 800*L**2
assert 2*pell(2)[0]-1 > 10**15 > 4*550**2
assert E > 2000**2 and S > 0 and 36*800 < 170**2

def successor(t):
    n = E+S*t
    R = (isqrt(n//800)-5)//6
    return t+n*R//S+1

def predecessor(y):
    lo, hi = -1, y+1
    while hi-lo > 1:
        mid = (lo+hi)//2
        if successor(mid) <= y:
            lo = mid
        else:
            hi = mid
    return lo

def capacities(H):
    result, y = [], H-1
    while y >= 0:
        y = predecessor(y)
        if y >= 0:
            result.append(y+1)
    return result

def edges(k, A):
    return sum(comb(j-1,k-2)*a for j,a in enumerate(A,1) if j>=k-1)

B = successor(0)
C = successor(B)
assert capacities(B) == [] and capacities(B+1) == [1]
assert capacities(C) == [B] and capacities(C+1) == [B+1,1]
assert edges(2,capacities(C+1)) == B+2
assert edges(3,capacities(C+1)) == 1

p = 677
assert all(p%d for d in range(2,isqrt(p)+1))
x,y = (W(pell(E+S*t,p)[1])%p for t in (0,B))
assert (x,y) == (231,246)
assert (pow(x,338,p),pow(y,338,p)) == (676,1)
print("boundary",B,p,x,y)
print("triple terminal digits and prefix",len(str(C)),str(C)[:20])
