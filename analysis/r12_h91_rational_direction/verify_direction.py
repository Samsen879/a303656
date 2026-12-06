from math import isqrt
from verify_nine import power, R, M

checks=((2,31,2,124),(4,19,4,152),(8,31,1,589),
        (9,11,1,55),(10,23,1,483),(20,11,1,66),(25,179,2,29714))
for a,p,s,b in checks:
    q=p*p
    assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
    z=4*s*(1+250*s*s)*pow((1-250*s*s)**2,-1,q)%q
    assert (500*z**4+180*z*z+a)%q==b and b%p==0 and b!=0
    d=500*a-8100
    assert d<0 or isqrt(d)**2!=d

def pell_t(k,q):
    y,w=power(R+M*k,q)
    z=2*y*w%q
    return (500*z**4+180*z*z)%q

p=4259
assert power(M,p*p)==(1,0)
assert (2*pell_t(0,p*p)+73)%(p*p)==p*4017
p=79
assert (pell_t(47,p**3)+9)%p**2==0
assert (pell_t(47,p**3)+9)%p**3!=0
assert (pell_t(47,83**2)+9)%83!=0
print("PASS: seven direction gaps, seven conic controls, e=73, k=47")
