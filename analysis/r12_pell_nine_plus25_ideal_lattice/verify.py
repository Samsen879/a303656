from math import isqrt
from runpy import run_path

v = run_path("verify_nine.py")
R, M, power = v["R"], v["M"], v["power"]
y, w = power(R, 125)
Z = 2*y*w % 125
u = Z*Z % 125
a, b = (-2-4*u)%125, (1+6*u)%125
C = (a*a+a*b+3*b*b)%125
assert (Z,a,b,C) == (33,17,35,59)

# (1+omega)^2 + (2-omega)^2 = -1.
def square(a,b):
    return a*a-3*b*b, 2*a*b+b*b
x,y = square(1,1)
z,w = square(2,-1)
assert (x+z,y+w) == (-1,0)

assert 9*9+11*4 == 125
assert 44*44+11*100 == 3036 == 4*3*11*23
assert all(isqrt(k)**2 != k for k in (125,3036,125*3036))
assert power(M,4) == (1,0)
assert power(R,11) == power(M,11) == (1,0)
print(Z,a,b,C,x+z,y+w)
