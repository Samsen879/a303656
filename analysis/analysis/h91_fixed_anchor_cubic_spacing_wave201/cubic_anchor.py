from fractions import Fraction as F
from hashlib import sha256
from math import isqrt
from runpy import run_path
from sys import argv

f = run_path(argv[1])
E,S,BASE,pell = (f[k] for k in ("E","S","BASE","pell"))
assert sha256(repr((E,S,BASE)).encode("ascii")).hexdigest() == (
    "9b254a4e3e28856666a9993ff6d4da89c555ead21e78852a1a4f4af3fe936d31")
assert E>=12 and S>=8*E and BASE[0]**2>2**50

def parameter(s):
    return (20*(1-10*s-19*s*s)/(1+s*s),
            100*(1+4*s-s*s)/(1+s*s))

def trace(j):
    return 2*pell(2*j)[0]

def gap(k,n,ell,sign):
    a,b = -k.numerator,k.denominator
    A,B,C = 17600*b*b+2*a*b,a*(2*b-a),356*a*b
    P,Q,R = A*B,C*(A+B),(A-B)**2+C*C
    delta = Q*Q-4*P*R
    c,h = F(Q,2*P),F(-delta,4*P*P)
    L,K = 32*P**3,8*P**3*delta**2
    C1,A2,D3 = 2*K*c,K*(3*c*c-2-h/2),K*(4*c**3-6*c-2*h*c)
    assert all(v.denominator==1 for v in (C1,A2,D3))
    C1,A2,D3 = map(int,(C1,A2,D3))
    a,b = 2*P*trace(n)+Q,2*P*trace(n+ell)+Q
    V2 = delta**2*250*pell(2*ell)[1]**2
    I = C1*(trace(2*ell-n)-trace(ell-n))-A2*trace(2*ell-2*n)
    scale = 1<<(b.bit_length()+V2.bit_length()+L.bit_length()+32)
    x = isqrt((a*a-delta)*scale**2)
    y = isqrt((b*b-delta)*scale**2)
    lo,hi = b*x-a*(y+1),b*(x+1)-a*y
    assert lo*hi>0
    j0,j1 = sorted((lo*lo,hi*hi))
    g,h = (L*(V2*scale**2-j)-I*scale**2 for j in (j1,j0))
    assert (0<g<h<scale**2) if sign==1 else (-scale**2<g<h<0)

k,y = parameter(F(668230885590907,7439738256025001))
assert (k+180)**2+y*y==50000
gap(k,1000,1200,1)
gap(k,1000,1450,1)
k0,y0 = parameter(F(11,127))
assert k0==F(-56,325) and (k0+180)**2+y0*y0==50000
gap(k0,100,120,1)
gap(k0,100,145,-1)

p = 101
assert pell(2*S,p)==(1,0) and pell(2*E,p)==(38,7)
assert pow(250,50,p)==100
kk = k.numerator*pow(k.denominator,-1,p)%p
a,b = 38,7
x,y = (a*a+250*b*b)%p,2*a*b%p
u = ((17600-2*kk)*x-356*kk*a-2*kk-kk*kk)%p
v = ((17600-2*kk)*y-356*kk*b)%p
assert (u*u-250*v*v)%p==46 and pow(46,50,p)==100
print("four exact gaps passed; frozen control excluded at 101")