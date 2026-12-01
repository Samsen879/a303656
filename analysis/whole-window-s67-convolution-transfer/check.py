from fractions import Fraction as F
from math import ceil, gcd, isqrt, prod

def sqrt_up(x):
    g = 10**24
    return F(isqrt(int(x*g*g))+1,g)

theta = F(502294012804831,768000000000000)
beta = F(5,4)-theta
U,E = 714049643,93402
base = ceil(theta*(sqrt_up(F(U))+sqrt_up(F(3,4)*E))**2)
prefix = ceil((F(5,4)-F(396850262993,10**12))*F(3,4)*E)
room = 773686264-239018328-base-3553510-250991-1
lim = 51005774
assert (base,prefix,room) == (476305984,59765,54557450)
assert (sqrt_up(F(lim))+sqrt_up(F(prefix)))**2 < room
target = (lim-21200274-1-20543)//F(1011241206,10**9)
assert target == 29453859

Z = 19*2**61
def log_lower(x):
    y = 1-1/x
    return sum(y**n/n for n in range(1,81))
n = Z.bit_length()-1
L = log_lower(F(Z,2**n))+n*log_lower(F(2))
B = 2**14
cost = ceil(148619*10**18*beta*F(41,25)*(1+F(16,3)*B)
            *F(10003,10000)/(Z*L))
assert cost == 6407992
assert target-9161964-7613270-cost == 6270633

ks = [7,11,13,17,19,23,29,31,37,41,43,47,53]
K,D = prod(ks),prod(ks[:7])
p,r,s = 98*K+1,6*D+1,336*K+1
assert p>Z and r<Z and gcd(p*r*s,2*3*5*17)==1
for P,g,fs,orders in (
    (p,7,ks+[2,7,7],(49*K,49*K)),
    (r,3,ks[:7]+[2,3],(6*D,2*D)),
    (s,5,ks+[2,2,2,2,3,7],(21*K,336*K)),
):
    assert all(t>=2 and all(t%d for d in range(2,isqrt(t)+1)) for t in fs)
    assert prod(fs)==P-1 and pow(g,P-1,P)==1
    assert all(gcd(pow(g,(P-1)//t,P)-1,P)==1 for t in set(fs))
    for b,k in zip((3,5),orders):
        assert pow(b,k,P)==1
        assert all(pow(b,k//t,P)!=1 for t in set(fs) if k%t==0)

u = 49*K//D
assert u==246822949499 and u**3*2**16<p*p and u**6*B**4>=p**4
assert 49*K//gcd(49*K,21*K)==49*K//gcd(49*K,336*K)==7
assert F(1,49)-F(1,p)>F(1,50)
