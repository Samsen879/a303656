from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import floor

X, p, q, Q = F(457,4), 7, 57, 2793
N = floor(2*X)-floor(X)

def axis(b):
    a = 1
    while (4*a)**100 <= X**99:
        yield a
        a *= b

J = [u+v for u,v in product(axis(3),axis(5))]
assert N==114 and len(J)==12 and J.count(28)==2
assert all(floor(2*X-h)-floor(X-h)==N for h in J)

def cycle(b,e):
    first = pow(b,e,Q)
    out, x = [first], first*b % Q
    while x != first:
        out.append(x)
        x = x*b % Q
    return out

H = [(u+v)%Q for u,v in product(cycle(3,1),cycle(5,0))]
def counts(m):
    return Counter((u*u+v*v)%m for u,v in product(range(m),repeat=2))

R,P,P7 = counts(q),counts(49),counts(7)
assert all(sum(P[n] for n in range(t,49,7))==49*P7[t] for t in range(7))

def dot(x,y):
    return sum(u*v for u,v in zip(x,y))/p

gamma = F(61,50)
for a,want in (
    (0,(-F(11329,14543550),F(29,946485))),
    (9,( F(6907,27556200),F(169,11634840))),
):
    A = [F(sum(h%19!=a%19 and h%p==t for h in H),len(H)) for t in range(p)]
    def T(labels,t):
        return F(sum(R[(a-h)%q] for h in labels if h%p==t),q*len(labels))
    d = [T(J,t)-T(H,t) for t in range(p)]
    D0 = sum(d)
    tau = [x-D0/p for x in d]

    S = sum(A)
    x = 1-gamma*S
    score = [x+gamma*v for v in A]
    assert min(score)<0<max(score) and all(A)
    g = [max(0,v) for v in score]
    Ac = [v-S/p for v in A]
    s = dot(g,Ac)/(gamma*dot(Ac,Ac))
    r = [v-sum(g)/p-gamma*s*u for v,u in zip(g,Ac)]
    perp = [v-dot(tau,Ac)/dot(Ac,Ac)*u for v,u in zip(tau,Ac)]
    assert dot(r,Ac)==dot(perp,Ac)==0
    assert dot(r,r)<=gamma**2*s*(1-s)*dot(Ac,Ac)
    assert (-dot(tau,g),dot(perp,r))==want

    def lift(labels,n):
        return F(sum(R[(a-h)%q]*P[(n-h)%49] for h in labels),
                 q*49*len(labels))
    exact = sum(g[n%p]*(lift(J,n)-lift(H,n)) for n in range(49))/49
    assert exact == D0*sum(g)/p-gamma*s*dot(tau,Ac)-dot(perp,r)
