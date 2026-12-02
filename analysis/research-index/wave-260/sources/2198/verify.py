from fractions import Fraction as F
from decimal import Decimal as D, getcontext
getcontext().prec = 55

def line(a, b=0):
    return F(a), F(b)

def dec(q):
    return D(q.numerator) / D(q.denominator)

def primitive(g, x):
    a, b = g
    if a:
        return -2 / dec(a) * dec((a+b*x)/x).sqrt()
    return -1 / (dec(x) * dec(b).sqrt())

def band(lo, hi, x, y):
    def at(z):
        return primitive(lo, z) - primitive(hi, z)
    if not x:
        assert lo[0] == hi[0] > 0
    return at(y) - (at(x) if x else 0)

anti, diag, one, twice = line(1,-1), line(0,1), line(1), line(0,2)
rec = line(2,-3)
a, h = F(2,5), F(1,2)
base = band(anti, one, 0, a) + band(twice, one, a, h)

def union(c, before_half, after_half, end):
    return (base + band(anti, rec, a, c)
            + band(anti, before_half, c, h)
            + band(diag, after_half, h, end))

old = line(F(10,11), -F(17,22))
pad = line(F(12,17), -F(6,17))
pub = line(F(17,19), -F(14,19))
p1 = line(F(8,13), -F(2,13))
p2 = line(F(207,325), -F(64,325))
r2, r6, r10, r39, r33, r483, r182 = (
    D(i).sqrt() for i in (2,6,10,39,33,483,182)
)
common = 5*r2/4
assert abs(base - (9*r2/4-r6)) < D("1e-50")
switch = band(anti, one, 0, F(1,3)) + band(twice, one, F(1,3), h)
assert abs(switch - 1/r2) < D("1e-50")
checks = [
    (union(F(24,49),old,old,F(20,39)), common+D(1)/4-r39/5),
    (union(F(22,45),pad,pad,F(12,23)), common+D(11)/12-r33/3),
    (union(F(21,43),pub,pub,F(17,33)), common+D(5)/17-r483/17),
    (union(F(18,37),p1,p2,F(207,389)),
     common+D(29)/23-3*r10/4+7*r182/828),
]
for integral, exact in checks:
    assert abs(integral-exact) < D("1e-50")
    print(f"{100*integral:.6f}%")
