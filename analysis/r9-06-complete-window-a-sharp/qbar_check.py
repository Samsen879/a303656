from fractions import Fraction as F
from math import isqrt

def log_interval(x,n=100):
    x=F(x);assert x>=1
    u=(x-1)/(x+1)
    value=sum((2*u**(2*k+1)/F(2*k+1) for k in range(n)),F())
    tail=2*u**(2*n+1)/((2*n+1)*(1-u*u))
    return value,value+tail


def atan_interval(x,n=20):
    x=F(x);assert 0<x<1 and n%2==0
    lower=sum(((-1)**k*x**(2*k+1)/F(2*k+1) for k in range(n)),F())
    return lower,lower+x**(2*n+1)/F(2*n+1)


def qbar():
    # Machin's identity is verified by exact tangent addition.
    t=F(1,5)
    t2=2*t/(1-t*t);t4=2*t2/(1-t2*t2)
    assert (t4-F(1,239))/(1+t4/F(239))==1
    lo5,hi5=atan_interval(F(1,5));lo239,hi239=atan_interval(F(1,239))
    pi_lower=16*lo5-4*hi239
    assert pi_lower>F(314159,100000)
    l2,u2=log_interval(2);l3,u3=log_interval(3);l5,u5=log_interval(5)
    assert u3<F(1098613,10**6) and u5<F(804719,500000)
    assert 6*log_interval(10)[1]<14 and 55*l2>38
    h=10**6
    common=3/F(314159,100000)**2+F(14,h)+F(3,2*h)+F(1,2*h*h)
    a3=common*F(1098613,10**6)+F(3,4*h)
    a5=common*F(804719,500000)+F(5,16*h)
    assert a3<F(167,500) and a5<F(49,100)
    z=2**55
    r3=isqrt(isqrt(z));r5=isqrt(isqrt(9*z//100))
    assert r3**4<=z<(r3+1)**4
    assert 100*r5**4<=9*z<100*(r5+1)**4
    h3,h5=r3*r3,r5*r5
    assert (h3,h5)==(189805729,56942116) and min(h3,h5)>h
    psi_upper=(1+F(11,38000))*z
    assert psi_upper<F(1001,1000)*z
    pieces=[F(1001,1000)*z,F(167,500)*h3*h3,F(49,100)*h5*h5]
    claimed=sum(pieces,F())
    assert claimed==F(24843179893882023351,500)
    return {"Z":z,"H3":h3,"H5":h5,"qbar":str(claimed)}
