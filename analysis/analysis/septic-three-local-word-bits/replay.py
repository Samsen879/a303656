from rank7_theta_trace_corestriction import t, G, J

def ev(cs,x):
    a=0
    for c in reversed(cs): a=a*x+c
    return a

from math import comb
from sympy import Poly, Symbol

X = Symbol("X")
def P(a):
    return Poly.from_list(list(a)[::-1], X, modulus=7)

def mul(a,b):
    z = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            z[i+j] += x*y
    return z

def profile(a):
    assert a
    n = 0
    while a%7 == 0:
        a //= 7
        n += 1
    return n,a%7

def char(a,f):
    y,a,n = P([1]),a.rem(f),(7**f.degree()-1)//2
    while n:
        if n&1:
            y = (y*a).rem(f)
        a = (a*a).rem(f)
        n //= 2
    z = int(y.as_expr())
    assert z in (-1,0,1)
    return z

gx = P(G)
fac = gx.factor_list()[1]
assert all(e==1 for _,e in fac)
assert sorted(f.degree() for f,_ in fac) == [1,1,2,3,20]
g2,g20 = [next(f for f,_ in fac if f.degree()==d) for d in (2,20)]
q = P([2,2,1])
jx = P([sum(comb(j,i)*J[j]*(-t)**(j-i) for j in range(i,7))
        for i in range(7)])
h = P([t,-1])*gx*jx
assert q.is_irreducible and jx == 4*P([-2,1])**4*q
assert gx.gcd(jx).monic() == P([-2,1])
assert profile(ev(G,t)) == (2,2)
assert ev([i*G[i] for i in range(1,len(G))],t)%7 == 5
assert [profile(a) for a in J[:2]] == [(16,4),(8,2)]
assert [profile(a)[0] for a in J] == [16,8,8,5,0,0,0]
assert J[4]%7 == 5 and pow(-25,3,7) == pow(-4,3,7) == 6

xs = [1,10,4,t+3*7**2]
for x in xs:
    j = ev(J,x-t)
    v,u = profile((t-x)*ev(G,x)*j)
    assert v<27 and v%2==0 and pow(u,3,7)==1

cases = [
    ((2,2,3),( 1, 1)), ((1,3,4),(-1, 1)),
    ((6,3,6),( 1,-1)), ((2,4,5),(-1,-1)),
]
for a,want in cases:
    s = [*a,1]
    f = P(s)
    assert f.is_irreducible and (char(h,f),char(jx,f)) == (1,1)
    for x in xs:
        s = mul(s,[-x,1])
    m = 7**27
    S = [b+m*((((2 if j==0 else 0)-b)*pow(m,-1,4))%4)
         for j,b in enumerate(s[:-1])] + [1]
    assert S[0]%4==2 and all(b%2==0 for b in S[1:-1])
    assert all((a-b)%m==0 for a,b in zip(S,s))
    assert P(S).gcd(P(S).diff()).degree()==0
    assert profile(ev(S,t))[0]==2
    assert char(P(S),q)==1
    assert (char(P(S),g2),char(P(S),g20)) == want
    print(a,want)
