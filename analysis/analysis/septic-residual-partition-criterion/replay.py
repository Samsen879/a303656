from rank7_theta_trace_corestriction import t, G, J

def ev(cs,x):
    a=0
    for c in reversed(cs): a=a*x+c
    return a

from math import comb
from sympy import Poly, Symbol

X = Symbol("X")
p = 7
def P(f):
    return Poly.from_list(list(f)[::-1], X, modulus=p)

def mul(a,b):
    c = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j] += x*y
    return c

JX = [sum(comb(j,i)*J[j]*(-t)**(j-i) for j in range(i,7))
      for i in range(7)]
L = P([t,-1])*P(G)
H = L*P(JX)
q = P([2,2,1])
assert q.is_irreducible and P(JX) == 4*P([-2,1])**4*q
assert P(G).gcd(P(G).diff()).degree() == 0

def char(a,f):
    e = (7**f.degree()-1)//2
    v, a = P([1]), a.rem(f)
    while e:
        if e&1:
            v = (v*a).rem(f)
        a = (a*a).rem(f)
        e //= 2
    z = int(v.as_expr())
    assert z in (-1,0,1)
    return z

assert char(L,q) == -1
assert [(char(H,P([-r,1])),char(P(JX),P([-r,1])))
        for r in range(7)] == [
    (-1,1),(1,-1),(0,0),(0,-1),(1,-1),(-1,1),(-1,1)
]

# Ascending nonleading coefficients. These are witnesses, not counts.
witnesses = {
    2: ([(4,1),(6,1),(5,3)], [(5,2)]),
    3: ([(2,0,0),(1,0,2)], [(3,0,1),(3,0,2)]),
    4: ([(6,0,0,2)], [(4,0,0,3)]),
    5: ([(6,0,0,0,3)], [(1,0,0,0,3)]),
    6: ([(2,0,0,0,0,0)], [(3,0,0,0,1,6)]),
    7: ([(4,0,0,0,0,0,3)], [(6,0,0,0,0,0,1)]),
}
for d,(negative,positive) in witnesses.items():
    assert len(set(negative+positive)) == len(negative+positive)
    for sign,rows in [(-1,negative),(1,positive)]:
        for a in rows:
            f = P([*a,1])
            assert f.degree() == d and f.is_irreducible
            assert (char(H,f),char(P(JX),f)) == (1,sign)

def profile(n):
    assert n
    v = 0
    while n%7 == 0:
        n //= 7
        v += 1
    return v,n%7

def profiles(x):
    j = ev(J,x-t)
    return profile((t-x)*ev(G,x)*j),profile(j)

plus,minus = t+6*7**8,t+3*7**2
assert [profiles(x) for x in (1,10,4,plus,minus)] == [
    ((0,4),(0,6)), ((2,1),(0,5)), ((0,1),(0,5)),
    ((26,4),(16,2)), ((12,2),(8,6))
]

def irreducible_control(x):
    s = [2,0,0,1]
    for u in (1,10,4,x):
        s = mul(s,[-u,1])
    m = 7**27
    out = [v+m*((((2 if j==0 else 0)-v)*pow(m,-1,4))%4)
           for j,v in enumerate(s[:-1])] + [1]
    assert out[0]%4 == 2 and all(v%2==0 for v in out[1:-1])
    assert all((a-b)%m==0 for a,b in zip(s,out))
    f = P(out)
    assert f.gcd(f.diff()).degree()==0
    assert sorted(g.degree() for g,e in f.factor_list()[1]
                  for _ in range(e)) == [1,1,1,1,3]
    return out

# Since the reductions are squarefree, the linear roots lift within
# 7^27 of the displayed abscissae. All profiles above preserve there.
Splus,Sminus = irreducible_control(plus),irreducible_control(minus)
assert (Splus[0],Sminus[0]) == (
    131424724727072108633566,131424724727069341540846
)
print("Both irreducible controls have local ordinates; resultant signs + / -.")
