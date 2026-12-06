from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import lcm, prod

g, p, h = 1512, 19, 11
B, R = g*p, g*p*h
core = [(3,3),(7,1)]
core19 = core+[(19,1)]
beta8 = (1,2,2,0,1,2,0,0)

def orbit(a,q):
    seen = {}
    x = 1%q
    while x not in seen:
        seen[x] = len(seen)
        x = x*a%q
    return list(seen)[seen[x]:]

def profile(q,pp):
    w = 8 if q%8 == 0 else 1
    bet = beta8 if w == 8 else (1,)
    a,b = orbit(3,q),orbit(5,q)
    shifts = Counter((x+y)%q for x,y in product(a,b))
    den = len(a)*len(b)*prod(p for p,e in pp)
    terms = [(1,1)]
    for p,e in pp:
        v = [p+1 if j%2 == 0 else 0 for j in range(e)]
        v.append(1 if e%2 else p)
        t = [(1,v[0])]+[(p**j,v[j]-v[j-1]) for j in range(1,e+1)]
        terms = [(a*b,x*y) for (a,x),(b,y) in product(terms,t)]
    out = [0]*q
    for d,k in terms:
        block = [0]*(w*d)
        for s,c in shifts.items():
            for j in range(w):
                t = (s+d*j)%(w*d)
                block[t] += c*bet[(t-s)%w]
        for n in range(q):
            out[n] += k*block[n%(w*d)]
    assert sum(out) == q*den
    return out,den

A,da = profile(g,core)
C,dc = profile(B,core19)
H,dh = profile(h,[(h,1)])
assert (len(orbit(3,B)),len(orbit(5,B))) == (18,18)
assert len(orbit(3,h)) == len(orbit(5,h)) == 5
assert all(sum(C[t::g])*da == A[t]*dc*19 for t in range(g))
assert Counter(F(x,dh) for x in H) == {
    F(12,11):1,F(278,275):5,F(267,275):5}
delta11 = F(sum(x*x for x in H),h*dh*dh)-1
assert delta11 == F(18,15125)

def dnum(n):
    return C[n%B]*H[n%h]*da - A[n%g]*dc*dh

squares = [0]*216
for n in range(R):
    squares[n%216] += dnum(n)**2
den = da*dc*dh
delta = [F(x,(R//216)*den*den) for x in squares]
for r in range(216):
    v19 = F(sum((C[n]*da-A[n%g]*dc)**2 for n in range(r,B,216)),
            (B//216)*(da*dc)**2)
    e19 = F(sum(C[n]**2 for n in range(r,B,216)),(B//216)*dc**2)
    assert delta[r] == v19+delta11*e19
assert (sum(delta)/216,delta[11],min(delta)) == (
    F(9593005099,6651928899000), F(3853163,3770934750),
    F(12150269,27374193000))
assert [r for r in range(216) if delta[r] == min(delta)] == [46,118,190]
print("all, slice 11, least",sum(delta)/216,delta[11],min(delta))

def oddnum(x,p,e):
    x %= p**e
    if x == 0:
        return 1 if e%2 else p
    v = 0
    while x%p == 0:
        x //= p
        v += 1
    return 0 if v%2 else p+1

# Match c indices after the nonunit preperiod of the core.
def core_by_c(q,pp,n):
    P = len(orbit(3,q))
    ds = orbit(5,q)
    def num(t):
        return beta8[t%8]*prod(oddnum(t,p,e) for p,e in pp)
    out = [sum(num(n-pow(3,j+P,q)-y) for y in ds) for j in range(P)]
    return out,len(ds)*prod(p for p,e in pp)

def prime_by_c(p,n):
    H = set(orbit(5,p))
    return [(p+1)*len(H)-p*int((n-x)%p in H) for x in orbit(3,p)],p*len(H)

def shared(*rows):
    P = lcm(*(len(v) for v,d in rows))
    return F(sum(prod(v[t%len(v)] for v,d in rows) for t in range(P)),
             P*prod(d for v,d in rows))

v19,d19 = profile(19,[(19,1)])
assert F(C[0],dc) == F(12721,10773)
assert F(A[0],da)*F(v19[0],d19) != F(C[0],dc)
n,p1 = 227,6271
q1 = g*p1
assert len(orbit(3,p1)) == 2090
assert [len(orbit(5,p)) for p in (B,11,p1)] == [18,5,19]
row1 = prime_by_c(p1,n)
f1 = shared(core_by_c(g,core,n),row1)
joint = shared(core_by_c(B,core19,n),prime_by_c(11,n),row1)
fg = F(A[n%g],da)
fr = F(C[n%B]*H[n%h],dc*dh)
err = joint-fr*f1/fg
assert err == F(194,40206375)
print("native target, joint, product error",n,joint,err)

for X,want in ((209*q1,F(0)),(210*q1+11,F(-706,16372125))):
    ns = range(n+q1*((X-n)//q1+1),2*X+1,q1)
    val = F(sum(map(dnum,ns)),len(ns)*den)
    assert val == want
    print("X, fiber size, actual mean of D",X,len(ns),val)
