from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt, prod
import sys

d0 = F(2268000,3220063)
K7 = F(5599846886281208898725427468173385767431556053,
       5417061162504744415522843213079608981933593750)
J = K7*(1+F(926977884,10**12))/(F(1095,1575)/d0)
assert J < F(11,10)

delta = F(226891950647694-226886965867679,10**18)
B = (F(11,10)*216)**2
limit = delta**3/432

def tail(n):
    return 217*B*F(45360*(n+6),2**(3*n//8))

n = next(n for n in range(8,1000,8) if tail(n)<=limit)
assert n==376 and tail(n-8)>limit
eta = limit/(217*B*144*2**(5*n//8))
assert F(2943,10**111)<eta<F(2944,10**111)
assert F(13,4)**5<F(9,4)**8
assert 47088+1<=217*(F(47088,216)-1)
print("threshold",delta,n,"eta range",2943,2944,-111)

sys.set_int_max_str_digits(0)
ps = [p for p in range(7,35802,4)
      if all(p%d for d in range(2,isqrt(p)+1))]
q_floor = 64*27*prod(ps)
assert (len(ps),len(str(q_floor)),str(q_floor)[:9])==(1913,7771,"155167493")
print("mandatory q floor",len(ps),len(str(q_floor)),str(q_floor)[:9])

def period(a,q):
    seen = []
    x = 1%q
    while x not in seen:
        seen.append(x)
        x = x*a%q
    return seen[seen.index(x):]

def powers(a,Y):
    x = 1
    while x<=Y:
        yield x
        x *= a

X,q = 128,24
labels = [s+t for s,t in product(powers(3,2*X),powers(5,2*X))
          if s+t<=2*X]
nu = Counter((a*a+b*b)%q for a,b in product(range(q),repeat=2))
P = Counter((s+t)%q for s,t in product(period(3,q),period(5,q)))
H = [sum(F(w*nu[(r-s)%q],sum(P.values())*q) for s,w in P.items())
     for r in range(q)]
assert sum(H)==q
norm = sum(x*x for x in H)/q

def kern(s):
    return sum(H[a]*nu[(a-s)%q] for a in range(q))/(q*q)

def length(s):
    return max(0,2*X-s)-max(0,X-s)

mixed = sum(length(s)*kern(s) for s in labels)/X
R = isqrt(2*X)
gauss = Counter(a*a+b*b for a,b in product(range(-R,R+1),repeat=2)
                if a*a+b*b<=2*X)
cross = sum(H[m%q]*gauss[m-s] for m in range(X+1,2*X+1)
            for s in labels)/X
empirical = sum(H[m%q]**2 for m in range(X+1,2*X+1))/X
assert (1-q/F(X))*norm<=empirical<=(1+q/F(X))*norm
pl = F(3141592653589793,10**15)
ph = F(3141592653589794,10**15)
lattice = F(q*(10*R+4*q),X)*sum(kern(s) for s in labels)
assert max(abs(cross-pl*mixed),abs(cross-ph*mixed))<=lattice
assert X in labels and gauss[0]==1
assert (len(labels),norm,mixed,cross,empirical,lattice)==(
    22,F(155,144),F(15613,768),F(99355,1536),F(20075,18432),F(3344,3))
print("real control",len(labels),norm,mixed,cross,empirical,lattice)
