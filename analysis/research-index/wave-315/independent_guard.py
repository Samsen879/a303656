"""Independent directed log, reservoir and literal endpoint guards."""
from fractions import Fraction as F
from math import gcd, isqrt, prod

def ln(x):
    x=F(x)
    e=x.numerator.bit_length()-x.denominator.bit_length()
    if x<F(2)**e: e-=1
    assert e>=0
    def box(v):
        z=(v-1)/(v+1)
        assert 0<=z<=F(1,3)
        a=2*sum(z**k/k for k in range(1,145,2))
        return a,a+2*z**145/(145*(1-z*z))
    lo,hi=box(x/F(2)**e)
    l,h=box(F(2))
    return lo+e*l,hi+e*h

def prime(n):
    return n>1 and all(n%k for k in range(2,isqrt(n)+1))

def floor(x):
    return x.numerator//x.denominator

old=[p for p in range(7,35802,4) if prime(p)]
mark=[p for p in range(5,1201,4) if prime(p)]
assert len(old)==1913 and len(mark)==95
B0=6*prod(old)*prod(mark)
assert B0.bit_length()==26619
E0=F(7453457874,10**9)
assert 3*prod(F(p,p-1) for p in old)>E0
A=F(891,500)/E0
L,Z=604,26761*2**43
H3,H5=3500**2,1800**2
l2,u2=ln(2)
l3,u3=ln(3)
B=26619*u2
assert F(693147,10**6)<l2
assert l3-u2/H3>F(2197,2000)
def eta(n):
    v=u3+(1+B/n)/H3
    Q=10**30
    lo=floor(Q*v)
    return ln(F(lo,Q))[0],ln(F(lo+1,Q))[1]

previous=F(1,10)
for n in (1,2,256,257,512,513):
    lo,hi=eta(n)
    assert 0<lo<=hi<previous
    previous=lo
    correction=F(251,100)/(E0*ln(F(2197*H3*n,2000))[0])
    assert correction>0 and A*hi+correction>0
print("marked/adjoined",len(mark),B0.bit_length(),"directed eta upper ticks at 1,256,257,512,513",
      *(floor(10**12*eta(n)[1])+1 for n in (1,256,257,512,513)))

zm=26760*2**43
z,zu=ln(Z)
assert ln(zm)[1]<40<z<zu<60*l2
# The two BMOR modulo-4 classes give a uniform < 1/(420 log Z) loss.
assert F(1,420*40)<F(1,10000)
bad=F(9999,10000)*zm-603*2**49*u2
assert bad>64985604126676
C=F(693147,10**6)*L*2**50
c=F(99,100)*C
K=F(167,500)*H3**2+F(49,100)*H5**2
slack=C/2-F(1001,1000)*Z-K-230*u2
old_excess=F(1001,1000)*zm+F(167,500)*10**16-C/2
assert slack>2168792254022 and old_excess>3273761619630588
assert c>=2**55 and c>2*zu+140 and c*c>9*Z
assert F(621,1000)*c>Z and K/((Z-1)*z)<F(1,100)
assert F(L*2**50,2**13)>4*60011+400
ll=50*l2
err=(F(3,2)/ll**2+F(1,2)/z**2+1/ll-1/zu)/840
assert err<F(4,10**5) and ln(F(6,5))[1]/2+err+K/(Z*z)<F(47,500)
for base,a,d in ((3,F(91,100),3),(5,F(621,1000),1)):
    assert (a*c+d+1)*ln(base)[1]+ln(4)[1]<c
tags=tuple((r**32).bit_length()-1 for r in ((Z-1)//2,H3,H5))
assert tags==(1814,753,692)
assert all(a<=b for a,b in zip(tags,(1887,960,904)))
for p,e,bases in ((5,24,(3,)),(17,14,(3,5))):
    assert p**e<=Z<p**(e+1) and (p-1)*p**e>max(H3,H5)
    for base in bases:
        assert next(k for k in range(1,p) if pow(base,k,p)==1)==p-1
        assert pow(base,p-1,p*p)!=1
assert F(761,100)*zu<(19*F(99,100)-F(1,10**12))**2
assert 2*F(27,100)*F(7,6)*19/F(13,100)-1<128
t=F(41600,45074619)
assert 10*(1+F(1,10**18))*F(1,2**220)*(1/t**2+128/t)<F(1,10**18)
assert 2*128**2*F(1,2**357)+F(2,2**256)<F(1,10**18)
for X in map(F,("101","401/4","403/4","1000003/8","1189/8","10401/2")):
    NX=(2*X).__floor__()-X.__floor__()
    assert abs(NX-X)<=F(1,2)
    assert all((2*X-s).__floor__()-(X-s).__floor__()==NX for s in (28,28,11,29,42))
print("603 architecture excess floor",floor(bad))
print("604 directed lattice slack floor",floor(slack),"old sufficient guard excess floor",floor(old_excess))
print("604 reservoir tags",tags,"retained depths",(24,14),"exact original shifted floors")
