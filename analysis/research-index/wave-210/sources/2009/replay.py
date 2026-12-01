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

D = 7**2*11**12
cases = [
    ([2,4],   [9,9,8,1], (-1,-1,-1,-1,-1,1,1)),
    ([1,2,3], [-3,1],    ( 1,-1,-1,-1, 1,1,1)),
]
for depths,B11,want in cases:
    f = P(B11,11)
    assert f.is_irreducible and chi(H11,f)==1 and word11(f)==want

    local = []
    for p,ds,B in [(7,[1],B7),(11,depths,B11)]:
        base = B
        for m in ds:
            base = mul(base,[1,0,p**(2*m)])
        local.append((p,ds,B,base))

    A = [crt([(2 if i==0 else 0,4)]+
             [(D//base[-1]*base[i],p**32)
              for p,ds,B,base in local]) for i in range(7)] + [D]
    assert A[0]%4==2 and all(v%2==0 for v in A[1:-1])
    assert A[0]%7 and A[0]%11
    assert ev(A,x7)%7**32==0
    assert ev([i*A[i] for i in range(1,8)],x7)%7

    for p,ds,B,base in local:
        assert P([1,0,1],p).is_irreducible
        assert P(A,p).monic()==P(B,p)
        b = len(B)-1
        for m in ds:
            shift = b*m+sum(2*(m-j) for j in ds if j<m)
            assert 32+shift-7*m>=1
            scaled = [divmod(v*p**shift,p**(i*m))
                      for i,v in enumerate(A)]
            assert all(r==0 for _,r in scaled)
            z = b+2*sum(j<m for j in ds)
            assert P([u for u,_ in scaled],p).monic()==P(
                [0]*z+[1,0,1],p)
    print(D,depths,want)
