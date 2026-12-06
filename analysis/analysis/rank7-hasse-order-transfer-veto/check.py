from hashlib import sha256
from math import gcd, isqrt

def envelope(C,s,q):
    assert q>=16 and 1<s<C
    H=1+2*(isqrt(C)+1)
    return abs(C-s*q)*q+2*C*H<q*q

def count(p,a,b):
    assert all(p%d for d in range(2,isqrt(p)+1))
    assert (4*a**3+27*b*b)%p
    chi=[-1]*p
    chi[0]=0
    for x in range(1,p):
        chi[x*x%p]=1
    return p+1+sum(chi[(x*x*x+a*x+b)%p] for x in range(p))

C,r=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
N=C-2370**2
assert r==0 and sha256(str(C).encode()).hexdigest()==(
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2")
assert pow(2,C-1,C)!=1

# First step of the previously verified ECPP certificate for N.
t=185361075804421024424991537576754605875061055749448143461328816872704934680939360678063091417464257738080468677152324025370176
u=27877680016112920600520982751828363525677037317375185609099268427547517962857728392935789393307678943535142465924345068593850
s=486854
q,r=divmod(N+1-t,s)
assert r==0 and 4*N==t*t+85*u*u
assert q.bit_length()==813 and s==2*229*1063
assert sha256(str(q).encode()).hexdigest()==(
    "108db917b09bf4552f942a67257cd87d6db483ddd3097f1bf12c7a4c203fb5e3")
assert abs(C-s*q).bit_length()==417
assert envelope(C,s,q) and gcd(C,s)==1

p,N0,C0,s0,q0=827,2477,2481,3,827
assert C0==N0+2**2==3*p
assert count(N0,1,122)==s0*q0 and count(p,1,66)==q0
assert envelope(C0,s0,q0) and gcd(C0,s0)==3

p,N0,C0,s0,q0=11,29,33,2,17
assert C0==N0+2**2==3*p
assert count(N0,1,14)==s0*q0 and count(p,2,4)==q0
assert abs(C0-s0*q0)==1 and gcd(C0,s0)==1
assert not envelope(C0,s0,q0)
print("literal obstruction and both exact controls verified")
