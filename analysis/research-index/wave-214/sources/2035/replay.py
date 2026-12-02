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

from math import comb, gcd

def der(f):
    return [i*f[i] for i in range(1,len(f))]

def profile(a,p):
    assert a
    n = 0
    while a%p==0:
        a //= p
        n += 1
    return n,a%p

N = ev(G,t)
C,r = divmod(N,441*39929)
assert r==0 and C.bit_length()==832 and C%2
assert gcd(C,441*39929)==gcd(C,ev(der(G),t))==1
A = G[0]
disc = A**19*(27**27*A**7-7**7*20**20)
assert gcd(C,disc)==1
assert 28*t**6*2**682<C
assert profile(N,7)[0]==2

# Lift the original G-root near t to precision 7^9.
gamma = t%7
for j in range(1,9):
    m = 7**j
    assert ev(G,gamma)%m==0
    gamma += m*((-ev(G,gamma)//m)*pow(ev(der(G),gamma),-1,7)%7)
assert ev(G,gamma)%7**9==0 and profile(gamma-t,7)==(2,1)

x = t+3*49
U = [1,2,2,3,1]
B = mul(U,[-x,1])
JX = [sum(comb(j,i)*J[j]*(-t)**(j-i) for j in range(i,7))
      for i in range(7)]
H = mul([t,-1],mul(G,JX))
f = P(U,7)
assert f.is_irreducible and chi(P(H,7),f)==1
assert profile(ev(H,x),7)==(12,2)
assert P(G,7).gcd(P(G,7).diff()).degree()==0

for R,want in [
    ([1,0,49], ((2,2),(2,1),(0,4))),
    ([t*t+49,-2*t,1], ((4,2),(4,1),(2,4))),
]:
    F = mul(B,R)
    got = (profile(ev(F,t),7), profile(-ev(F,gamma),7),
           profile(ev(der(F),t),7))
    assert got==want
    assert all(v%2==0 and pow(u,3,7)==1 for v,u in got[:2])
    for g in factors(P(G,7)):
        if g!=P([-t,1],7):
            assert chi(-P(F,7),g)==1
    # W(t) agrees with W(gamma) modulo 7^2. In the second
    # control s has valuation exactly 2, so the minimum is 2.
    qval = 2*min(got[0][0]//2,got[1][0]//2)-2
    assert qval==got[2][0]
    print("native 7:", got[2][0],qval)

# Odd-depth control over Q_3, separate from the literal G.
g0,q0 = [27,1],[6,0,0,0,0,0,1]
p0 = mul(g0,q0)
p0[0] -= 81
assert ev(p0,0)==81 and -ev(p0,-27)==81
assert profile(ev(der(p0),0),3)==(1,2)
p0[1] += 1
assert ev(p0,0)==81 and profile(ev(der(p0),0),3)[0]==0
assert profile(-ev(p0,-27),3)[0]==3  # The field square now fails.
