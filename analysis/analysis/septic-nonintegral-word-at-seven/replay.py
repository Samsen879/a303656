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

phi = P([1,0,1])
assert phi.is_irreducible
assert [pow(int(q.eval(r))%7,3,7) for r in (1,2,3,4)] == [6]*4

cases = [
    ([1],     [5,0,4,0,0,1],     ( 1, 1,1)),
    ([1,2],   [2,2,3,1],         ( 1, 1,1)),
    ([1,2,3], [-t-6*7**8,1],     (-1,-1,1)),
]
N = 32
M = 7**N
for depths,B,word in cases:
    b = len(B)-1
    D = 2*sum(depths)
    base = B
    for m in depths:
        base = mul(base,[1,0,7**(2*m)])
    assert len(base)==8 and base[-1]==7**D

    # The monic rational support is A/7**D.
    A = [u+M*((((2 if i==0 else 0)-u)*pow(M,-1,4))%4)
         for i,u in enumerate(base[:-1])] + [base[-1]]
    assert A[-1]%2 and A[0]%4==2 and all(u%2==0 for u in A[1:-1])
    assert A[0]%7 and P(A)==P(B)

    for m in depths:
        shift = b*m+sum(2*(m-j) for j in depths if j<m)
        assert N+shift-7*m>=1
        scaled = []
        for i,u in enumerate(A):
            e = shift-i*m
            if e>=0:
                scaled.append(u*7**e)
            else:
                v,r = divmod(u,7**(-e))
                assert r==0
                scaled.append(v)
        zeros = b+2*sum(j<m for j in depths)
        assert P(scaled).monic()==P([0]*zeros+[1,0,1])

    if b>1:
        f = P(B)
        assert f.is_irreducible and char(h,f)==char(jx,f)==1
    else:
        x = -B[0]
        j = ev(J,x-t)
        assert profile((t-x)*ev(G,x)*j)==(26,4)
        assert profile(j)==(16,2)
        assert ev(A,x)%M==0
        assert ev([i*A[i] for i in range(1,8)],x)%7

    assert tuple(char(P(B),f) for f in (q,g2,g20))==word
    print(depths, D, word)
