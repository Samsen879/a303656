from math import gcd, isqrt
from runpy import run_path

# Run beside the earlier replay.py and M_ecpp.json.
v = run_path("replay.py")
C, r = divmod(3**540 + 5**270 + 7986363 - 3**113 - 5**200,
              441*39929)
u = 2370
M = C-u*u
assert r == 0 and M == v["M"] and C%24 == 17 and M%8 == 5
assert gcd(C, 2*u*M) == 1
i = pow(2, (M-1)//4, M)
assert i*i % M == M-1 and pow(i, (M-1)//2, M) == M-1

B = M-4*u-4
b = isqrt(B)
b += b*b != B
assert b.bit_length() == 416
assert (M-2*u)**2-4*C == M*B

# Positive control: M=5, u=6, C=41.
assert 41 == 5+6**2 == 4**2+5**2
assert 13**2-5 == 4*41
# z=(-3-4*w)+i*(-2-3*w), w=(1+sqrt(5))/2.
a,b0,c,d = -3,-4,-2,-3
N = lambda x,y: x*x+x*y-y*y
assert N(a,b0)+N(c,d) == 6 and a*d-b0*c == 1
assert N(a,b0)-N(c,d) == 4
assert 2*a*c+a*d+b0*c-2*b0*d == 5

# Negative control: M=173, u=6, C=209.
assert 209 == 173+6**2 == 11*19
assert 209%121 == 88 and pow(173%11,5,11) == 10
print(C.bit_length(), M%8, b.bit_length(), 41, 209)
