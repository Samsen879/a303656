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

assert sorted(f.degree() for f in factors(P(G,2)))==[8,19]
allowed = set()
for a in product((0,1),repeat=8):
    if not any(a):
        continue
    w = power(list(a),2**151,G,2)  # Inverse Frobenius, lcm(8,19)=152.
    b = rem([-v for v in mul(w,w)],G,4)
    if len(b)<=8 and ev(b,t)%4 in (0,1):
        allowed.add(tuple(b))

low = {
    tuple(trim([-v for v in mul(list(u),list(u))],4))
    for u in product((0,1),repeat=4) if any(u) and sum(u)%2==0
}
binomial = [3]+[0]*6+[1]
assert allowed == low | {tuple(binomial)}

JX = [sum(comb(j,i)*J[j]*(-t)**(j-i) for j in range(i,7))
      for i in range(7)]
H = mul([t,-1],mul(G,JX))
for f,h,w2 in [
    ([3,1,2,1],[3,3,2],[1,3,2]),
    ([3,2,3,1],[1,2,2],[1]),
]:
    assert P(f,2).is_irreducible and rem(binomial,f,4)==[]
    assert rem(H,f,4)==h
    w = power(h,4,f,2)
    assert rem(mul(w,w),f,4)==w2 and h!=w2

# The two rational sextic places.
outer = [JX[i]*16**(5-i) for i in range(6)] + [JX[6]//16]
assert JX[6]%16==0 and (JX[5]%8,JX[6]//16%8)==(1,1)
assert ev(outer,-1)%8==0
assert ev([i*outer[i] for i in range(1,7)],1)%2==1
assert ev(J,108)%128==0 and J[1]%2==1 and 108%8==4

# Both controls have exactly this G-square residue modulo 8.
w = [3,0,0,1,0,2,0,0,2,2,2,2,0,0,2,0,2,2,2,0,2,0,0,2]
r = [3,4,4,2,0,4,3,4]
assert rem([-v for v in mul(w,w)],G,8)==r
assert P(w,2).gcd(P(G,2)).degree()==0

for D,s,linear,outer_unit in [(4,636,484,5),(20,52,2420,1)]:
    a = [0,linear,484,242,0,484,363,D]
    a[0] = s*s-ev(a,t)
    assert ev(a,t)==s*s and s%8==4 and gcd(*a)==1
    assert [v%8 for v in a]==r
    assert D%11 and a[0]%121==11
    assert all(v%11==0 for v in a[1:-1])  # Eisenstein at 11.
    assert ev(a,t+108)%128==112          # -P(beta_0)/16 = 1 mod 8.
    assert (D//4+4*a[6])%8==outer_unit
    assert (outer_unit==1)==(D==20)
