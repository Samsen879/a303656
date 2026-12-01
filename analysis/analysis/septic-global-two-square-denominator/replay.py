from rank7_theta_trace_corestriction import t, G, J

def ev(cs,x):
    a=0
    for c in reversed(cs): a=a*x+c
    return a

from rank7_theta_trace_corestriction import mul

from math import comb
from sympy import Poly, Symbol

X = Symbol("X")
def P(a,p):
    return Poly.from_list(list(a)[::-1], X, modulus=p)

def factors(f):
    rows = f.factor_list()[1]
    assert all(e==1 for _,e in rows)
    return [g for g,_ in rows]

def chi(a,f):
    p = int(f.get_modulus())
    y,a,n = P([1],p),a.rem(f),(p**f.degree()-1)//2
    while n:
        if n&1:
            y = (y*a).rem(f)
        a = (a*a).rem(f)
        n //= 2
    z = int(y.as_expr())
    assert z in (-1,0,1)
    return z

JX = [sum(comb(j,i)*J[j]*(-t)**(j-i) for j in range(i,7))
      for i in range(7)]
assert [sorted(f.degree() for f in factors(P(G,p)))
        for p in (2,5)] == [[8,19],[10,17]]
assert P(J,73).is_irreducible

T11,G11,J11 = P([-t,1],11),P(G,11),P(JX,11)
H11 = -T11*G11*J11
gs = sorted(factors(G11),key=lambda f:(f.degree(),-int(f.nth(2))))
js = sorted(factors(J11),key=lambda f:f.degree())
assert H11.degree()==34 and H11.gcd(H11.diff()).degree()==0
assert [f.degree() for f in gs+js]==[1,3,3,7,13,2,4]

def word11(f):
    signs = []
    for b in [T11]+gs+js:
        s = (chi(-H11.exquo(b),b) if f==b else
             chi(b,f)*(-1)**(b.degree()*f.degree()))
        signs.append(s)
    return tuple([s*signs[0] for s in signs[1:6]]+signs[6:])

linears = [r for r in range(11)
           if chi(H11,P([-r,1],11))>=0
           and word11(P([-r,1],11))[-2:]==(1,1)]
assert linears==[3]

F7 = [1,0,2,1,1]
x7 = t+3*49
B7 = mul(F7,[-x7,1])
f7,b7 = P(F7,7),P(B7,7)
t7,g7,j7 = P([-t,1],7),P(G,7),P(JX,7)
assert f7.is_irreducible and chi(-t7*g7*j7,f7)==1
assert chi(j7,f7)==-1 and chi(b7,P([2,2,1],7))==1
j = ev(J,x7-t)
h = (t-x7)*ev(G,x7)*j
assert h%7**12==j%7**8==0
assert (h//7**12%7,j//7**8%7)==(2,6)
assert ev(B7,t)%49==0 and ev(B7,t)//49%7==6
assert (ev(G,t)//49%7,ev([i*G[i] for i in range(1,28)],t)%7)==(2,5)
assert pow(2*pow(3,-1,7),3,7)==6
for f in factors(g7):
    if f!=t7:
        assert chi(b7,f)==1
        # Denominator sign is -1 in odd degree, +1 in even degree.

def crt(rows):
    x,m = 0,1
    for a,b in rows:
        x += m*((a-x)*pow(m,-1,b)%b)
        m *= b
    return x

from collections import Counter
from itertools import combinations_with_replacement, product
from math import comb, prod

JX = [sum(comb(j,i)*J[j]*(-t)**(j-i) for j in range(i,7))
      for i in range(7)]

def model(p):
    T,g,j = P([-t,1],p),P(G,p),P(JX,p)
    H = -T*g*j
    assert H.degree()==34 and H.gcd(H.diff()).degree()==0
    gs,js = factors(g),factors(j)
    branch = [T]+gs+js
    target = {s: tuple([(-1)**b.degree() for b in gs] +
                       [s**b.degree() for b in js]) for s in (-1,1)}

    def word(f):
        a = [chi(-H.exquo(b),b) if f==b else
             chi(b,f)*(-1)**(b.degree()*f.degree()) for b in branch]
        return tuple(c*a[0]**(b.degree()%2)
                     for c,b in zip(a[1:],branch[1:]))
    return H,j,target,word

from math import comb, isqrt, prod

primes = (673,863,694635737,45456921049)
assert all(p%2 and all(p%d for d in range(3,isqrt(p)+1,2))
           for p in primes)
assert J[6] == (4*prod(primes))**2
assert [p for p in primes if p%4==3] == [863]
assert J[5]%863 == 589 and ev(G,t)*J[0]%863

def profile(a,p):
    assert a
    n = 0
    while a%p==0:
        a //= p
        n += 1
    return n,a%p

Gp = [i*G[i] for i in range(1,len(G))]
for p,vg,jv,units in [
    (3,(2,1),[16,8,8,6,0,0,0],(1,1,1,1)),
    (7,(2,2),[16,8,8,5,0,0,0],(5,2,5,4)),
]:
    assert profile(ev(G,t),p)==vg
    assert [profile(a,p)[0] for a in J]==jv
    g1,j1,j4,j0 = units
    assert (ev(Gp,t)%p,J[1]//p**8%p,J[4]%p,J[0]//p**16%p)==units
    assert pow(-g1*j4,(p-1)//2,p)==p-1
    assert pow(-vg[1]*j1,(p-1)//2,p)==p-1

JX = [sum(comb(j,i)*J[j]*(-t)**(j-i) for j in range(i,7))
      for i in range(7)]
H = mul([t,-1],mul(G,JX))
for depth,want in [(1,(-33,274)),(2,(-66,693))]:
    d = 863**depth
    n,u = profile(sum(a*d**(34-i) for i,a in enumerate(H)),863)
    assert (n-34*depth,u)==want
assert pow(693,431,863)==1

def lines(xs):
    b = [1]
    for x in xs:
        b = mul(b,[-x,1])
    return b

r47 = [1,48,37]
panel = [(23,[1,4,0,1]),(31,[2,13,6,1]),(47,lines(r47))]
for p,b in panel[:2]:
    h,j,target,word = model(p)
    f = P(b,p)
    assert f.is_irreducible and chi(h,f)==1 and word(f)==target[1]
h,j,target,word = model(47)
assert word(P([-37,1],47))==target[1]  # Other residue occurs twice.
assert [profile(ev(H,x),47) for x in r47]==[(0,32),(0,32),(0,37)]
assert all(pow(u,23,47)==1 for u in (32,37))

local = [(p,b,mul(mul(b,[1,0,p**2]),[1,0,p**4])) for p,b in panel]
D0 = prod(p**6 for p,b in panel)
assert isqrt(D0)**2==D0
for k in (1,3):
    D = k*D0
    A = [crt([(2 if i==0 else 0,4),(1 if i==0 else 0,3)]+
             [(D//base[-1]*base[i],p**32) for p,b,base in local])
         for i in range(7)] + [D]
    assert A[0]%4==2 and A[0]%3==1 and all(a%2==0 for a in A[1:-1])
    for p,b,_ in local:
        assert A[0]%p and P(A,p).monic()==P(b,p)
        assert P([1,0,1],p).is_irreducible
        for m,shift,zeros in [(1,3,3),(2,8,5)]:
            scaled = [divmod(a*p**shift,p**(i*m)) for i,a in enumerate(A)]
            assert all(r==0 for _,r in scaled)
            assert P([v for v,_ in scaled],p).monic()==P(
                [0]*zeros+[1,0,1],p)
    for x in r47:
        e = int(x!=37)
        d = ev([i*A[i] for i in range(1,8)],x)
        assert ev(A,x)%47**32==0 and d%47**e==0 and d%47**(e+1)
    assert profile(D,3)[0]==(0 if k==1 else 1)
    print(D, "panel passes; denominator norm obstruction:", k==3)
