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

from math import gcd

def der(f):
    return [i*f[i] for i in range(1,len(f))]

def jacobi(a,n):
    assert n>0 and n%2
    a %= n
    s = 1
    while a:
        while a%2==0:
            a //= 2
            if n%8 in (3,5):
                s = -s
        a,n = n,a
        if a%4==n%4==3:
            s = -s
        a %= n
    return s if n==1 else 0

def saturated(n,a):
    d = gcd(n,a)
    while True:
        w = gcd(n,d*d)
        if w==d:
            return d
        d = w

def blocks(n,jet):
    out = []
    for a in jet:
        w = saturated(n,a)
        out.append(n//w)
        n = w
    assert n==1                 # For P primitive at each p dividing C.
    return out

N = ev(G,t)
C,r = divmod(N,441*39929)
assert r==0 and C.bit_length()==832 and C%2
dG = ev(der(G),t)
Delta = dG*J[0]
assert gcd(C,441*39929)==gcd(C,Delta)==1
assert (jacobi(dG,C),jacobi(J[0],C),jacobi(Delta,C))==(1,-1,-1)

# Actual irreducible septic in the shifted variable Z=X-t.
jet = [C*C,1,0,0,0,0,0,1]
assert P(jet,2).is_irreducible
assert blocks(C,jet)==[1,C,1,1,1,1,1,1]
assert jacobi(Delta,blocks(C,jet)[1])==-1
assert blocks(3**2*5**3*7,[105,15,3,1])==[1,7,125,9]

def profile(a,p):
    assert a
    n = 0
    while a%p==0:
        a //= p
        n += 1
    return n,a%p

# Passing small cluster, t=0, gamma=-9, H=-X(X+9).
# Its support is X-9, with numerator 2(X-9).
assert profile(-18,3)==(2,1)     # P(0)
assert profile(36,3)==(2,1)      # -P(-9)
assert profile(-9*(9+9),3)==(4,1)

# Failing small cluster, t=0, gamma=-3, H=-X(X+3).
# P=(X+3)(X+6)-9 passes the endpoint squares and derivative cap.
f = [9,9,1]
assert ev(f,0)==-ev(f,-3)==9
assert profile(ev(der(f),0),3)==(2,1)
q = P([1,0,1],3)               # Reduction after X=3Y and division by 9.
assert q.is_irreducible
h = P([0,-1,-1],3)             # H(3Y)/9.
assert (h**4).rem(q)==P([2],3) # Nonsquare in F_9.
