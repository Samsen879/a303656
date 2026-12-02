from fractions import Fraction as F
from math import lcm

def order(a,m):
    z,k = a%m,1
    while z != 1:
        z,k = z*a%m,k+1
    return k

p, ell = 11,67
M = lcm(order(3,16),order(3,49),order(3,p))
L = (p-1)*(1+p*p)
c0 = 6+M*L
old = 16*27*49*ell
delta = p**5*pow(p**5,-1,old)
n = 3**c0+5+delta
X = F(2*n,3)
assert X<n<=2*X and M==420 and delta%old==1
assert pow(3,M,p**2)==1 and pow(3,M,p**3)!=1
assert pow(3,M,16*49)==1

mod = p**5
z = pow(3,c0,mod)
step = pow(pow(3,M,mod),-1,mod)
reject = deeper = 0
for j in range(1,L+1):
    z = z*step%mod
    u = (n%mod-5-z)%mod
    assert u
    v = 0
    while u%p==0:
        u//=p
        v+=1
    assert v>=2
    reject += v%2==1
    deeper += v>=3

assert order(pow(3,M,ell),ell)==p
restrict = [j for j in range(1,L+1)
            if (n-5-pow(3,c0-M*j,ell))%ell==1]
assert restrict==list(range(p,L+1,p))
err = F(reject)-F(L,p+1)
assert (reject,deeper,err)==(100,110,F(-5,3))
print(M,L,reject,deeper,err,ell,len(restrict))
