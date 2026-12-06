from fractions import Fraction as F
from math import ceil, isqrt, prod

def unit_log(x):
    y = 1 - 1/x
    lo = sum(y**j/j for j in range(1, 81))
    return lo, lo + y**81/(81*(1-y))

def logs(x):
    x = F(x)
    k = x.numerator.bit_length() - x.denominator.bit_length()
    if x < 2**k:
        k -= 1
    a, b = unit_log(x/2**k)
    l, u = unit_log(F(2))
    return a+k*l, b+k*u

Y = 35801
prime = bytearray(b'\1')*(Y+1)
for q in range(2, isqrt(Y)+1):
    if prime[q]:
        prime[q*q::q] = bytes((Y-q*q)//q+1)
assert 2*prod(F(q,q-1) for q in range(3,Y+1,4) if prime[q]) > F(1200,161)

Z, B = 19*2**61, 2**17
L, U = logs(Z)
b_lo, b_hi = logs(B)
a, b = F(297,250), F(86,125)
c_lo, c_hi = a*b_lo-b, a*b_hi-b
g_hi = a-c_lo/U
eps, lam = F(9,100000), F(Z,Z-1)
assert F(Z,B)>Y and a-c_hi/L>c_hi/L**2>0
assert F(1,420)/L+F(2,Z)<eps
assert lam*(1+3*eps)<F(10003,10000)

C = F(161,400)*F(4,5)*F(16,17)
upper = lam*C*F(B,Z)*((1+3*eps)*g_hi+(1+eps)*c_hi/L**2)
theta = F(502294012804831,768000000000000)
beta, J = F(5,4)-theta, F(1011241206,10**9)
scale = 148619*10**18
background = theta*J*F(41,25)*F(10003,10000)/(Z*L)
positive = ceil(scale*beta*upper)
signed = ceil(scale*((beta+theta*(J-1))*upper+background))
assert (positive,signed)==(72311185,73203317)
assert 125842296-positive==53531111
