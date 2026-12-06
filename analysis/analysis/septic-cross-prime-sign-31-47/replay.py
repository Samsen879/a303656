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
    targets = {
        sign: tuple([(-1)**b.degree() for b in gs] +
                    [sign**b.degree() for b in js])
        for sign in (-1,1)
    }

    def word(f):
        # For distinct monic factors use resultant reciprocity.
        # For f=b use the simple-branch derivative correction.
        a = [
            chi(-H.exquo(b),b) if f==b
            else chi(b,f)*(-1)**(b.degree()*f.degree())
            for b in branch
        ]
        return tuple(s*a[0]**(b.degree()%2)
                     for s,b in zip(a[1:],branch[1:]))
    return H,j,gs,js,targets,word

H31,J31,gs,js,target31,word31 = model(31)
assert sorted(f.degree() for f in gs)==[1,1,1,5,8,11]
assert [f.degree() for f in js]==[1,1,2,2]

H47,J47,gs,js,target47,word47 = model(47)
assert sorted(f.degree() for f in gs)==[2,4,8,13]
assert [f.degree() for f in js]==[1,5]

for p,H,target,word,want in [
    (31,H31,target31,word31,[(20,-1)]),
    (47,H47,target47,word47,[(37, 1)]),
]:
    got = []
    for r in range(p):
        f = P([-r,1],p)
        if chi(H,f)>=0:
            got.extend((r,s) for s in (-1,1) if word(f)==target[s])
    assert got==want

p = 31
seen, counts = Counter(),Counter()
L = [P([-r,1],p) for r in range(p)]
lin = [(chi(H31,f),word31(f)) for f in L]

def add(label, rows):
    # Each row is (ordinate residue character, word, multiplicity).
    if any(e%2 and h==-1 for h,w,e in rows):
        return
    seen[label] += 1
    w = tuple(prod(x**e for x,(_,_,e) in zip(col,rows))
              for col in zip(*(w for _,w,_ in rows)))
    for s in (-1,1):
        if w==target31[s]:
            counts[label,s] += 1

for rs in combinations_with_replacement(range(p),3):
    m = Counter(rs)
    label = {(1,1,1):"111",(1,2):"double",(3,):"triple"}[
        tuple(sorted(m.values()))]
    add(label,[(*lin[r],e) for r,e in m.items()])

for a,b in product(range(p),repeat=2):
    if pow((b*b-4*a)%p,15,p)!=p-1:
        continue
    f = P([a,b,1],p)
    h = chi(H31,f)
    if h>=0:
        w = word31(f)
        for hl,wl in lin:
            add("21",[(h,w,1),(hl,wl,1)])

for a,b,d in product(range(p),repeat=3):
    if any((((r+d)*r+b)*r+a)%p==0 for r in range(p)):
        continue
    f = P([a,b,d,1],p)            # A cubic with no root is irreducible.
    h = chi(H31,f)
    if h>=0:
        add("3",[(h,word31(f),1)])

assert seen == {"3":5004,"21":3568,"111":560,"double":480,"triple":16}
assert [(counts[k,1],counts[k,-1])
        for k in ("3","21","111","double","triple")] == [
    (10,3),(8,6),(0,1),(0,30),(0,1)
]

for a,s in [([2,13,6,1],1),([2,7,11,1],-1)]:
    f = P(a,31)
    assert f.is_irreducible and chi(H31,f)==1 and word31(f)==target31[s]
assert chi(H31,P([-4,1],31))==1   # Pad either sign to quintic degree.

def H_integer(x):
    return (t-x)*ev(G,x)*ev(J,x-t)

assert H_integer(609)%31**2==0 and H_integer(609)//31**2%31==14
assert pow(14,15,31)==1
assert H_integer(37)%47==37 and pow(37,23,47)==1

D = 31**12*47**12
for ds,B31 in [([1,2,3],[-609,1]),([2,4],[2,13,6,1])]:
    local = []
    for p,depths,B in [(31,ds,B31),(47,[1,2,3],[-37,1])]:
        base = B
        for m in depths:
            base = mul(base,[1,0,p**(2*m)])
        local.append((p,depths,B,base))
    A = [crt([(2 if i==0 else 0,4)]+
             [(D//base[-1]*base[i],p**32)
              for p,depths,B,base in local]) for i in range(7)] + [D]
    assert A[0]%4==2 and all(v%2==0 for v in A[1:-1])
    assert A[0]%31 and A[0]%47
    for p,r in [(47,37)]+([(31,609)] if len(B31)==2 else []):
        assert ev(A,r)%p**32==0
        assert ev([i*A[i] for i in range(1,8)],r)%p
    for p,depths,B,_ in local:
        assert P([1,0,1],p).is_irreducible
        assert P(A,p).monic()==P(B,p)
        b = len(B)-1
        for m in depths:
            shift = b*m+sum(2*(m-j) for j in depths if j<m)
            scaled = [divmod(v*p**shift,p**(i*m))
                      for i,v in enumerate(A)]
            assert all(r==0 for _,r in scaled)
            z = b+2*sum(j<m for j in depths)
            assert P([v for v,_ in scaled],p).monic()==P(
                [0]*z+[1,0,1],p)
    print("degree at 31:",len(B31)-1,
          "common sign:",len(B31)==4)
