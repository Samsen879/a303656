from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt, prod

G = 9796248
pr = (7,11,19,31)
d0s = (17,35,53)

def order(a,p):
    assert gcd(a,p) == 1
    x,j = a%p,1
    while x != 1:
        x,j = x*a%p,j+1
    return j

assert G == 216*prod(pr) and gcd(G,81) == 27
assert [order(5,p) for p in pr] == [6,5,9,3]
assert [pow(5,d,81) for d in d0s] == [11,38,65]

def local(p,k):
    return 1-F(1,p*p)+F(int(k%order(5,p)==0),p)

const = prod(1+F(1,p)-F(1,p*p) for p in (7,19,31))
xi = const*(1-F(1,121)+F(1,55))
assert xi == F(229484879,186990419)
assert xi/2187 == F(229484879,408948046353)
for a in d0s:
    for b in d0s:
        if a != b:
            val = sum(prod(local(p,a+54*j-b) for p in pr)
                      for j in range(5))/5
            assert val == xi
print("fixed factor and coefficient",xi,xi/2187)

def rownum(b,s):
    return prod(p+1-p*int((b-s)%p==0) for p in pr)

X = 3**80
ss = [X+5**d for d in d0s]
for d in (35,35+54*3):
    t = X+5**d
    crt_mean = F(sum(rownum(b,ss[0])*rownum(b,t)
                     for b in range(11,G,216)),(G//216)*prod(pr)**2)
    assert crt_mean == prod(local(p,d-17) for p in pr)
    print("actual coarse residues, d and pair weight",d,crt_mean)

m = G//27
def square_witness(u):
    if u < 0:
        return None
    for x in range(isqrt(u)+1):
        y = isqrt(u-x*x)
        if y*y == u-x*x:
            return x,y
    return None

us = [(11-s)*pow(81,-1,m)%m for s in ss]
assert us == [263933,296917,66029]
targets = [s+81*u for s,u in zip(ss,us)]
assert all(X<n<=2*X and n%G==11 for n in targets)

def bit(n,s):
    t = n-s
    if t < 0:
        return 0
    assert t%27 == 0
    if t%81:
        return 0
    return int(square_witness(t//81) is not None)

v = [[bit(n,s) for n in targets] for s in ss]
assert v == [[int(i==j) for j in range(3)] for i in range(3)]
cross = [sum((x-F(1,3))*(y-F(1,3)) for x,y in zip(a,b))/3
         for a,b in combinations(v,2)]
assert cross == [F(-1,9)]*3
print("selected targets, mod 81, witnesses, cross",
      [n%81 for n in targets],[square_witness(u) for u in us],cross)

rows = [(6271,19),(8971,23)]
assert all(order(5,p)==ell for p,ell in rows)
period = 5*19*23
xi2 = xi*prod(1-F(1,p*p)+F(1,p*ell) for p,ell in rows)

def extra(k):
    return prod(1-F(1,p*p)+F(int(k%ell==0),p) for p,ell in rows)

actual = sum(const*local(11,17+54*j-35)*extra(17+54*j-35)
             for j in range(period))/period
assert actual == xi2
print("growing-prefix period and exact coefficient",period,xi2/2187)
