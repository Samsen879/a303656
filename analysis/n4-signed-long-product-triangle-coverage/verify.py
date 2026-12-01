from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from math import gcd
getcontext().prec = 70
def dec(a):
    return D(a.numerator)/D(a.denominator)
def prim(a,b,x):
    if a==0:
        return -1/(dec(b).sqrt()*dec(x))
    return -2/dec(a)*dec((a+b*x)/x).sqrt()
l0,l1=(F(1),F(-1)),(F(0),F(1))
t0,t1,t2=(F(1),F(-1,2)),(F(2),F(-3)),(F(10,11),F(-17,22))
a,b,c,d=F(2,5),F(24,49),F(1,2),F(20,39)
assert t0[0]+t0[1]*a==t1[0]+t1[1]*a
assert t1[0]+t1[1]*b==t2[0]+t2[1]*b
assert t2[0]+t2[1]*d==d
def part(x,y,l,t):
    val=lambda v:prim(*l,v)-prim(*t,v)
    # l0 and t0 have the same intercept; their primitive difference tends to zero.
    return val(y)-(val(x) if x else 0)
m=part(F(0),a,l0,t0)+part(a,b,l0,t1)+part(b,c,l0,t2)+part(c,d,l1,t2)
assert abs(m-(D(2).sqrt()+D(1)/4-D(39).sqrt()/5))<D(10)**-65
assert round(m*100,6)==D("41.521396")
print(m)
