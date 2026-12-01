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
assert char(h.exquo(q),q) == char(P([t,-1])*P(G),q) == -1

def times(a,b,m):
    u,v = a
    w,z = b
    return ((u*w-2*v*z)%m,(u*z+v*w-2*v*z)%m)

def value(f,a,m):
    y = (0,0)
    for k in reversed(f):
        u,v = times(y,a,m)
        y = ((u+k)%m,v)
    return y

der = lambda f: [i*f[i] for i in range(1,len(f))]
d = value(der(H),(0,1),7)
inv = next((u,v) for u in range(7) for v in range(7)
           if times(d,(u,v),7)==(1,0))

N = 27
M = 7**N

def quadratic(target):
    a = (0,1)
    for n in range(1,N):
        m = 7**n
        h0,h1 = value(H,a,7*m)
        w = target-h0,-h1
        assert all(z%m==0 for z in w)
        step = times(tuple(z//m for z in w),inv,7)
        a = tuple(x+m*y for x,y in zip(a,step))
    u,v = a
    f = [u*u-2*u*v+2*v*v,-2*u+2*v,1]
    assert value(H,a,M)==(target,0)
    assert value(f,a,M)==(0,0) and P(f)==q
    return a,f

cases = [
    ((1,0,2), [1,t+3*49],  [49],     2,  1),
    ((1,3,4), [1,t+6*7**8],[49],     8, -1),
    ((2,2,3), [],          [49,196], 0,  1),
]
for cubic,xs,targets,n,want in cases:
    U = [*cubic,1]
    f = P(U)
    assert f.is_irreducible and char(h,f)==1
    norm_sign = char(jx,f)
    for x in xs:
        j = ev(J,x-t)
        vh,uh = profile((t-x)*ev(G,x)*j)
        vj,uj = profile(j)
        assert max(vh,vj)<N and vh%2==vj%2==0
        assert pow(uh,3,7)==1
        norm_sign *= 1 if pow(uj,3,7)==1 else -1
        U = mul(U,[-x,1])

    s = U
    qs = [quadratic(y) for y in targets]
    for _,b in qs:
        s = mul(s,b)
        norm_sign *= -1
    assert norm_sign==1

    S = [v+M*((((2 if i==0 else 0)-v)*pow(M,-1,4))%4)
         for i,v in enumerate(s[:-1])] + [1]
    assert S[0]%4==2 and all(v%2==0 for v in S[1:-1])
    assert all(ev(S,x)%M==0 and ev(der(S),x)%7 for x in xs)
    for a,_ in qs:
        assert value(S,a,M)==(0,0)
        dv = value(der(S),a,7**3)
        assert min(profile(v)[0] for v in dv if v) == (
            0 if len(qs)==1 else 2
        )
    if len(qs)==2:
        diff = [a-b for a,b in zip(qs[0][0],qs[1][0])]
        assert min(profile(v)[0] for v in diff if v)==2

    assert profile(ev(S,t))[0]==n
    assert char(P(U),q)*(-1)**len(qs)==want
    assert (char(P(S),g2),char(P(S),g20))==(1,1)
    print(cubic, "local ordinate and norm pass; q bit", want)
