from fractions import Fraction as F
from math import isqrt

k = 3036
def D(x):
    return x*x - 6160*x + 9487500

# Reduce in Q[W]/(W^2-D(r^2)).
# After clearing (r^2-k)^2, coefficient degrees are at most six.
for r in range(7):
    X = r*r
    delta = X-k
    def mul(a,b):
        return (a[0]*b[0]+D(X)*a[1]*b[1],
                a[0]*b[1]+a[1]*b[0])

    h2 = mul((-r,1),(-r,1))
    Rnum = (45*delta*delta-44*h2[0], -44*h2[1])
    Mnum = (-r*(88*X-90*k), -(X+k))
    for eps in (1,-1):
        lin = (eps*X-r-eps*k,1)
        assert mul((X-3080,-eps),mul(lin,lin)) == tuple(
            a+eps*b for a,b in zip(Rnum,Mnum)
        )

r,z,eps = F(89,2),F(1,2),1
X = r*r
W = eps*(X-3080-2*z*z)
assert W*W == D(X) and (r*z)**2 == z**4+3080*z*z-275
h = (W-r)/(X-k)
L = eps*(h+r*(h*h-1))
assert W == F(-4401,4) and h == F(4579,4223)
assert L == F(158778401,17833729)
assert isqrt(L.numerator)**2 != L.numerator

xS = 3080+2*(r*z+z*z)
yS = 2*z*xS
assert (xS,yS) == (3125,3125) and yS*yS == xS*D(xS)
assert (xS*xS-9487500)/(2*yS) == r
m = (3*xS*xS-12320*xS+9487500)/(2*yS)
x2 = m*m+6160-2*xS
assert (x2,m*(xS-x2)-yS) == (X,-eps*r*W)

assert 9**2 % 23 == (-11) % 23
assert (12320-40*9)%23 == 0 and (12320+40*9)%23 != 0
norm = 40**2*(308**2+11)
assert norm%23 == 0 and norm%23**2 != 0
print("Signed quotient, doubling control, and Prym reduction verified")
