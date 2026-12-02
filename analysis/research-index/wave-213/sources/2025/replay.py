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

models = {p:model(p) for p in (23,31,47)}
expected = {
    23: [(1979,16,9),(2144,19,17),(560,3,3),(352,0,0),(16,0,0)],
    31: [(5004,10,3),(3568,8,6),(560,0,1),(480,0,30),(16,0,1)],
    47: [(17277,529,548),(17094,560,502),(5456,191,151),
         (1518,46,0),(33,1,0)],
}
for p,(H,j,target,word) in models.items():
    lin = [(chi(H,f),word(f)) for f in
           (P([-r,1],p) for r in range(p))]
    passing = [(r,s) for r,(h,w) in enumerate(lin) if h>=0
               for s in (-1,1) if w==target[s]]
    assert passing == {23:[],31:[(20,-1)],47:[(37,1)]}[p]

    seen,hits = Counter(),Counter()
    split31 = []
    def add(kind,rows):
        if any(h==-1 and e%2 for h,w,e in rows):
            return None
        seen[kind] += 1
        w = tuple(prod(v**e for v,(_,_,e) in zip(col,rows))
                  for col in zip(*(w for _,w,_ in rows)))
        for s in (-1,1):
            if w==target[s]:
                hits[kind,s] += 1
                return s

    for roots in combinations_with_replacement(range(p),3):
        mult = Counter(roots)
        k = {(1,1,1):2,(1,2):3,(3,):4}[tuple(sorted(mult.values()))]
        s = add(k,[(*lin[r],e) for r,e in mult.items()])
        if p==31 and k==2 and s is not None:
            split31.append((roots,s))
    if p==31:
        assert split31 == [((5,12,17),-1)]

    for a,b in product(range(p),repeat=2):
        if pow((b*b-4*a)%p,(p-1)//2,p)!=p-1:
            continue
        f = P([a,b,1],p)
        h = chi(H,f)
        if h>=0:
            w = word(f)
            for hl,wl in lin:
                add(1,[(h,w,1),(hl,wl,1)])

    for d,b in product(range(p),repeat=2):
        forbidden = {(-r*((r+d)*r+b))%p for r in range(p)}
        for a in range(p):
            if a in forbidden:
                continue
            f = P([a,b,d,1],p)
            h = chi(H,f)
            if h>=0:
                add(0,[(h,word(f),1)])
    assert [(seen[k],hits[k,1],hits[k,-1]) for k in range(5)] == expected[p]

def lines(xs):
    f = [1]
    for x in xs:
        f = mul(f,[-x,1])
    return f

def profile(a,p):
    n = 0
    assert a
    while a%p==0:
        a //= p
        n += 1
    return n,a%p

roots31 = [22046,1128,17]
roots47 = [1,48,37]
for p,xs,want in [(31,roots31,[(2,1),(2,1),(0,18)]),
                  (47,roots47,[(0,32),(0,32),(0,37)])]:
    got = [profile((t-x)*ev(G,x)*ev(J,x-t),p) for x in xs]
    assert got==want
    assert all(n%2==0 and pow(u,(p-1)//2,p)==1 for n,u in got)

for p,b in [(23,[1,4,0,1]),(31,[2,13,6,1])]:
    H,j,target,word = models[p]
    f = P(b,p)
    assert f.is_irreducible and chi(H,f)==1 and word(f)==target[1]

D = prod(p**6 for p in models)
for xs31,B31 in [(roots31,lines(roots31)),([],[2,13,6,1])]:
    loc = []
    for p,B in [(23,[1,4,0,1]),(31,B31),(47,lines(roots47))]:
        base = mul(mul(B,[1,0,p**2]),[1,0,p**4])
        loc.append((p,B,base))
    A = [crt([(2 if i==0 else 0,4)]+
             [(D//base[-1]*base[i],p**32) for p,B,base in loc])
         for i in range(7)] + [D]
    assert A[0]%4==2 and all(v%2==0 for v in A[1:-1])
    for p,B,_ in loc:
        assert A[0]%p and P(A,p).monic()==P(B,p)
        assert P([1,0,1],p).is_irreducible
        for m,shift,zeros in [(1,3,3),(2,8,5)]:
            scaled = [divmod(v*p**shift,p**(i*m))
                      for i,v in enumerate(A)]
            assert all(r==0 for _,r in scaled)
            assert P([v for v,_ in scaled],p).monic()==P(
                [0]*zeros+[1,0,1],p)
    for p,xs in [(31,xs31),(47,roots47)]:
        for x in xs:
            assert ev(A,x)%p**32==0
            e = int(p==47 and x!=37)
            d = ev([i*A[i] for i in range(1,8)],x)
            assert d%p**e==0 and d%p**(e+1)
    print("denominator",D,"signs at 23,31,47:",(1,-1 if xs31 else 1,1))
