from fractions import Fraction
from math import gcd, isqrt
from runpy import run_path

s = run_path("verify_nine.py")
R, M, P = s["R"], s["M"], s["power"]
p, h = 83, 41
assert p%4 == 3 and all(p%d for d in range(2,isqrt(p)+1))

def eta(n):
    a,b = 1,0
    for _ in range(n):
        a,b = (19*a+60*b)%p, (6*a+19*b)%p
    return a,b

S = 2*eta(12)[0]
assert eta(41)==(1,0) and eta(1)!=(1,0)
assert (S*S+356*S+121284)%p == 0
assert gcd(20*M,h)==1
assert [(u-20*R)*pow(20*M,-1,h)%h for u in (-12,12)]==[7,27]

def raw(k,q):
    y,w = P(R+M*k,q)
    Z = 2*y*w % q
    return (500*Z**4+180*Z*Z+61)%q

assert P(4*M*h,p**2)==(1,0)
assert P(4*M*h,p**3)==(1,p*p*59)
assert [k for k in range(h) if raw(k,p)==0]==[7,27]
assert raw(0,p)==42
assert raw(7,p*p)==p*42
assert raw(27,p**3)==p*p*44
assert (raw(27+h,p**3)-raw(27,p**3))//p**2%p==32
assert (44+32*9)%p==0 and raw(27+h*9,p**4)==p**3*28
assert Fraction(1,h)+Fraction(1,h*(p+1))==Fraction(85,3444)
assert (2*raw(7,4259**2)-49)%4259**2==4259*4017
print("t+61 veto",p,"k=7 mod",h,"all-depth density",Fraction(85,3444))
