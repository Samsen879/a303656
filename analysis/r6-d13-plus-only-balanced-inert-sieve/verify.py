from collections import Counter
from functools import cache
from hashlib import sha256
from math import gcd, isqrt, prod
from pathlib import Path
import json
import sys

N = 22610
B,C = 3**92378,3**N
A,S = (B-C)//2,(B+C)//2
V = isqrt(2*B*B+25)
I = (7,11,19,23,31,101399)
E = (20748,45220,13260,184756,15708,20020,12540)
assert all(all(p%d for d in range(2,isqrt(p)+1)) for p in I)

def exact(n,d):
    q,r = divmod(n,d)
    assert r == 0
    return q

def vp(n,p):
    i = 0
    while n%p == 0:
        n //= p
        i += 1
    return i

def ds(n):
    return sorted({v for i in range(1,isqrt(n)+1)
                   if n%i == 0 for v in (i,n//i)})

@cache
def phi(n):
    return exact(3**n-1,prod(phi(i) for i in ds(n)[:-1]))

@cache
def mu(n):
    return 1 if n == 1 else -sum(map(mu,ds(n)[:-1]))

def traces(n,p,r):
    c = 169*pow(p,2*r,p)
    g = pow(exact(n,p**r),2,p)
    return [(c*x*x+g*pow(x,-2,p))%p for x in range(1,p)]

assert [vp(A,p) for p in I] == [1,0,2,0,0,0]
assert [S%p for p in I] == [2,3,9,7,28,30875]
expected = {7:[([],4)]*2,11:[([],4)],19:[([],14),([11,13],0),([],14)],
            23:[([],14)],31:[([],18)]}
for p in I[:-1]:
    targets = {pow(3,e,p) for e in E}
    plus = set(traces(S,p,0))
    got = []
    for r in range(vp(A,p)+1):
        minus = traces(A,p,r)
        counts = {R:sum(pow((R+t)*pow(26,-1,p)%p,2,p) not in targets
                        for t in minus) for R in plus}
        got.append((sorted(R for R in counts if not counts[R]),min(counts.values())))
    assert got == expected[p]
assert 101399-1-8*len(E) == 101342
assert (vp(A,2),vp(A,13),(A//13)%13,S%13) == (4,1,4,9)
assert S%2 and S*S%128 == 113 and (A//16)**2%32 == 25
assert 28*(V-A) < 53*S and pow(3,3,13) == 1

ind = {pow(2,j,19):j%9 for j in range(18)}
assert len(ind) == 18 and ind[3] == 4
def lam(n):
    return ind[n%19]

dead = {5,6,7}
assert [(169*pow(2,2*j,19)+81*pow(2,-2*j,19))%19
        for j in range(9)] == [3,17,17,3,10,11,13,11,10]
assert all(sum((k+4*j)%9 in dead for j in range(i,9,3)) == 1
           for k in range(9) for i in range(3))

def modphi(s,p):
    z = 1
    for k in ds(s):
        u = (pow(3,8*k,p)+1)%p
        assert u
        z = z*pow(u,mu(s//k),p)%p
    return z

W19,W13 = {},{}
for s in ds(8721):
    a,b = modphi(s,19),modphi(s,13)
    assert (a,b) == (phi(16*s)%19,phi(16*s)%13)
    if lam(a):
        W19[16*s] = lam(a)
    if b != 1:
        W13[16*s] = b
assert W19 == {16:6,48:6,144:7,272:4,816:8,2448:6}
assert W13 == {16:10,48:8,272:3,816:9}

d = exact(3**13*23676985187207678801*
          prod(phi(j) for j in (272,304,816,2448,2736,8208,139536)),
          1155979998277555969873265235621575441*5641553)
e = exact(S,d)
def alt(ids):
    return exact(e,prod(gcd(e,phi(j)) for j in ids))*gcd(d,phi(144))

dm,dp = alt((2736,8208)),alt((16,48,8208))
for da,l,k,r,a13 in ((d,13,3,3,10),(dm,22597,5,11,4),(dp,22597,4,10,1)):
    ea = exact(S,da)
    R = 169*da*da+ea*ea
    assert R < 26*(V-A)
    assert (vp(da,3),lam(da),R%19,da*pow(5,-1,13)%13) == (l,k,r,a13)
    core = exact(da,3**l)
    ok = [j for j in range(l%3,9,3) if (lam(core)+4*j)%9 not in dead]
    assert len(ok) == 2 and (l%9 in ok) == (k not in dead)
    print("control",l,k,r,a13,ok)

if len(sys.argv)>1:
    raw = Path(sys.argv[1]).read_bytes()
    assert sha256(raw).hexdigest() == (
        "8706f9f7ce169b2c8c66eda10519cedd9144b88845a2d6eb6c6c5cf0f7509fff")
    J = (144,272,304,432,816,912,2448,2736,5168,7344,8208,15504,46512,139536)
    seen,count = set(),Counter()
    for rec in json.loads(raw)["catalogue"]:
        q,l,m = (rec[k] for k in ("q","ell","mask"))
        assert 1<=l<N and 0<=m<1<<len(J) and (q,l,m) not in seen
        seen.add((q,l,m))
        js = [n for i,n in enumerate(J) if m>>i&1]
        x = (lam(q)+4*l+sum(W19.get(i,0) for i in js))%9
        y = q*pow(3,l,13)*prod(W13.get(i,1) for i in js)%13
        assert y == rec["d_mod13"]
        assert lam(q*pow(3,l,19)*prod(phi(i)%19 for i in js)) == x
        count[y,x in dead] += 1
    rejected = sum(count[i,True] for i in range(1,13))
    assert len(seen)==8881 and rejected==2882
    assert (count[11,True],count[11,False])==(197,261)
    print("catalogue",rejected,len(seen)-rejected)