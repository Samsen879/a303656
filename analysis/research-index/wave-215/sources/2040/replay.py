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

from fractions import Fraction as F
from math import comb, gcd, isqrt, prod
from sympy import Poly, Symbol

N = ev(G,t)
C,r = divmod(N,441*39929)
assert r==0 and C.bit_length()==832
assert gcd(C,2*5*23*31*47*J[6])==1
assert 28*t**6*2**682<C
assert Poly.from_list(J[::-1],Symbol("X")).count_roots()==0

def shift(a,b):
    return [sum(comb(j,i)*a[j]*b**(j-i) for j in range(i,len(a)))
            for i in range(len(a))]

def root(v,p,N):
    r = next(x for x in range(1,p) if (x*x-v)%p==0)
    for i in range(1,N):
        m = p**i
        assert (v-r*r)%m==0
        r += m*((v-r*r)//m*pow(2*r,-1,p)%p)
    assert (r*r-v)%p**N==0
    return r

def nearest(r,m,y):
    return r+m*((F(y-r,m)+F(1,2))//1)

# All three integral cubics admit ordinates and the positive signed word.
panel = [(23,[1,7,3,1]),(31,[19,2,2,1]),(47,[2,10,0,1])]
precision = 32
D = C*C*5**1024*prod(p**6 for p,b in panel)
assert isqrt(D)**2==D
M = 20*C*prod(p**precision for p,b in panel)

local = []
for p,b in panel:
    H,j,target,word = model(p)
    f = P(b,p)
    assert f.is_irreducible and chi(H,f)==1 and word(f)==target[1]
    base = mul(mul(b,[1,0,p*p]),[1,0,p**4])
    local.append((p,b,shift(base,t)))

# Work in Z=X-t. The mod-4 coefficients below impose Eisenstein
# in X while allowing the value at t to be an odd square.
mod4 = shift([2,2,0,0,0,0,0,1],t)
rows = [
    [(mod4[i],4),(int(i==0),C),(int(i==0),5)] +
    [(D//p**6*a[i],p**precision) for p,b,a in local]
    for i in range(7)
]
s_res = crt([(1,2),(1,C),(1,5)] + [
    (root(D//p**6*a[0],p,precision),p**precision)
    for p,b,a in local
])

delta = F(1,2**(1+sum(J[1:]).bit_length()-J[0].bit_length()))
assert 0<delta<1 and delta*sum(J[1:])<J[0]
real_model = [1]
for j in range(1,8):
    real_model = mul(real_model,[j*delta/8,1])

s = nearest(s_res,M//2,isqrt((D*real_model[0])//1))
jet = [s*s]+[
    nearest(crt(rows[i]),M,D*real_model[i]) for i in range(1,7)
]+[D]
assert all(all((jet[i]-u)%v==0 for u,v in rows[i])
           for i in range(7))
A = shift(jet,-t)

assert A[0]%4==2 and all(v%2==0 for v in A[1:-1])
assert gcd(A[0],D)==1
assert ev(A,t)==s*s
assert A[0]%C==1 and all(a%C==0 for a in A[1:])

for j in range(1,8):
    left,right = (-4*j-1)*delta/32,(-4*j+1)*delta/32
    assert ev(jet,left)*ev(jet,right)<0

for p,b,_ in local:
    assert P(A,p).monic()==P(b,p)
    assert P([1,0,1],p).is_irreducible
    for depth,scale,zeros in [(1,3,3),(2,8,5)]:
        out = [divmod(a*p**scale,p**(depth*i)) for i,a in enumerate(A)]
        assert all(r==0 for _,r in out)
        assert P([q for q,_ in out],p).monic()==P(
            [0]*zeros+[1,0,1],p)

print("denominator bits:",D.bit_length())
print("real interval radius:",delta)
print("positive signed panel; at p|C passes exactly for split p")
