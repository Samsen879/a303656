from fractions import Fraction as F
from hashlib import sha256
from math import isqrt
from runpy import run_path
from sys import argv

f = run_path(argv[1])
E,S,BASE,pell = (f[k] for k in ("E","S","BASE","pell"))
assert sha256(repr((E,S,BASE)).encode("ascii")).hexdigest() == (
    "9b254a4e3e28856666a9993ff6d4da89c555ead21e78852a1a4f4af3fe936d31")
assert E>=9 and S>=2*E and BASE[0]**2>2**50
assert 24641**2<24640**2+70400<24642**2
assert pell(E,5)==(1,3) and pell(S,5)==(1,0)

def red(x,p):
    x = F(x)
    return x.numerator*pow(x.denominator,-1,p)%p

def q(k,x):
    return 17600*x*x-2*k*(x*x+178*x+1)-k*k

s = F(668230885590907,7439738256025001)
k = 20*(1-10*s-19*s*s)/(1+s*s)
y0 = 100*(1+4*s-s*s)/(1+s*s)
assert -2<k<0 and (180+k)**2+y0*y0==50000
assert red(s,25)==7 and k.denominator.bit_length()<E
assert k.denominator%53==0 and k.denominator%53**2
assert pow(52,26,53)==1 and pell(2*S,53)==(1,0)
for p,r,point in ((79,31,(9,51)),(83,1,(56,75)),
                  (107,6,(59,32)),(151,34,(137,51))):
    assert (r*r-250)%p==0
    assert pell(2*S,p)==(1,0) and pell(2*E,p)==point
    a,b = point
    assert all(pow(red(q(k,(a+e*r*b)%p),p),(p-1)//2,p)==1
               for e in (-1,1))

def gap(k,n,ell):
    a,b = -k.numerator,k.denominator
    A,B,C = 17600*b*b+2*a*b,a*(2*b-a),356*a*b
    P,Q,R = A*B,C*(A+B),(A-B)**2+C*C
    delta = Q*Q-4*P*R
    assert delta==(A-B)**2*(C*C-4*A*B) and delta
    u,v = 4*P*pell(2*n)[0]+Q,4*P*pell(2*(n+ell))[0]+Q
    V2 = delta**2*250*pell(2*ell)[1]**2
    scale = 1<<(v.bit_length()+V2.bit_length()+24)
    x = isqrt((u*u-delta)*scale**2)
    y = isqrt((v*v-delta)*scale**2)
    lo,hi = v*x-u*(y+1),v*(x+1)-u*y
    assert lo*hi>0
    a,b = sorted((lo**2,hi**2))
    g = F(4*P*(V2*scale**2-b),scale**2)
    h = F(4*P*(V2*scale**2-a),scale**2)
    j = 2*ell-n
    assert j
    edge = 1 if j<0 else 2*Q*delta**2*pell(2*j)[0]
    assert edge-1<g<=h<edge
    return 1 if delta>0 else -1

assert gap(k,210,140)==1 and gap(k,210,70)==1
assert gap(F(-760,1637),40,27)==-1
print("exact gap controls passed; frozen local slope",s)