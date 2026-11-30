from fractions import Fraction as F
from math import prod

ells = (103,131,151)
Q = prod(ells)
P = 127*Q
G = 72*P*P
C,U,W = 20186395111860173428050,696150,156026934144900
K,nu = C-U*((P+1)//2),C//2-16
assert C%10==0 and nu>10**22 and 4*(U+W)<C
assert 5*(K+U)>4*C and C-K-U>2 and 2*U<C-2
assert U>=2 and K+U-2*(U+W)>2
assert 2*9**10<10**10 and 2*104*5**16<2**50
assert 3**9>2*5**5 and C//5>1000

def dif(m):
    M = G*m
    H,h1,h2 = [(pow(3,a,M)+pow(5,b,M))%M
               for a,b in ((C,C),(K+U,U),(K,U+W))]
    d,t = (H-h1)%M,(h1-h2)%M
    assert d%G==t%G==0
    return d//G,t//G

assert G%5 and dif(3125)==(1875,704)
m = 25*Q
phases = [s for s in range(25) if (1+s*s)%5==0 and (1+s*s)%25]
assert len(phases)==8

for r,expected in (
    (46, ([[27,76],[36,95],[16,135]],44,64)),
    (104,([[2,4,99,101],[9,122],[17,44,107,134]],45,256)),
):
    D = 5**32+G*r*r
    assert D%5 and D<2**78 and 2*G*r*r<5*5**32
    rows = []
    for l in ells:
        d,t = dif(l)
        p = r*pow(5,nu,l)%l
        rows.append(sorted({s for s in range(l) for k in range(l)
            if (d+t*k+(1+s*s)*k*(k-1)-p*p)%l==0
            and ((2*k-1)*(1+s*s)-2*p*s+t)%l==0}))
    digits = expected[1]
    assert 5**(digits-1)<2*D*m<=5**digits
    assert (rows,digits,8*prod(map(len,rows)))==expected
    assert any(not any((s+2)%l in row for s in row)
               for l,row in zip(ells,rows))
    print(r, D, digits, expected[2])

def block_round(r,N,J,E,D,g,m):
    z = r*N
    a = (z%(2*D*m*g))//g
    q,b = divmod(a+D,2*D)
    if b==0:
        v = z%g
        q -= v*(D*g*g+E) < r*(N*E+J*D*g*g)
    return q%m

g,D,r,E,J,m = 125,7,2,1,1,103
for v,decrement in ((1,1),(3,0)):
    N = (7*g+v)//r
    x = F(1,2)+F(r*g*(N-J),2*(D*g*g+E))
    x0 = F(1,2)+F(r*N,2*D*g)
    assert 0<x0-x<F(1,2*D)
    assert x0//1-x//1==decrement
    assert block_round(r,N,J,E,D,g,m)==x//1%m

print("PASS: native veto tables and both boundary outcomes")
