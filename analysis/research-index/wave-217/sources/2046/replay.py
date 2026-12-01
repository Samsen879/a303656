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

from itertools import product
from math import comb, gcd

def trim(a,m):
    a = [v%m for v in a]
    while a and not a[-1]:
        a.pop()
    return a

def rem(a,f,m):
    a = trim(a,m)
    while len(a)>=len(f):
        j,b = len(a)-len(f),a[-1]
        for i,v in enumerate(f):
            a[i+j] -= b*v
        a = trim(a,m)
    return a

def power(a,n,f,m):
    y = [1]
    a = rem(a,f,m)
    while n:
        if n&1:
            y = rem(mul(y,a),f,m)
        a = rem(mul(a,a),f,m)
        n //= 2
    return y

from itertools import product
from math import comb, gcd

def profile(a):
    assert a
    n = 0
    while a%2==0:
        a //= 2
        n += 1
    return n,a%8

assert sorted(f.degree() for f in factors(P(G,2)))==[8,19]
allowed = set()
for a in product((0,1),repeat=8):
    if not any(a):
        continue
    w = power(list(a),2**151,G,2)
    b = rem([-z for z in mul(w,w)],G,4)
    if len(b)<=8 and ev(b,t)%4 in (0,1):
        allowed.add(tuple(b))

low = {
    tuple(trim([-z for z in mul(list(u),list(u))],4))
    for u in product((0,1),repeat=4) if any(u) and sum(u)%2==0
}
binomial = [3]+[0]*6+[1]
assert allowed == low | {tuple(binomial)}

JX = [sum(comb(j,i)*J[j]*(-t)**(j-i) for j in range(i,7))
      for i in range(7)]
H = mul([t,-1],mul(G,JX))
for f in ([3,1,2,1],[3,2,3,1]):
    assert P(f,2).is_irreducible and rem(binomial,f,4)==[]
    h = rem(H,f,4)
    w = power(h,4,f,2)
    assert rem(mul(w,w),f,4)!=h

assert ev(J,108)%128==0 and J[1]%2==1
assert 108%4==0 and ev(G,t)%2==1

# Previous rational septic control. It passes the G square and
# the negative sign at both rational sextic places, but fails H.
D,s = 20,52
a = [0,2420,484,242,0,484,363,D]
a[0] = s*s-ev(a,t)
assert gcd(*a)==1 and ev(a,t)==s*s
assert a[0]%121==11 and all(v%11==0 for v in a[1:-1])
w = [3,0,0,1,0,2,0,0,2,2,2,2,0,0,2,0,2,2,2,0,2,0,0,2]
assert rem([-z for z in mul(w,w)],G,8)==trim(a,8)
assert P(w,2).gcd(P(G,2)).degree()==0
assert ev(a,t+108)%128==112
assert (D//4+4*a[6])%8==1
assert (JX[5]%8,JX[6]//16%8)==(1,1)

# Lift the monic t-cluster factor of this particular numerator.
B = [1,0,1]
for j in range(1,19):
    m = 2**j
    lifts = [[B[0]+m*u,B[1]+m*v,1]
             for u,v in product((0,1),repeat=2)]
    lifts = [f for f in lifts if rem(a,f,2*m)==[]]
    assert len(lifts)==1
    B = lifts[0]
assert B==[105429,48122,1]
assert [v%4 for v in B]==[1,2,1]

u,v = (rem(H,B,2**19)+[0,0])[:2]
nh = u*u-B[1]*u*v+B[0]*v*v
assert profile(nh)==(8,3)              # Actual cluster norm fails.

# Positive native cluster control, separate from a full septic.
xs = [t+3*2**6,t+3*2**8]
assert [profile(ev(H,x)) for x in xs]==[(8,1),(10,1)]
Bplus = mul([-xs[0],1],[-xs[1],1])
assert [v%4 for v in Bplus]==[1,2,1]
assert profile(ev(Bplus,t))==(14,1)
assert profile(ev(Bplus,t+108))==(4,1)
