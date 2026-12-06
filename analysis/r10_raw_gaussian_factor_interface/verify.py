from itertools import product
from math import gcd, isqrt
from random import Random
Z=(0,0)
def mul(x,y): return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def conj(x): return x[0],-x[1]
def norm(x): return sum(t*t for t in x)
def div(x,y):
    d=norm(y)
    z=mul(x,conj(y))
    assert all(t%d==0 for t in z)
    return tuple(t//d for t in z)
def gg(x,y):
    while y!=Z:
        n=norm(y)
        z=mul(x,conj(y))
        t=tuple((2*j+n)//(2*n) for j in z)
        v=mul(y,t)
        x,y=y,tuple(a-b for a,b in zip(x,v))
    return x
def extract(m,z):
    h=gg((m,0),z)
    c=gcd(*h)
    beta=tuple(t//c for t in h)
    F=norm(beta)
    c2=gcd(m,*z)
    assert c==c2
    z2=tuple(t//c for t in z)
    assert F==gcd(m//c,norm(z2))
    assert norm(h)==gcd(m*m,m*z[0],m*z[1],norm(z))
    e,rem=divmod(m,c*F)
    assert rem==0
    g=gcd(c,e)
    delta=tuple(t*g for t in beta)
    u,w=c//g,e//g
    assert norm(delta)*u*w==m and gcd(u,w)==1
    return beta,F,delta,u,w

def saturate(m,z):
    assert m%2==1 and gcd(*z)==1 and m%norm(z)==0
    F=norm(z)
    start=F
    while True:
        nf=gcd(m,F*F)
        if nf==F:break
        z=gg((m,0),mul(z,z))
        assert gcd(*z)==1 and norm(z)==nf
        F=nf
    oracle=1
    while gcd(m//oracle,start)>1:oracle*=gcd(m//oracle,start)
    assert F==oracle and gcd(F,m//F)==1
    return z,F

for m in range(1,101):
    for a,b in product(range(-8,9),repeat=2):
        beta,F,*_=extract(m,(a,b))
        if m%2:saturate(m,beta)
beta,F,*_=extract(125,(3,4))
assert F==25 and saturate(125,beta)[1]==125
assert extract(33,(1,4))[1]==1
assert [extract(65,z)[1] for z in [(2,1),(3,2)]]==[5,13]
assert norm(gg(gg((65,0),(2,1)),(3,2)))==1
assert norm(gg((2,0),mul((1,1),(1,1))))==4!=gcd(2,2**2)
print("28,900 raw inputs; exact integer lattice-index replay; odd support saturated")

