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

from math import comb

JX = [sum(comb(j,i)*J[j]*(-t)**(j-i) for j in range(i,7))
      for i in range(7)]
H = mul([t,-1],mul(G,JX))
der = lambda f: [i*f[i] for i in range(1,len(f))]
N = 9
M = 7**N

def v7(a):
    if not a:
        return N
    n = 0
    while a%7 == 0:
        a //= 7
        n += 1
    return n

assert [v7(a) for a in J] == [16,8,8,5,0,0,0]
assert (v7(ev(G,t)),ev(G,t)//49%7,ev(der(G),t)%7) == (2,2,5)
assert (J[1]//7**8%7,J[0]//7**16%7,J[4]%7) == (2,4,5)
assert pow(-25,3,7) == pow(-4,3,7) == 6
assert g2 == P([-2,-2,1])
assert char(h.exquo(g2),g2) == char(jx,g2) == 1

# Arithmetic with generator T satisfying T^2 = B*T + C.
def times(a,b,m,B,C):
    u,v = a
    w,z = b
    return ((u*w+C*v*z)%m,(u*z+v*w+B*v*z)%m)

def value(f,a,m,B,C):
    y = (0,0)
    for k in reversed(f):
        u,v = times(y,a,m,B,C)
        y = ((u+k)%m,v)
    return y

def lift_g2(target):
    B = C = 2
    d = value(der(H),(0,1),7,B,C)
    inv = next((u,v) for u in range(7) for v in range(7)
               if times(d,(u,v),7,B,C)==(1,0))
    a = (0,1)
    for n in range(1,N):
        m = 7**n
        h0,h1 = value(H,a,7*m,B,C)
        delta = target-h0,-h1
        assert all(x%m==0 for x in delta)
        step = times(tuple(x//m for x in delta),inv,7,B,C)
        a = tuple(x+m*y for x,y in zip(a,step))
    u,v = a
    f = [u*u+B*u*v-C*v*v,-2*u-B*v,1]
    assert value(H,a,M,B,C)==(target,0)
    assert P(f)==g2 and value(f,a,M,B,C)==(0,0)
    return a,f

qs = [lift_g2(y) for y in (49,196)]
assert min(v7(a-b) for a,b in zip(qs[0][0],qs[1][0])) == 2
Q = [f for _,f in qs]
roots = [a for a,_ in qs]

cases = [
    ([2,2,3,1], Q, roots, 2,2,2,1),
    ([3,0,1,1], Q, roots, 2,2,2,-1),
    ([5,0,4,0,0,1], [[t*t+49,-2*t,1]], [(t,7),(t,-7)], 0,-1,1,1),
]
for U,factors,roots,B,C,e,want in cases:
    f = P(U)
    assert f.is_irreducible and char(h,f)==char(jx,f)==1
    s = U
    for b in factors:
        s = mul(s,b)
    S = [v+M*((((2 if j==0 else 0)-v)*pow(M,-1,4))%4)
         for j,v in enumerate(s[:-1])] + [1]
    assert S[0]%4==2 and all(v%2==0 for v in S[1:-1])
    for a in roots:
        assert value(S,a,M,B,C)==(0,0)
        assert min(map(v7,value(der(S),a,7**(e+1),B,C)))==e
        if e==1:
            assert min(map(v7,value(H,a,7**7,B,C)))==6
            assert min(map(v7,value(JX,a,7**5,B,C)))==4

    # Hensel moves each root by valuation >= N-e. This preserves
    # the square unit of H and the sextic norm tests described above.
    corrected = char(P(U) if e==2 else P(S),g2)
    assert char(P(S),q)==char(P(S),g20)==1
    assert corrected==want
    assert v7(ev(S,t))==(0 if e==2 else 2)
    print("q, g2, g20:", 1,corrected,1)
