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
    c = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j] += x*y
    return c

JX = [sum(comb(j,i)*J[j]*(-t)**(j-i) for j in range(i,7))
      for i in range(7)]
q = P([2,2,1])
H = P([t,-1])*P(G)*P(JX)
assert q.is_irreducible and P(JX) == 4*P([-2,1])**4*q
assert [pow(int(q.eval(r))%7,3,7) for r in (1,2,3,4)] == [6]*4

def char(a,f):
    y, a, e = P([1]), a.rem(f), (7**f.degree()-1)//2
    while e:
        if e&1:
            y = (y*a).rem(f)
        a = (a*a).rem(f)
        e //= 2
    z = int(y.as_expr())
    assert z in (-1,0,1)
    return z

def profile(n):
    assert n
    v = 0
    while n%7 == 0:
        n //= 7
        v += 1
    return v,n%7

assert [profile(j)[0] for j in J] == [16,8,8,5,0,0,0]
assert profile(ev(G,t))[0] == 2
# Intermediate coefficients lie above the sloped edges and on the unit edge.
vertices = [(0,16),(1,8),(4,0),(6,0)]
for (a,u),(b,v) in zip(vertices,vertices[1:]):
    for j in range(a+1,b):
        assert (b-a)*profile(J[j])[0] >= (b-j)*u+(j-a)*v+int(u != v)

cases = [
    ([2,0,0,1], t+6*7**8, -1, 8, 131424724727072108633566),
    ([3,0,1,1], t+3*7**2,  1, 2, 131424724727069732171726),
]
for cubic,x,sign,n,const in cases:
    f = P(cubic)
    assert f.is_irreducible
    assert (char(H,f),char(P(JX),f)) == (1,sign)

    s = cubic
    rsign = sign
    for a in (1,10,4,x):
        j = ev(J,a-t)
        vh,uh = profile((t-a)*ev(G,a)*j)
        vj,uj = profile(j)
        assert vh < 27 and vj < 27
        assert vh%2 == vj%2 == 0 and pow(uh,3,7) == 1
        rsign *= 1 if pow(uj,3,7)==1 else -1
        s = mul(s,[-a,1])
    assert rsign == 1

    m = 7**27
    S = [a+m*((((2 if i==0 else 0)-a)*pow(m,-1,4))%4)
         for i,a in enumerate(s[:-1])] + [1]
    assert S[0] == const and S[0]%4 == 2
    assert all(a%2==0 for a in S[1:-1])
    assert all((a-b)%m==0 for a,b in zip(s,S))
    assert P(S).gcd(P(S).diff()).degree() == 0
    # The four simple linear roots lift within 7^27 of their controls.
    assert profile(ev(S,t))[0] == n
    assert char(P(S),q) == sign
    print("ordinate and scalar norm pass; quadratic word sign =",sign)
