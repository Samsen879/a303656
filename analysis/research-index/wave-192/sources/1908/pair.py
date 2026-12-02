from hashlib import sha256
from math import gcd, isqrt
from runpy import run_path
from sys import argv

f = run_path(argv[1])
E,S,BASE,pell,W = (f[k] for k in ("E","S","BASE","pell","W"))
assert sha256(repr((E,S,BASE)).encode("ascii")).hexdigest() == (
    "9b254a4e3e28856666a9993ff6d4da89c555ead21e78852a1a4f4af3fe936d31")
assert E%2 == S%2 == 0 and BASE[0]%2 == 1 and BASE[0]%25 == 24

def C(x):
    return x**4-12322*x*x+7921

def raw(t,m):
    return W(pell(E+S*t,m)[1])%m

def reads(t,d,m):
    x,z = pell(S*d,m)
    y,v = pell(2*E+S*(2*t+d),m)
    return z,v,(x*y+89)%m,C(x)%m

for p,w in ((2,1),(3,2),(5,4),(11,5),(23,5),(89,5)):
    assert pell(S,p) == (1,0) and raw(0,p) == w

for n,g in ((0,1),(1,2),(3,1)):
    a,b = pell(n)[1],pell(n+g)[1]
    x,z = pell(g)
    y,v = pell(2*n+g)
    assert 5*(W(b)-W(a)) == 2*z*v*(x*y+89)
for t,d in ((0,1),(208,563),(1400105,1763149)):
    _,_,L,c = reads(t,d,200)
    assert gcd(gcd(L,c),200) == 10

p,T = 3061,1531
for q in (p,T):
    assert all(q%d for d in range(2,isqrt(q)+1))
assert pell(2*S,p) != (1,0) and pell(2*S*T,p) == (1,0)
assert pell(2*S*T,p*p) != (1,0) and pell(2*S*T*p,p*p) == (1,0)

for d,kind,want in (
    (1531,0,(0,603,2446,1722)),
    (269,1,(2458,0,2446,1473)),
    (563,2,(1823,2084,0,0)),
):
    assert reads(208,d,p) == want
    assert raw(208,p) == raw(208+d,p) == 0
    assert [i for i,x in enumerate(want[:3]) if x==0] == [kind]

def cross(t,d,k):
    m = p**k
    z,v,L,c = reads(t,d,m)
    assert z%p and v%p and L == c == 0
    assert raw(t,m) == raw(t+d,m) == 0

assert reads(0,563,p) == (1823,1440,1777,0)
assert [raw(t,p) for t in (0,563)] == [2599,1271]
for t in (208,1445):
    cross(t,563,1)
assert reads(0,563,p*p)[3] == 7707598
print("cross",p,"shift",563,"mod",T,"starts", (208,1445))

for t in (1400105,1525353):
    cross(t,1763149,2)
assert [raw(t,p**3)//p**2 for t in
        (1400105,3163254,1525353,3288502)] == [2048,1174,1913,230]
assert reads(0,1763149,p**3)[3] == 7420819032
print("cross",p*p,"shift",1763149,"mod",T*p,
      "starts", (1400105,1525353))
