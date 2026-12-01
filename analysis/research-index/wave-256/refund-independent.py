from collections import Counter
from fractions import Fraction as F
from math import factorial,gcd,isqrt,prod

def iroot(n,k):
    lo,hi=0,1<<(1+(n.bit_length()-1)//k)
    while hi-lo>1:
        m=(lo+hi)//2
        if m**k<=n:lo=m
        else:hi=m
    return lo

def logs(x):
    v=(x-1)/(x+1)
    lo=2*sum(v**(2*j+1)/(2*j+1) for j in range(20))
    tail=2*abs(v)**41/(41*(1-v*v))
    return (lo,lo+tail) if v>=0 else (lo-tail,lo)

Z,K=21*2**69,2**64
C0=F(693147,10**6)*2**75
N0=F(27,50)*C0*C0
log2_lo,log2_hi=logs(F(2))
a,b=logs(F(21,16))
assert 50<73*log2_lo+a<73*log2_hi+b<51
a,b=logs(F(693147,10**6))
assert 51<75*log2_lo+a<75*log2_hi+b<53
assert 75*log2_hi+b<75*F(25,36)

rho_tail=F(14,50*iroot(Z**3,4))+F(2,Z)
pre=F(5050,9)/C0
missing=F(101,100)*rho_tail+pre*(1+2*75*F(25,36))+1/C0+3*2**68/N0
assert missing<F(9866,10**21) and 9*missing/(1-missing)<F(9,10**17)
p=Z+1367
assert F(9,p*p*(p-1))<F(4725,10**69)
# A multi-hole native target calculation. Every fixed residue in the
# missing set produces the same centered Gaussian value, including repeats.
p=11
labels=(1,1,3,8)
holes=set(range(p))-set(labels)
m=len(holes)
norms=Counter((x*x+y*y)%p for x in range(p) for y in range(p))
Fv=[F(sum(norms[(u-s)%p] for s in labels),p*len(labels))-1 for u in range(p)]
z=[int(u in holes)-F(m,p) for u in range(p)]
assert sum(Fv)==0 and all(Fv[u]==F(1,p) for u in holes)
dot=lambda u,v:sum(a*b for a,b in zip(u,v))/p
assert dot(Fv,z)**2/dot(z,z)==F(m,p*p*(p-m))

lam,th,B=F(1000001,1000000),F(51,50),F(41,125)
assert logs(F(4,3))[1]+F(2,51)<B
v=F(4,5)
shell_int=3*v-F(3,10)*v**5+v**9/9+B/v**3
assert shell_int<F(2958,1000)
def pow34(f):
    r=10**6
    return F(iroot(r**4*f.numerator**3//f.denominator**3,4)+1,r)
D=lam*th*shell_int*(F(28,9)*pow34(F(5,14))+F(16,7)*pow34(F(53,98)))
P=lam*th*B/50
small_primes=(3,5,7,11,13,17,19,23,29,31,37,41,43)
perlog=F(4,3)*F(891,500)*(1+F(1,5000))*prod(1-F(1,p*p) for p in small_primes)
assert perlog*51<99
shell=perlog*(F(101,100)*(D/iroot(Z**3,4)+F(51*85,84*Z))
                 +51*(pre*P+F(1,Z)))
assert shell/(1-P)<F(461,10**18)
eps=F(1,2**300)
qlog=F(104,69)*Z
assert qlog<2**74-10*K
assert 44-8*K<-300 and qlog+3*K-2**75<-300
assert F(461,10**18)+2*F(22,10**9)*eps+eps**2<(1-eps)*F(462,10**18)

W,A=iroot(Z,2),23_000_000
assert A**3<Z<70**12
assert 31**4<19**4*2**3 and 31**4<11**4*4**3
assert (F(40000,39999)*th*F(22,7)*F(99,70)*F(8,3)*
        (pow34(F(55,49))+pow34(F(81,49))))<31
sieve=bytearray(b'\x01')*40001
sieve[:2]=b'\x00\x00'
for p in range(2,isqrt(40000)+1):
    if sieve[p]:
        sieve[p*p::p]=bytes((40000-p*p)//p+1)
tested=[p for p in range(7,40001) if sieve[p]]
assert len(tested)==4200
assert all(pow(3,p-1,p*p)!=1 or pow(5,p-1,p*p)!=1 for p in tested)
bad=(F(19,25*iroot(Z**7,8))+F(2,Z)+F(19,16*A*A*iroot(A**3,4))
     +F(2,A**3)+(F(22,5)*70+36)/Z)
deep=F(6,Z)+F(101,100)*(bad+F(53,Z)+F(1,W*W))+2*pre*(F(W,Z)+F(1,W))
Dmax=F(W+6,Z)+F(1,W)
fac=1/(1-P-Dmax)
assert fac<F(101,100)
# Recombine the layer sectors at the unsummed absolute-kernel numerator.
old=(F(461,10**18)*(1-P)+99*deep)*fac
Y=4*Z//3
power=iroot(Y**5,6)
middle_point=F(7344,10000)
assert th*(log2_hi+F(1,50))<middle_point
mid=(th*F(6,5)+F(1,25))/(50*power)+F(5,Y)+F(100,9)*middle_point/C0
assert mid<F(8334,10**24)
middle=99*fac*F(3,2)*mid
assert middle<F(125,10**20) and old+middle<F(4699,10**19)
assert F(101,100)*(1+F(3,4)+F(3,4)**2/(2*(1-F(1,4))))<F(9,4)

Y=Z*Z
def mul_poly(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return out
R=[F(53,50),F(1,50)]
r2=mul_poly(R,R)
euler_fee=sum(factorial(i)*x for i,x in enumerate(mul_poly(r2,[F(7,100),F(1,50)])))
assert 2*th*sum(factorial(i)*x for i,x in enumerate(r2))/99<F(1,40)
far=99*F(9,4)*(2*th*(F(1,iroot(Y**3,4))+F(3,Y))+2*th/Y+
              F(100,9)*th*th*euler_fee/C0+F(1,40)/C0+6*K/N0)
assert far<F(107,10**22)
assert F(4699,10**19)+far+2*F(22,10**9)*eps+eps**2<(1-eps)*F(47,10**17)
print('Independent missing, shell, retained, middle, far and physical comparisons pass')
print('4200 primes checked below 40000 for the simultaneous depth-two test')

# All-depth prefix controls. Cycle error uses counting norms; nonunit
# prefixes are tested solely via the other, unit base for the collision.
def cycle(a,m):
    seen={}
    x=1
    while x not in seen:
        seen[x]=len(seen)
        x=x*a%m
    return tuple(seen)[seen[x]:]
def average(xs):
    return {x:F(k,len(xs)) for x,k in Counter(xs).items()}
def l2(X,Y):
    return sum((X.get(x,0)-Y.get(x,0))**2 for x in X.keys()|Y.keys())
for p,j in ((p,j) for p in (2,3,5,7,13) for j in (1,2,3,4)):
    m=p**j
    L3,L5=15,11
    vals=[[pow(a,e,m) for e in range(u)] for a,u in ((3,L3),(5,L5))]
    if p not in (3,5):
        for a,L,v in zip((3,5),(L3,L5),vals):
            c=cycle(a,m)
            r=L%len(c)
            assert l2(average(v),average(c))==F(r,L*L)*(1-F(r,len(c)))
    else:
        kk,L=(len(cycle(5,m)),L5) if p==3 else (len(cycle(3,m)),L3)
        d=average([(x+y)%m for x in vals[0] for y in vals[1]])
        assert sum(v*v for v in d.values())<=F(1,kk)+F(1,L)
assert l2(average([1,3,9,27]),{0:F(1)})==F(5,4)
print('Depth controls pass, including the nonunit preperiod norm counterexample 5/4')
