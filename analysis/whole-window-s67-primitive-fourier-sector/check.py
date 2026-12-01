from fractions import Fraction as F
from math import ceil, isqrt, prod

def log_unit(x):
    y = 1 - 1/x
    s = sum(y**j/j for j in range(1,81))
    return s, s+y**81/(81*(1-y))

l2,u2 = log_unit(F(2))
G = 10**26
def ln(x):
    x = F(x)
    k = x.numerator.bit_length()-x.denominator.bit_length()
    if x < F(2)**k: k -= 1
    a,b = log_unit(x/F(2)**k)
    a += k*(l2 if k >= 0 else u2)
    b += k*(u2 if k >= 0 else l2)
    return F(-ceil(-a*G),G), F(ceil(b*G),G)

def sqrt_up(x):
    return F(isqrt(int(x*G**2))+1,G)

Z = 19*2**61
L,Lup = ln(Z)
K = F(167,500)*57500**4+F(49,100)*52200**4+F(34,10)*10**14
assert F(891,500)*(Lup+1/(2*L))/(1-K/((Z-1)*L)) < 81

B = 35801
ok = bytearray(b'\1')*(B+1)
for p in range(2,isqrt(B)+1):
    if ok[p]: ok[p*p::p] = bytes((B-p*p)//p+1)
excluded = [2,3,5,17]+[p for p in range(7,B+1,4) if ok[p]]
J = F(22,7)**2/6*prod(1-F(1,p*p) for p in excluded)
assert J < F(1011241206,10**9)

beta = F(5,4)-F(502294012804831,768000000000000)
old = 148619*10**18*beta*F(41,25)*J/Z*(1+F(7,6)*ln(81)[1])
proper = ceil(old+(J-1)*417919676)
finite = ceil((sqrt_up(F(proper))+sqrt_up(F(79686)))**2)
target = (49076240-21200274-1-ceil(old))//J
assert (ceil(old),proper,finite,target) == (
    20543,4718464,6024520,27545774)
