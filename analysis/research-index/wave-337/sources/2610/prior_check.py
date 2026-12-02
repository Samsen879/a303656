from fractions import Fraction
from math import gcd, isqrt, lcm, prod

w=145136801226917022041956472894336429954
L,D=4760034221002200000,44609406249510973
eps=(3,1)
q,nq=3476550929,217284433

def mul(x,y,m):
    a,b=x
    c,d=y
    return (a*c+10*b*d)%m,(a*d+b*c)%m

def power(x,k,m):
    r=(1,0)
    while k:
        if k&1: r=mul(r,x,m)
        x=mul(x,x,m)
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
        if a%4==m%4==3:s=-s
        a%=m
    return s if m==1 else 0

def F(a,b):
    d=a*a-250*b*b
    u=a*b+w*d
    return 11*u*u+(200*b*b+36*d)*u-16*d*d

A,B=(11*w*w+36*w-16)//4,F(5,1)
la=(79,444923169962213176298587849,
    1648070076096173630428103755791474218281491499231)
lb=(3,13,677,5303,6301,91515116676084741431754458419669,
    5811598282796044984242985905526400651)
assert prod(la)==A and 25*prod(lb)==B
Ea=lcm(*(p-jac(10,p) for p in la))
Eb=lcm(50,*(p-jac(10,p) for p in lb))
raw=lcm(Ea,Eb)
E=raw//gcd(raw,L*D//2)
assert E==63673178337926535237283516974548104468590971956180268895761782331831187018147270800868424261456155019789028981961461379091585847768341
assert power(eps,L*D*E,A*B)==(1,0)
assert nq==59*3682787 and (E%59,E%3682787)==(19,2358548)
assert gcd(E,nq)==1

# Exact replay of the true selected D fibre and the local boundary inputs.
def cap(p):
    a=1
    while a*p<2**235:
        a*=p
    return a

S=prod(cap(p) for p in (13,17,23,137,19,136429))
t0=4491+214*S
n=35100037+L*t0
def half(m):
    return mul(power((7969,2520),10,m),power(eps,n,m),m)

def torus(m):
    x,y=half(m)
    s=pow(31,-20,m)
    return (x*x+10*y*y)*s%m,2*x*y*s%m

def value(m):
    a,b5=power(half(5*m),10,5*m)
    assert b5%5==0
    return F(a,b5//5)%m

x,y=half(A*B)
a,b5=power((x,y),10,A*B)
assert tuple(jac(z,A) for z in (
    x,x**4+100*x*x*y*y+500*y**4,y,x**4+20*x*x*y*y+20*y**4
))+(jac(a-b5,B),)==(1,)*5
assert value(41**3)==31*41**2 and jac(31,41)==1
assert value(3803)==898 and jac(898,3803)==1

assert all(q%d for d in range(2,isqrt(q)+1))
assert q-1==16*nq and jac(10,q)==jac(2,q)==1
assert power(torus(q),4*nq,q)==(q-1,0)
assert power(eps,2*L*D*nq,q)==(1,0)
assert all(power(eps,2*L*D*(nq//p),q)!=(1,0) for p in (59,3682787))

K=F(0,1)//(16*5**5*41)
r,rem=divmod(K,3*15552907*q)
assert rem==0
M=299110139256367368046274982189512590589393887855763753
assert gcd(M,nq)==1 and power(eps,2*L*D*M,r)==(1,0)
assert gcd(r,power(torus(r),20*M,r)[0]-1)==1

# Upper numerators for the possible boundary counts 0 and 8.
J=16*59
g=10*J-3
assert (J,g)==(944,9437) and 58962**2<q<58963**2
bounds=[Fraction(q+1+2*g*58963-b,4*(q-1)) for b in (0,8)]
assert bounds==[Fraction(143419331,434568866),
                Fraction(573677323,1738275464)]
assert max(bounds)<Fraction(330027,10**6)
assert Fraction(186*58963+6,4*(q-1))<Fraction(789,10**6)
print("PASS exact overlap 1, fixed-fibre and old-gate controls, boundary arithmetic")

# The additional square class is the cubic factor of the original F at q.
eta=525858778
roots=tuple(-j%q for j in (109752059,1175999015,1361832011))
assert eta*eta%q==250 and jac(eta,q)==1
assert len(set((0,)+roots))==4
co=[895811639]
for v in (0,)+roots:
    co=[(-v*(co[i] if i<len(co) else 0)+(co[i-1] if i else 0))%q
        for i in range(len(co)+1)]
assert co==[F(0,1)%q,(-5500*w-8800)%q,
            (8011-17800*w-5500*w*w)%q,(22*w+36)%q,(11*w*w+36*w-16)%q]

def G(a,b):
    return 895811639*prod(a-v*b for v in roots)%q

wp=torus(q)
w0=(wp[0]+wp[1]*eta*pow(5,-1,q))%q
assert w0==1015592691 and jac(w0,q)==1
I=(q-1)//nq
assert I==16 and gcd(10,nq)==1
target=pow(w0,10*nq,q)
assert target==2389532442
for v in (0,)+roots:
    assert (v*v-250)%q!=0
    assert pow((v+eta)*pow(v-eta,-1,q)%q,nq,q)!=target
assert jac(G(eta,1),q)==jac(G(-eta,1),q)==1

S=lcm(E,M)
assert gcd(S,nq)==1
assert power(eps,L*D*S,A*B)==(1,0)
assert power(eps,2*L*D*S,r)==(1,0)
for m in (r,3,15552907,K):
    z=torus(m)[0]
    signs=(jac(z,m),jac(16*z**4-20*z*z+5,m))
    assert signs==((-1,-1) if m in (r,K) else (1,1))

def row(j):
    m=5*q
    x,y=mul(half(m),power(eps,L*D*S*j,m),m)
    a,b5=power((x,y),10,m)
    assert b5%5==0
    z=(x*x+10*y*y)*pow(31,-20,q)%q
    v=(16*z**4-20*z*z+5)%q
    f=F(a,b5//5)%q
    assert a%q==31**100*z*v%q
    assert f==a*G(a,b5//5)%q
    return (z,v,f),tuple(jac(i,q) for i in (z,v,f))

assert row(0)==((3462879826,859453986,1188898098),(1,1,1))
assert row(4)==((2822024673,79707072,3459656375),(1,1,-1))
assert row(10)==((975163300,2986739973,2281359990),(1,1,1))
old=Fraction(186*58963+6,4*(q-1))
g3=80*I-7
assert g3==1273
err=Fraction(2*g3*58963+14,8*(q-1))
lo,hi=Fraction(1,8)-err,Fraction(1,8)+err
assert lo>Fraction(119602,10**6) and hi<Fraction(130398,10**6)
assert lo/(Fraction(1,4)+old)>Fraction(4769,10000)
assert hi/(Fraction(1,4)-old)<Fraction(5233,10000)
print("PASS original cubic factor, joint square-class controls and density bounds")
