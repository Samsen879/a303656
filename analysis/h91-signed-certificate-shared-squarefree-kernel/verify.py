from itertools import product
from math import gcd, isqrt

def forms(C,u,v):
    a=11*u*u-16*v*v
    b=4*C*u*v
    return a+b,a-b

for C,u,v in product((1,3,5,7),range(32),range(8)):
    if not (u%2 or v%2):
        continue
    q=1 if u%2 else (4 if u%4 else 16)
    a,b=forms(C,u,v)
    assert a%q==b%q==0
    a,b=a//q,b//q
    assert a%2==b%2==1 and (a*b)%8 in (1,3,5)
    if (a*b)%8==1:
        assert a%4==b%4==3

def shared_kernel(C,u,v):
    assert gcd(u,v)==1
    a,b=forms(C,u,v)
    g=gcd(a,b)
    return all(isqrt(abs(n)//g)**2 == abs(n)//g for n in (a,b))

assert forms(35,16,1)==(35*144,35*16)
assert shared_kernel(35,16,1)
z,r=12,2788
C=50*z*z+9
assert forms(C,r,1)[1]==100*226**2
assert not shared_kernel(C,r,1)
assert 100*z**4+36*z*z+5==383**2+1390**2
mod11={i*i%11 for i in range(11)}
assert {d for d in range(11) if { (1-d)%11,(1+d)%11 }<=mod11}=={0,3,8}
print("dyadic classes, shared-kernel and single-sign controls passed")
