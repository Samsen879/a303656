from fractions import Fraction as F
from math import ceil, isqrt, lcm, prod

def sqrt_up(x):
    g = 10**25
    return F(isqrt(int(x*g*g))+1,g)

def log_unit(x):
    y = 1-1/x
    s = sum(y**n/n for n in range(1,81))
    return s,s+y**81/(81*(1-y))

l2,u2 = log_unit(F(2))
def ln(x):
    n = x.bit_length()-1
    a,b = log_unit(F(x,2**n))
    return a+n*l2,b+n*u2

Z,scale = 19*2**61,148619*10**18
W = isqrt(Z)
_,LZ = ln(Z)
_,LW = ln(W)
_,L81 = ln(81)
Y = 2**49
assert Y < 150000*prod([2,3,5,7,11,13,17,19,23,29])
p = 1006003
assert all(p%d for d in range(2,isqrt(p)+1))
assert p**3 <= Z < p**4 and pow(3,p-1,p*p)==1
rare = scale*(F(41,25)/((p-1)*p**3)+F(28,2**85)+F(16,2**98))
assert rare < F(346,1000)
assert 6270633-ceil(rare)==6270632

linked = scale*F(169,168)**2*(
    F(W*(W+1),2*Z*Z)*(F(6,5)*LZ+F(8,5))
    +(F(3,5)*LW+F(11,10))/W**2)
free = scale*F(41,25)*(F(7,6)*L81/Z+F(1,Z**2))
powers = ceil(rare+linked+free)
assert (ceil(linked),ceil(free),powers)==(146250,28523,174773)

# Native top-digit control at the first omitted power of 13.
assert 13**17 <= Z < 13**18
shift = lcm(28,3*13**16)
assert pow(3,shift,29*13**17)==1
assert pow(3,shift,13**18)!=1 and pow(3,13*shift,13**18)==1

deep = powers+ceil(scale*F(3,Z))
mass = 529544394+deep
theta = F(502294012804831,768000000000000)
beta = F(5,4)-theta
base = ceil(theta*(sqrt_up(F(mass))+sqrt_up(F(3,4)*93402))**2)
prefix = 59765
room = 773686264-239018328-base-3553510-250991-1
lim = 169957271
assert (mass,base,room)==(529729344,354472232,176391202)
assert (sqrt_up(F(lim))+sqrt_up(F(prefix)))**2 < room

u44 = ceil(F(2,5)*mass+F(3,5)*(deep+23533348+23051726+18))
tower = ceil(beta/32*(mass+u44))
target = (lim-tower-1-20543)//F(1011241206,10**9)
assert (u44,tower,target)==(239953763,14334659,153872357)
assert target-9161964-7613270-6407992-1==130689130
