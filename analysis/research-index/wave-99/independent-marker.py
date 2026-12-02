from contextlib import redirect_stdout
from collections import Counter
from fractions import Fraction as F
from io import StringIO
from itertools import combinations, product
from math import prod
from runpy import run_path

seed = 566731091
pre = (7,19,31,11,71)
panel = (43,127,211,631,883)
marks = (43,127,883)

def tags(p):
    xs = [pow(3,2*u,p) for u in range(315)]
    ys = [pow(5,5+18*v,p) for v in range(35)]
    return [(x+y)%p for x,y in product(xs,ys)]

def marginal(points, side, q):
    hist = [0]*q
    for key,count in points.items():
        hist[key[side]] += count
    return hist

pre_tags = [tags(p) for p in pre]
all_tags = [tags(p) for p in panel]
free = [s for s,tag in enumerate(zip(*pre_tags))
        if all(t!=seed%p for t,p in zip(tag,pre))]
n = len(free)
H = Counter((all_tags[0][s],all_tags[1][s],all_tags[4][s]) for s in free)
assert n==9387 and len(H)==441
A,B,C = [marginal(H,j,p) for j,p in enumerate(marks)]
peaks = [max(Counter(t).values()) for t in all_tags]
ell = (1-sum(min(F(1,7),F(h,n)) for h in peaks))/prod(F(p-1,p) for p in panel)
V = F(85488999,10**12)
assert all(pow(5,90,p)!=1 and pow(5,630,p)==1 for p in panel)
rows = list(zip(*(tuple(t[s] for s in free) for t in all_tags)))
variance = F(0)
for size in range(6):
    for inds in combinations(range(5),size):
        multiplicity = Counter(tuple(row[i] for i in inds) for row in rows)
        w = prod(F(1 if i in inds else p-2,p) for i,p in enumerate(panel))
        variance += w*F(sum(h*h for h in multiplicity.values()),n*n)
variance *= prod(F(p,p-1)**2 for p in panel)
variance -= 1
assert 0<=variance<=V
from math import ceil
print("True native variance upward at 1e12",ceil(variance*10**12))
b = 1+V/(1-ell)
fac = (1-ell/b)/(ell*b*b)
AB,AC,BC = (Counter() for _ in range(3))
for (i,j,k),h in H.items():
    AB[i,j] += h
    AC[i,k] += h
    BC[j,k] += h

def freeze(pr):
    with redirect_stdout(StringIO()):
        return run_path(f"sources/pr-{pr}/verify.py")

two, triple = freeze(1440), freeze(1448)
assert H==triple["H"] and ell==triple["ell"]==two["ell"] and AB==two["H"]
U2 = F(43*127,42*126)
U3 = U2*F(883,882)

def gap(x):
    t = x-b
    return fac*t*t+t**3/(b**3*x) if t>0 else F(0)

def cubic(x,U):
    t = max(F(0),x-b)
    return fac*t*t+t**3/(b**3*U)

exact2 = sum(gap(U2*F(n-A[i]-B[j]+AB[i,j],n))
             for i,j in product(range(43),range(127)))/(43*127)
lower2 = sum(cubic(U2*F(n-A[i]-B[j]+AB[i,j],n),U2)
             for i,j in product(range(43),range(127)))/(43*127)
assert exact2==two["exact"]==triple["exact2"] and lower2==two["lo"]==triple["L2"]
assert F(0) < exact2-lower2 <= two["err"]

# Dense exact triple cubic evaluation (all integer arithmetic inside the loop).
f = U3/n
mul, offset = f.numerator*b.denominator, b.numerator*f.denominator
den = f.denominator*b.denominator
two_sum = three_sum = low_two = low_three = repair_two = repair_three = 0
for i,j in product(range(43),range(127)):
    ab = AB[i,j]
    for k in range(883):
        ac,bc,h = AC[i,k],BC[j,k],H[i,j,k]
        z = (n-A[i]-B[j]-C[k])*mul-offset
        exact = max(0,z+(ab+ac+bc-h)*mul)
        two_sum += exact**2
        three_sum += exact**3
        if h:
            low_two += exact**2
            low_three += exact**3
            old = max(0,z)
            singles = [max(0,z+e*mul) for e in (ab,ac,bc)]
            repair_two += exact**2 + 2*old**2 - sum(t**2 for t in singles)
            repair_three += exact**3 + 2*old**3 - sum(t**3 for t in singles)
        else:
            old = max(0,z)
            singles = [max(0,z+e*mul) for e in (ab,ac,bc)]
            approx2 = sum(t**2 for t in singles)-2*old**2
            approx3 = sum(t**3 for t in singles)-2*old**3
            assert approx2<=exact**2 and approx3<=exact**3
            low_two += approx2
            low_three += approx3

def scale(a,c):
    d = prod(marks)
    return fac*F(a,d*den**2)+F(c,d*den**3)/(b**3*U3)

dense3, lower3, repair = (scale(a,c) for a,c in
   ((two_sum,three_sum),(low_two,low_three),(repair_two,repair_three)))
assert dense3>=lower3==triple["L3"]>exact2 and repair==triple["repair"]<0
i,j,k = 3,19,367
assert (A[i],B[j],C[k])==(126,61,19)
assert (AB[i,j],AC[i,k],BC[j,k],H[i,j,k])==(19,19,19,19)
z = (n-A[i]-B[j]-C[k])*mul-offset
assert max(0,z+38*mul)**2 + 2*max(0,z)**2 - 3*max(0,z+19*mul)**2 < 0
print("Independent direct 315x35 seed support", n, "nonzero",len(AB),len(H))
print("1e15 lower2 exact2 sparse3 gains correction dense3",
      *(v*10**15//1 for v in (lower2,exact2,lower3,lower3-exact2,repair,dense3)))
