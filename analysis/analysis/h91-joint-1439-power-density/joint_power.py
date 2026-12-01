from fractions import Fraction
from hashlib import sha256
from math import isqrt
from runpy import run_path
from sys import argv

f = run_path(argv[1])
E,S,BASE,pell,W = (f[k] for k in ("E","S","BASE","pell","W"))
assert sha256(repr((E,S,BASE)).encode("ascii")).hexdigest() == (
    "9b254a4e3e28856666a9993ff6d4da89c555ead21e78852a1a4f4af3fe936d31")

p,T,d = 1439,719,385826307
assert p%4 == 3
for q in (p,T):
    assert all(q%i for i in range(2,isqrt(q)+1))
assert pell(S,p) == (655,1089) and pell(S*T,p) == (1,0)
assert pell(S*T,p*p) == (1,826*p)

def raw(t,m):
    return W(pell(E+S*t,m)[1])%m

H = {t for t in range(T) if raw(t,p)==0}
assert H == {205,327,335,457}
K = {(t-d)%T for t in H}
assert H&K == {205,335} and len(H^K) == 4 and T-len(H|K) == 713
x = pell(S*d,p**4)[0]
assert (x**4-12322*x*x+7921)%p**4 == 179*p**3

def lift(t,k):
    for i in range(1,k):
        q = p**i
        step = T*p**(i-1)
        a,b = raw(t,p*q),raw(t+step,p*q)
        assert a%q == b%q == 0
        t += step*((-(a//q))*pow((b-a)//q,-1,p)%p)
    return t

for a,b,slopes,pivot,center in (
    (205,327,(516,791),456,238977830),
    (335,457,(648,923),1201,1463853418),
):
    assert (a+d)%T == b
    assert tuple((raw(t+T,p*p)-raw(t,p*p))//p%p
                 for t in (a,b)) == slopes
    n = E+S*a
    x,z = pell(S*d,p)
    y,w = pell(2*n+S*d,p)
    r = pell(2*n,p)[0]
    assert z*w%p and (x*y+89)%p==0 and (2*r*x*x+178)%p==pivot
    assert lift(a,3) == center and (lift(b,3)-center-d)%(T*p*p)==0
    assert raw(center,p**3) == raw(center+d,p**3) == 0

def valuation_and_unit(x):
    assert x
    k = 0
    while x%p == 0:
        k += 1
        x //= p
    return k,x%p

for t,want in (
    (2045041,((2,1273),(2,175))),
    (238977830,((3,1007),(3,1346))),
    (1197273090626,((4,266),(3,1272))),
    (406694590757,((3,853),(4,449))),
    (1463853418,((3,400),(3,268))),
    (1058546216708,((4,524),(3,853))),
    (267967716839,((3,1272),(4,606))),
):
    assert tuple(valuation_and_unit(raw(u,p**5)) for u in (t,t+d)) == want

density = (713+4*Fraction(1,p+1)+2*Fraction(p-1,p*p))/T
assert density == Fraction(531515772361,535985423640)
print("deep common classes",238977830,1463853418,"mod",T*p*p)
print("local joint density",density)
