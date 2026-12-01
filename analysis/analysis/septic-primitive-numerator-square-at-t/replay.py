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

from math import comb, gcd, isqrt, prod

assert gcd(G[0],t**7-1)==3
JX = [sum(comb(j,i)*J[j]*(-t)**(j-i) for j in range(i,7))
      for i in range(7)]
simple = {}
for p in (2,3,5,7):
    g = P(G,p)
    h = P([t,-1],p)*g*P(JX,p)
    simple[p] = sorted(f.degree() for f,e in g.factor_list()[1]
                       if e==1 and not h.diff().rem(f).is_zero)
assert simple == {2:[8,19],3:[6],5:[10,17],7:[1,2,3,20]}

def lines(xs):
    b = [1]
    for x in xs:
        b = mul(b,[-x,1])
    return b

def sqrt_mod_power(a,p,N):
    x = next(u for u in range(1,p) if (u*u-a)%p==0)
    for j in range(1,N):
        m = p**j
        assert (a-x*x)%m==0
        x += m*((a-x*x)//m*pow(2*x,-1,p)%p)
    assert (a-x*x)%p**N==0
    return x

r47 = [1,48,37]
cases = [
    (1,[[1,7,3,1],[19,2,2,1],[2,10,0,1]]),
    (5,[[1,4,0,1],[2,13,6,1],lines(r47)]),
]
N = 32
ps = (23,31,47)
D = prod(p**6 for p in ps)
assert isqrt(D)**2==D

for c,blocks in cases:
    local = []
    for p,b in zip(ps,blocks):
        h,j,target,word = model(p)
        f = P(b,p)
        if c==5 and p==47:
            assert word(P([-37,1],p))==target[1]
            assert [((t-x)*ev(G,x)*ev(J,x-t))%p for x in r47] == [
                32,32,37
            ]
            assert all(pow(u,23,47)==1 for u in (32,37))
        else:
            assert f.is_irreducible and chi(h,f)==1 and word(f)==target[1]
        base = mul(mul(b,[1,0,p**2]),[1,0,p**4])
        local.append((p,b,base))

    A = [crt([(2 if i<=1 else 0,4)]+
             [(D//p**6*base[i],p**N) for p,b,base in local])
         for i in range(7)] + [D]
    value = ev(A,t)
    assert value%4==1
    s = crt([(1,2),(1,5)]+[
        (sqrt_mod_power(value*pow(c,-1,p**N),p,N),p**N)
        for p in ps
    ])
    delta = c*s*s-value
    assert delta%(4*prod(p**N for p in ps))==0
    A[0] += delta

    assert ev(A,t)==c*s*s and s%5==1
    assert A[0]%4==2 and all(a%2==0 for a in A[1:-1])
    for p,b,_ in local:
        assert A[0]%p and P(A,p).monic()==P(b,p)
        assert P([1,0,1],p).is_irreducible
        for m,shift,zeros in [(1,3,3),(2,8,5)]:
            scaled = [divmod(a*p**shift,p**(i*m))
                      for i,a in enumerate(A)]
            assert all(r==0 for _,r in scaled)
            assert P([v for v,_ in scaled],p).monic()==P(
                [0]*zeros+[1,0,1],p)
    if c==5:
        for x in r47:
            e = int(x!=37)
            derivative = ev([i*A[i] for i in range(1,8)],x)
            assert ev(A,x)%47**N==0
            assert derivative%47**e==0 and derivative%47**(e+1)
        assert ev(A,t)==s*s+(2*s)**2 and ev(A,t)%25!=0
    print("denominator",D,"evaluation squareclass",c)
