from fractions import Fraction as F
from math import factorial, isqrt, lcm

Z, W, R = 2**26, F(1,50), F(204,1000)
Ka, Kb = F(11,90*Z), F(29,18*Z)
A, C = Ka*F(129,128)**2/4, F(12,18*Z)

def lower_exp(x):
    return sum(x**i/factorial(i) for i in range(49))

def lower_log(x):
    r = F(x-1,x+1)
    return 2*sum(r**(2*i+1)/(2*i+1) for i in range(3))

assert 26*lower_log(2)>18 and lower_log(9)>2 and 18*lower_log(5)>28
assert lower_exp(F(11,5))>9 and lower_exp(F(29,18))>5
assert F(41,30)**2 * F(11,5)*29 < 11**2
assert F(156,5)**2/14 < 70 and 11+F(70,128)<12
assert F(79,100)**3 < F(1,2) < F(4,5)**3
assert 128**2>25**3 and 6**3<2*128
assert F(4,3)**3<4 and F(8,9)+F(48,25)<F(281,100)
assert lower_exp(F(17))>W/Ka and lower_exp(F(14))>W/Kb

diag, joint = F(1087,10**10), F(4048,10**10)
assert diag**2>270*Ka*Kb
assert (2*joint/9)**9>A**3*C**4*W**2
assert (F(486,10**9)/3)**3<A*A*W
small = F(300,49)*64*Ka
new = small+F(125,7)*(diag+F(281,100)*joint+4*W/Z)
lo, hi = F(379,10**7), F(380,10**7)
assert lo>small
assert ((lo-small)*F(49,600))**2 < A*W < ((hi-small)*F(49,600))**2
assert new==F(221464292141,9633792000000000)
assert F(203071536740874548,10**18)+F(3,2**1200)<R
assert new<F(230,10**7) and R*new<F(2167,10**6)**2
assert F(2167,10**6)**2 < F(78,100)**2*R*lo

p, a, b, d = 77283359, 23663, 38641679, 104348700
def prime(n):
    return n>1 and all(n%i for i in range(2,isqrt(n)+1))

assert all(map(prime,(p,a,23,71))) and p%4==3 and Z<p
assert pow(3,a,p)==1 and a%2==1 and a<24400
assert b==23*71*a and pow(5,18*b,p)==1
assert all(pow(5,18*(b//r),p)!=1 for r in (23,71,a))
assert lcm(a,b)==b<2**29 and a*b>p-1
assert d%18==0 and pow(5,d,p)==pow(3,6,p)==729
assert 5**3<2**7 and F(7,3)*d+2<F(99,100)*290000000
