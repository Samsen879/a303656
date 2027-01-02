"""Here: python3 -I -B code/lowbeta.py | cmp - code/receipts/lowbeta.txt
Diagnostic only, mpmath 1.3.0. Not used to certify zero counts.
"""
import mpmath as mp
from math import comb,factorial
mp.mp.dps=46
B=11;N=3;n=12;h=mp.mpf(1)/12;T=32
def bs(t,r):
    # nth convolution of uniforms of radius h and its first derivative
    t=t/(2*h)+n//2
    d=n-1-r
    return sum(comb(n,j)*(-1)**j*max(0,t-j)**d for j in range(n+1))/(factorial(d)*(2*h)**(r+1))
f0=bs(0,0)
def v(t):
    a=mp.mpf(N)/(N-1)
    return (1-mp.exp(-t)/N)*a*mp.exp(-B*t)*((1-B*t)*bs(t,0)+t*bs(t,1))/f0
def U(w):
    z=h*(w-B)
    return mp.mpf(N)/(N-1)*(mp.sinh(z)/z)**n*n*h*(mp.coth(z)-1/z)/f0
def V(s):return -s*U(s)+(s-1)*U(s-1)/N
chi=[0,1,0,-1];odd=1
def hardy(t):
    z=mp.mpc('.5',t)
    return mp.re(mp.exp(mp.j*(mp.im(mp.loggamma((z+odd)/2))+t*mp.log(len(chi)/mp.pi)/2))*mp.dirichlet(z,chi))
def zero_sum():
    total=0;cnt=0;t=mp.mpf(0);v=hardy(t)
    for j in range(1,T*4+1):
        x=mp.mpf(j)/4;w=hardy(x)
        if v*w<0:
            a=mp.findroot(hardy,(t,x),tol=mp.mpf('1e-38'))
            assert abs(hardy(a))<mp.mpf('1e-30') and t<a<x
            rho=mp.mpc('.5',a)
            total+=2*mp.re(mp.power(N,rho)*V(rho))/mp.log(N)
            cnt+=1
            print('zero',cnt,mp.nstr(a,16),mp.nstr(total,16))
        v=w;t=x
    return total
if __name__=='__main__':
    assert abs(v(mp.mpf(0))-1)<mp.mpf('1e-40')
    z=zero_sum()
    W=sum((1 if p%4==3 else -1)*mp.log(p)*v(mp.log(mp.mpf(p)/N))/mp.log(N) for p in [3,5,7])
    print('arithmetic spectral gap',mp.nstr(W,17),mp.nstr(z,17),mp.nstr(abs(W-z),7))
    # Modulus 2 involves Q, so the archimedean term for beta does NOT disappear.
    def integrand(t):
        x=N*mp.exp(t)
        return mp.mpf(N)/(N-1)*t*mp.exp(-B*t)*bs(t,0)/f0*x/(x+1)**2/mp.log(N)
    arch=mp.quad(integrand,[2*h*j for j in range(-n//2,n//2+1)])
    print('beta arch corrected spectral gap',mp.nstr(arch,16),mp.nstr(z+arch,16),mp.nstr(abs(W-z-arch),7))
    N=5;n=18;f0=bs(0,0)
    odd=0;chi=[0,1,0,-1,0,-1,0,1]
    a=zero_sum()
    odd=1;chi=[0,1,0,1,0,-1,0,-1]
    b=zero_sum()
    z=(a+b)/2
    W=sum(y*mp.log(p)*v(mp.log(mp.mpf(k)/N))/mp.log(N) for k,p,y in [(5,5,1),(9,3,-1),(13,13,1),(17,17,-1)])
    print('Q(i) arithmetic spectral gap',mp.nstr(W,17),mp.nstr(z,17),mp.nstr(abs(W-z),7))
    print('recovered',mp.nstr(1+z-W,16))
