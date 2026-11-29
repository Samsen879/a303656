from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod

g = 1512
core = [(3,3),(7,1)]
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
    # Each odd local numerator is a sum of divisibility indicators.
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

A,a = profile(g,core)

def delta(B,b):
    m = len(B)//g
    assert all(sum(B[x::g])*a == A[x]*b*m for x in range(g))
    z = [(a*x-b*A[n%g])**2 for n,x in enumerate(B)]
    return (F(sum(z),len(B)*(a*b)**2),
            F(sum(z[11::216]),(len(B)//216)*(a*b)**2))

blocks = [(11,31),(19,),(23,),(43,),(47,),(59,),(67,),(71,),
          (79,),(83,),(103,),(107,),(127,)]
total = [F(0),F(0)]
for ps in blocks:
    m = prod(ps)
    data = profile(g*m,core+[(p,1) for p in ps])
    gain = delta(*data)
    if m == 341:
        joint,joint_gain = data,gain
    print(m,*gain)
    for i,x in enumerate(gain):
        total[i] += x
print("TOTAL",*total)
assert total[0] > F(1839936482,10**12)
assert total[1] > F(1451491759,10**12)
floor = tuple(x.numerator*10**12//x.denominator for x in total)
assert floor == (1839936482,1451491759)
print("TOTAL floor at 10^12",*floor)

single11 = delta(*profile(g*11,core+[(11,1)]))
Q,q = profile(g*31,core+[(31,1)])
single31 = delta(Q,q)
mix = [joint_gain[i]-single11[i]-single31[i] for i in range(2)]
assert mix == [F(9820093,1730697333750),F(1498894,288449555625)]

H,h = profile(11,[(11,1)])
var11 = F(sum(x*x for x in H),11*h*h)-1
assert var11 == F(18,15125)
assured = [var11*d for d in single31]
extra = [x-y for x,y in zip(mix,assured)]
assert assured == [F(563039,1922997037500),F(175151,480749259375)]
assert extra == [F(3547,659137500),F(20437,4229465625)]
print("mixed, assured, shared-phase remainder",mix,assured,extra)

J,j = joint
diff = [x*q*h-Q[n%(g*31)]*H[n%11]*j for n,x in enumerate(J)]
den = j*q*h
e = [F(sum(z*z for z in diff),len(J)*den*den),
     F(sum(z*z for z in diff[11::216]),(len(J)//216)*den*den)]
assert e == extra
H11 = {pow(3,c,11) for c in range(5)}
assert H11 == {pow(5,c,11) for c in range(5)}
for x in range(g*31):
    accum = [0,0,0]
    for n in range(x,len(J),g*31):
        y = n%11
        accum[0 if y==0 else 1 if y in H11 else 2] += diff[n]
    assert accum == [0,0,0]

def oddnum(x,p,e):
    x %= p**e
    if x == 0:
        return p if e%2 == 0 else 1
    v = 0
    while x%p == 0:
        x //= p
        v += 1
    return 0 if v%2 else p+1

def literal(n,q,pp):
    C,D = orbit(3,q),orbit(5,q)
    def weight(t):
        return (beta8[t%8] if q%8==0 else 1)*prod(
            oddnum(t,p,e) for p,e in pp)
    return F(sum(weight(n-x-y) for x in C for y in D),
             len(C)*len(D)*prod(p for p,e in pp))

n = 227
direct = literal(n,g*341,core+[(11,1),(31,1)])
row31 = literal(n,g*31,core+[(31,1)])
row11 = literal(n,11,[(11,1)])
assert direct == F(J[n],j)
assert direct-row31*row11 == F(diff[n],den) == F(4,7875)
print("native coupled n, discrepancy",n,F(diff[n],den))
