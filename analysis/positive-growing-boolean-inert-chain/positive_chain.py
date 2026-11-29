from fractions import Fraction as F
from math import gcd, isqrt, lcm

q0 = 1512

def orbit(a,q):
    seen = {}
    x = 1%q
    while x not in seen:
        seen[x] = len(seen)
        x = x*a%q
    return list(seen)[seen[x]:]

def prime(p):
    return p >= 2 and all(p%d for d in range(2,isqrt(p)+1))

beta8 = (1,2,2,0,1,2,0,0)

def oddnum(x,p,e):
    # p times the Boolean local first-moment factor.
    t = x%p**e
    if t == 0:
        return 1 if e%2 else p
    v = 0
    while t%p == 0:
        t //= p
        v += 1
    return 0 if v%2 else p+1

def bnum(x):
    return beta8[x%8]*oddnum(x,3,3)*oddnum(x,7,1)

core3,core5 = orbit(3,q0),orbit(5,q0)
assert (len(core3),len(core5)) == (6,18)
base = [sum(bnum(n-c-d) for c in core3 for d in core5)
        for n in range(q0)]
assert min(base)*2 == 6*18*21
assert F(base[0],6*18*21) == F(25,21)
print("core minimum, first minimizer",F(min(base),6*18*21),
      base.index(min(base)))

rows = [(19,6271),(23,8971)]
for ell,p in rows:
    assert prime(ell) and prime(p) and ell%4 == p%4 == 3
    assert ((5**ell-1)//4)%p == 0 and len(orbit(5,p)) == ell

n = 0
# Keep exponent indices aligned after the core's nonunit preperiod.
c0 = [sum(bnum(n-pow(3,c,q0)-d) for d in core5)
      for c in range(6,12)]
cs,ds = [c0],[18*21]
for ell,p in rows:
    H = set(orbit(5,p))
    cs.append([(p+1)*ell-p*int((n-x)%p in H) for x in orbit(3,p)])
    ds.append(p*ell)

assert [len(x) for x in cs] == [6,2090,8970]
M = lcm(gcd(6,2090),gcd(6,8970),gcd(2090,8970))
assert M == 30
h = [len(xs)//gcd(len(xs),M) for xs in cs]
assert h == [1,209,299]
assert all(gcd(h[i],h[j]) == 1 for i in range(3) for j in range(i))

def mean(xs,d):
    return F(sum(xs),len(xs)*d)

def cond(xs,d,z,m):
    g = gcd(len(xs),m)
    return mean(xs[z%g::g],d)

ext1 = sum(cond(cs[0],ds[0],z,2)*cond(cs[1],ds[1],z,2)
           for z in range(2))/2
naive1 = mean(cs[0],ds[0])*mean(cs[1],ds[1])
assert ext1-naive1 == F(-1,18810)
p = rows[0][1]
C,D = orbit(3,q0*p),orbit(5,q0*p)
assert (len(C),len(D)) == (6270,342)
literal = F(sum(bnum(n-x-y)*oddnum(n-x-y,p,1) for x in C for y in D),
            len(C)*len(D)*21*p)
assert literal == ext1
print("one row true, product, difference",ext1,naive1,ext1-naive1)

ext2 = sum(cond(cs[0],ds[0],z,M)*cond(cs[1],ds[1],z,M)
           *cond(cs[2],ds[2],z,M) for z in range(M))/M
a,b,c = cs
period = lcm(len(a),len(b),len(c))
check = F(sum(a[t%6]*b[t%2090]*c[t%8970] for t in range(period)),
          period*ds[0]*ds[1]*ds[2])
assert check == ext2
naive2 = mean(a,ds[0])*mean(b,ds[1])*mean(c,ds[2])
assert ext2-naive2 == F(-287602752533,4429611897771060)
print("two rows c period, true, difference",period,ext2,ext2-naive2)

floor = F(1,2)*F(18,19)*F(22,23)*F(511,512)
assert floor == F(50589,111872) > F(9,20)
print("uniform floor",floor)
