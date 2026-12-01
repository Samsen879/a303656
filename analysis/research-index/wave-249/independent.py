from collections import Counter
from fractions import Fraction as F
from decimal import Decimal as D, localcontext
from itertools import product
from math import gcd
from pathlib import Path

# Conditional clock estimate with constants checked in squared form.
c=F(2,3)*2**98
z,u=2**94,2**31
linear3=F(6*69+6,1)/F(9,10)
linear5=F(18*69,1)/F(3,5)
assert F(64,21)*(linear3*F(17,4)+linear5*F(49,20))<22000
assert F(64,21)*linear3*45<65000
b=270/c
var=4*u*u*b*b+2*z*(F(22000**2,u*c*c)+F(65000**2*z,c**4))
phi=F(193,100)*F(2350,36)*(F(25,3)/c+F(1475,216)/c**2)
assert 15*var**3+25*b*b*var**2+b**4*var<phi**3/10**12
m,p=1512,13
def orbit(base,m):
    vals=[]
    v=1
    while v not in vals:
        vals.append(v)
        v=v*base%m
    return vals[vals.index(v):]
sq=Counter(i*i%m for i in range(m))
kernel=[0]*m
for a,b in product(sq,repeat=2):
    kernel[(a+b)%m]+=sq[a]*sq[b]
assert max(kernel)==2304*2
def read(A,B):
    tape=[0]*p
    for a,b in product(A,B):
        tape[(a+b)%p]+=kernel[(179-a-b)%m]
    return F(p*tape[2]-sum(tape),p*m*len(A)*len(B))
a,b=([pow(3,i,m*p) for i in range(12)],[pow(5,i,m*p) for i in range(8)])
actual=read(a,b)-read(orbit(3,m*p),orbit(5,m*p))
def sep(n):
    return [(j+m*((k-j)*pow(m,-1,p)%p)) for j,k in product(orbit(n,m),orbit(n,p))]
assert actual==-F(545,9828) and read(a,b)-read(sep(3),sep(5))==F(1537,29484)
print("literal centered phase and clock constants",actual)

with localcontext() as ctx:
    ctx.prec=40
    x=D('0.5').sqrt()
    a=sum(x**(2*k+1)/D(2*k+1) for k in range(200))
    c=1-x**-1+a
    assert D('.11862641298045')<1-a<D('.11862641298047')
    assert D('.46716002464644')<c<D('.46716002464646')
    assert D('.0140722258565')<(1-a)**2<D('.0140722258567')
    print("half-power chamber masses",*(format(x,'.13f') for x in (1-a,c,(1-a)**2)))

# Separate quotient-ring resultant and both 53-adic controls.
import sympy as sy
from sympy.polys.matrices import DomainMatrix
z=sy.Symbol('z')
domain=sy.QQ_I
def P(c):
    return sy.Poly.from_list(c[::-1],z,domain=domain)
U=[501228532251972,7584175557,22030,73357241204652567645542560]
V=[1005558538971546,1956284379,2214,-258332181548692548]
W=[6212112102,316809549,79153767]
Z=[6849037377,354927825,161030268]
A=P(U)+sy.I*P(V)
B=P(W)+sy.I*P(Z)
BB=P(W)-sy.I*P(Z)
def result_norm(Q):
    cols=[[domain.convert(((Q*P([0]*k+[1])).rem(A)).nth(j)) for j in range(3)] for k in range(3)]
    a=DomainMatrix([list(row) for row in zip(*cols)],(3,3),domain).det()*domain.convert(A.LC())**Q.degree()
    return int(a.x*a.x+a.y*a.y)
s,t=result_norm(B),result_norm(BB)
common=4*21**24
assert gcd(s,t)==common and s%(common*53*173)==t%(common*18541)==0
assert (s//(common*53*173)).bit_length()==422 and (t//(common*18541)).bit_length()==421
print("quotient-ring resultant norm identities verified")

def ev(coef,x,m):
    y=0
    for a in reversed(coef):
        y=(x*y+a)%m
    return y
def j(x,m):
    a,b,c,d=[ev(k,x,m) for k in (U,V,W,Z)]
    return (a*a+b*b+x*(c*c+d*d))%m
def g(x,m):
    z=x+5**10
    return (pow(z,27,m)-pow(z,20,m)+pow(3,540,m)-pow(3,113,m)+7986363)%m
def lift(fn,x,p,n):
    m=p
    while m<p**n:
        x,=(x+i*m for i in range(p) if fn(x+i*m,m*p)==0)
        m*=p
    return x
def valuation(x,p):
    assert x
    n=0
    while x%p==0:
        n+=1
        x//=p
    return n
p=53
i=lift(lambda x,m:(x*x+1)%m,23,p,9)
r=lift(j,16,p,9)
def forms(x,m,c,d):
    a,b,e,f=[ev(k,x,m) for k in (U,V,W,Z)]
    return ((a+i*b+(c+d*x)*(e+i*f))%m,(x*(e-i*f)-(c+d*x)*(a-i*b))%m)
def h(x,m):
    return -x*g(x,m)*j(x,m)%m
a,b=448883308913,43
x=lift(lambda x,m:forms(x,m,a,b)[0],16,p,8)
w=h(x,p**4)
assert valuation(w,p)==2 and pow(w//p**2,(p-1)//2,p)==1
assert valuation(forms(r,p**3,a,b)[1],p)==1
a,b=168601969327,910537990919
x=lift(lambda x,m:forms(x,m,a,b)[0],16,p,8)
assert valuation(h(x,p**8),p)==5
for x in (r+2*p**2,r+8*p**2):
    assert forms(x,p**6,a,b)[1]==0
    w=h(x,p**4)
    assert valuation(w,p)==2 and pow(w//p**2,(p-1)//2,p)==1
print("independent literal 53-adic controls verified")
