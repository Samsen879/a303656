from math import gcd,isqrt

h,c,d=32,108254,202023
M,Q,S=9*2**h,27*2**(2*h-2),9*2**(h-1)
a,u,v=16393864666,186381,1171847
V=u*u+v*v
assert a%16==10 and a%3!=0 and gcd(u,v)==1
assert V==1407963268570==a+36*M
primes=(6247,43,23,7,607,263,227,139,310547,19,7,211,31,32911,
        79,83,4259,7,331,47,307,1459,991,2683,7,23,71,479,
        19,16703,2879,7,11,4099,19571,3167)
assert len(primes)==36
for j,p in enumerate(primes):
    n=a+j*M
    assert p%4==3 and all(p%f for f in range(2,isqrt(p)+1))
    assert n%p==0 and n%(p*p)!=0

L=3**c+5**d
U=3**(c+1)+5**(d+1)
D=U-L
assert -D%M==a
H=(D+V)//2
assert H%S==0
T=H//S
r=pow(u,-1,v)
s=(1-u*r)//v
assert u*r+v*s==1
X=5**(2*d+2)
rad=V*(X-L)-H*H
assert rad>0
j=(isqrt(rad)//S+1-(u*s-v*r)*T+V-1)//V
x,y=S*(r*T-v*j),S*(s*T+u*j)
N=L+x*x+y*y
assert N==U+(x-u)**2+(y-v)**2 and X<N<2*X and (N-L)%Q==0
assert all(3**(4*cc)<=X<=3**(8*cc) and 5**(2*dd)<=X<=5**(3*dd)
           for cc,dd in [(c,d),(c+1,d+1)])
p=7
opts=[k for k in range(p*p) if (S*S*k*k-D)%p==0 and (S*S*k*k-D)%(p*p)!=0]
assert opts[0]==0
z=isqrt(X-L)//S+1
z+=(opts[0]-z)%(p*p)
Nbad=L+(S*z)**2
assert X<Nbad<2*X and (Nbad-L)%Q==0
assert (Nbad-U)%p==0 and (Nbad-U)%(p*p)!=0
print('PASS: 36 excluded integers, exact minimum, two native targets')
