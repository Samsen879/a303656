from math import gcd, isqrt, lcm, prod

w=145136801226917022041956472894336429954
G,B,e=(7969,504),(39480499,2496966),(3,1)
L=4760034221002200000
n0=35100037
p,o=15552907,2592151

def mul(x,y,m,D=250):
    a,b=x
    c,d=y
    return (a*c+D*b*d)%m,(a*d+b*c)%m

def power(x,k,m,D=250):
    r=(1,0)
    while k:
        if k&1: r=mul(r,x,m,D)
        x=mul(x,x,m,D)
        k//=2
    return r

def jac(a,m):
    a%=m
    s=1
    while a:
        while not a%2:
            a//=2
            if m%8 in (3,5): s=-s
        a,m=m,a
        if a%4==m%4==3: s=-s
        a%=m
    return s if m==1 else 0

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

def F(a,b):
    d=a*a-250*b*b
    u=a*b+w*d
    return 11*u*u+(200*b*b+36*d)*u-16*d*d

A,C=(11*w*w+36*w-16)//4,F(5,1)
K=F(0,1)//(16*5**5*41)
c=K//(3*p)
assert F(0,1)==16*5**5*41*K==16*5**5*41*3*p*c
assert c.bit_length()==227 and gcd(c,30*p)==1
assert 10+7*227<10*256
assert power(e,10,10**10,10)==(B[0],5*B[1])

def half(t,m):
    return mul(power((G[0],5*G[1]),10,m,10),
               power(e,n0+L*t,m,10),m,10)

def torus(t,m):
    x,y=half(t,m)
    u=pow(31,-20,m)
    return (x*x+10*y*y)*u%m,2*x*y*u%m

def squareword(t,m):
    z=torus(t,m)[0]
    return jac(z,m),jac(16*z**4-20*z*z+5,m)

def previous(t):
    m=A*C
    x,y=half(t,m)
    a,b5=power((x,y),10,m,10)
    V=x**4+100*x*x*y*y+500*y**4
    W=x**4+20*x*x*y*y+20*y**4
    return tuple(jac(q,A) for q in (x,V,y,W))+(jac(a-b5,C),)

def Fmod(t,m):
    a,b=mul(power(G,100,m),power(B,n0+L*t,m),m)
    return F(a,b)%m

D0=lcm(13,169,221,3151,o)
D=lcm(D0,1901)
Q=(13,17,23,137,19,136429,1901)
assert all(prime(q) and D%q==0 for q in Q)
assert D==13**2*17*23*137*19*136429*1901
assert gcd(o,D//o)==1 and o==19*136429 and prime(p)
def cap(q):
    u=1
    while u*q<2**235: u*=q
    return u

S=prod(cap(q) for q in Q[:-1])
E=S*cap(1901)
assert E%D==0
H=power(e,2*L,c,10)
U=power(H,E,c,10)
assert (U[0]**2-10*U[1]**2)%c==1 and gcd(c,U[0]-1)==1

# True Chebyshev permutation, lifted only on the independent quotient.
Hp=power(e,2*L,p,10)
W0=torus(0,p)
assert power(Hp,o,p,10)==(1,0)
assert all(power(Hp,o//q,p,10)!=(1,0) for q in (19,136429))
r=power(W0,o,p,10)
assert r!=(1,0) and power(r,3,p,10)==(1,0)
a,b=power(W0,6,p,10)
assert power(Hp,333444,p,10)==(a,-b%p) and gcd(5,o)==1
assert power(e,2*L,3,10)==torus(0,3)==(1,0)

panel=(79,677,5303,6301,p,3803)
for q,d in zip(panel,(13,169,221,3151,o,1901)):
    assert prime(q) and power(B,L*d,q)[1]==0
assert prime(9438893953)
frozen=(128,3,3125,7,13,31,43,59,103,41**3,9438893953)
assert all(power(B,L,m)==(1,0) for m in frozen)
a,b=power(B,L,19)
assert b==0 and a!=0

t0=4491+214*S
for k,want in ((0,(-1,-1)),(52,(1,1)),(147,(-1,1)),(202,(1,-1))):
    t=t0+E*k
    assert torus(t,p)==torus(4491,p)
    assert squareword(t,p)==(1,1)
    assert squareword(t,c)==squareword(t,K)==want
    assert previous(t)==(1,)*5
    assert (Fmod(t,128),Fmod(t,3125),Fmod(t,41**3))==(16,3100,31*41**2)
    assert jac(31,41)==1 and jac(3100//25,5)==1
    assert tuple(Fmod(t,q) for q in panel)==(52,640,4104,2151,12522779,898)
    assert all(jac(Fmod(t,q),q)==1 for q in panel+(3,7,13,19,31,43,59,103,9438893953))

# The all-pass row still has two coprime odd-valuation witnesses.
for r in (1,-1):
    numerator=F(r,1)
    m=4*numerator
    a,b=mul(power(G,100,m),power(B,n0+L*t0,m),m)
    d=(a-r*b)%m
    assert numerator%2==1 and d%4==1
    assert gcd(d,numerator)==1 and jac(d,numerator)==-1
print('PASS independent primary complement, lifted Chebyshev clock, four actual sign rows and original quartic veto')
