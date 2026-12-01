"""Independent exact threshold, allocation, and shared-target checks."""
from fractions import Fraction as Q
from itertools import product
from math import gcd, isqrt, prod

alphaE = Q(291803558458345998,10**24)
beta = Q(271012667259755671613,10**24)/(1-alphaE)
A = 1/(1-alphaE)
u = Q(7,4)
K = Q(5599846886281208898725427468173385767431556053,
      5417061162504744415522843213079608981933593750)
a_max = K*(1+Q(926977884,10**12))
theta = (u-1)/(u*a_max-1)
m_min = Q(1095,1575)/Q(2268000,3220063)
r = beta/(A*m_min)
lam = Q(23,4)
d = (lam-1)*r
lhs = ((lam-1)**2/(4*lam))**2
rhs = (u-d)/(u+r)*((theta-d)/(theta+r))**2
assert 0<d<theta<u and lhs<rhs
print("Hermite gap bounds",(lhs*10**9).__ceil__(),(rhs*10**9).__floor__())
# Build the Hermite interpolation polynomial for x/(x+r), then
# divide by x. Its reciprocal coefficient is the interpolant at zero.
def f(x):
    return x/(x+r)
slope=r/(theta+r)**2
quad=(f(u)-f(theta)-slope*(u-theta))/(u-theta)**2
def interp(x):
    return f(theta)+slope*(x-theta)+quad*(x-theta)**2
assert interp(Q(0))==theta**2*u/((theta+r)**2*(u+r))>0
for x in (d/5,d/2,d,theta,u):
    assert interp(x)/x-1/(x+r)==r*(u-x)*(x-theta)**2/((u+r)*(r+theta)**2*x*(x+r))
for s,z in ((Q(1,10**5),lam*beta),(Q(1),beta/2)):
    b=A*s+beta
    w=max(b,z)
    assert 1-2*s/w+s*b/(w*w)==1-s/b+(s/b)*max(0,1-b/z)**2
# The published support inference counterexample and arbitrary small means.
for e in (Q(1,2),Q(1,101),Q(1,10**12)):
    p=e/100
    h=(1-p*e)/(1-p)
    assert p*e+(1-p)*h==1 and p/e+(1-p)/h<Q(101,100)<K and h<u

t=Q(5,2**20)
Csp=Q(23,2)
assert Q(225,8)*t*Csp<lam*beta
grid=10**18
joint=-(-155939673538953189365634//695533608)
for s,coeff,cost,head,ticks,cap in [
    (135,16,205,joint,801478393,224202294756853),
    (138,24,139,224201827084073,398573362,224202225657437)]:
    Z=21*2**(s-6)
    C=Q(2**(s+1),3)
    L=Q(69*(s-2),100)
    Lhi=max(128,Q(25*(s-1),36))
    assert Z>3**80 and Q(51,50)*Lhi<=Csp**2
    zroot=isqrt(Z)
    pack=(Q(23,20)+6/L)/zroot+(1/L+Q(5*3**40,4))/Z
    R=(coeff*pack+Q(3936,25*Z))/Q(157,50)**2
    R+=(cost*(1+Q(25*s,18))+512)/C
    phi=Q(135,8)*Lhi/C
    assert phi<Q(1,16)
    assert Q(104,69)*Z+230<2**(s-1)
    assert 2**(s-5)>320+10*2**33
    eps=Q(1,2**220)
    scale=1+Q(1,grid)
    nonsqrt=scale*((R+phi+3*eps)/t**2+6*eps/t)
    radicand=Q(225,10**6)*phi*(2*scale/t)**2
    def passes(k):
        remainder=Q(k,grid)-nonsqrt
        return remainder>0 and remainder*remainder>radicand
    assert passes(ticks) and not passes(ticks-1)
    assert head+ticks+2==cap
    print("onset",s,ticks,cap,224202369437801-cap)
assert 224202233306763<224202294756853
assert 224202218309970<224202225657437

# Enumerate the old determinant interval instead of using the ideal descent.
Z=22
C=50*Z*Z+9
W=100*Z**4+36*Z**2+5
def norm(a,b):
    return a*a-11*b*b
certs={}
for D in range(C//11+1,C//2+1):
    H=11*D-C
    j=isqrt(D*H-1)
    if D%5!=2 or j%5 or j*j!=D*H-1:
        continue
    for j in (-j,j):
        a,b=(22*D-C)//5,2*j//5
        m=gcd(a,b)
        n=W//(m*m)
        assert m==3 and gcd(b//m,n)==1
        root=(a//m)*pow(b//m,-1,n)%n
        assert root**2%n==11 and norm(a,b)==W and a*a<100*W
        certs[D,j]=root
assert set(certs)=={(2522,-2985),(2522,2985),(5777,-15075),(5777,15075)}
assert len(set(certs.values()))==4
print("all four balanced certificates from direct determinant enumeration",sorted(certs.items()))

# Independent complement-set implementation of the actual target adversary.
p=(379,271,1567,163,811)
L=2940465204810
grid=set(product(range(9),repeat=2))
def shift(k,m):
    x,y=k
    return (pow(3,10+L*x,m)+pow(5,8+L*y,m))%m
rows=[]
for q in p:
    image={k:shift(k,q) for k in grid}
    rows.append({r:frozenset(k for k in grid if image[k]!=r) for r in set(image.values())})
minimum=81
for a,b,c,d in product(*(r.items() for r in rows[:4])):
    keep=a[1]&b[1]&c[1]&d[1]
    smallest=min(len(keep&v) for v in rows[4].values())
    minimum=min(minimum,smallest)
assert minimum==22
worst=(180,188,1422,66,328)
assert len(set.intersection(grid,*(set(row[r]) for row,r in zip(rows,worst))))==22
M=695533608
q0,q1=p[0]**2,p[1]**2
mod=M*q0*q1
bad=sum(a*(mod//q)*pow(mod//q,-1,q) for a,q in
        ((644012603,M),(shift((0,0),q0)+p[0],q0),(shift((0,0),q1)+p[1],q1)))%mod
for k in range(9):
    assert (bad-shift((0,k),q0))%q0==p[0]
    assert (bad-shift((k,0),q1))%q1==p[1]
print("physical minimum, distinct vectors inspected, joint CRT representative",
      minimum,prod(map(len,rows)),bad,mod)

# Read only the pinned constants and use a Lucas recurrence, then check
# the carry at every k modulo 1439 without invoking the published code.
from ast import Assign, literal_eval, parse
from pathlib import Path
constants={}
for node in parse(Path("sources/1911/h91_crossphase.py").read_text()).body:
    if isinstance(node,Assign) and len(node.targets)==1:
        key=getattr(node.targets[0],"id",None)
        if key in ("E","S","BASE"):
            constants[key]=literal_eval(node.value)
E,S=constants["E"],constants["S"]
a0,b0=constants["BASE"]
def pell(n,m):
    x,y,z=1,a0%m,0
    for bit in format(n,"b"):
        xx=2*x*x-1
        xy=2*x*y-a0
        yy=2*y*y-1
        zz=2*x*z
        x,y,z=(v%m for v in ((xx,xy,zz) if bit=="0" else
                            (xy,yy,b0*xx+a0*zz)))
    assert (x*x-250*z*z)%m==1
    return x,z
for p,e in ((2,7),(3,3),(7,2),(23,2),(11,1)):
    assert pell(E,p**e)==pell(S,p**e)==(1,0)
    if p in (3,7,23):
        assert pow(5,(p-1)//2,p)==p-1
assert 2**6*3**3*7**2*23**2==44791488
p=1439
step=pell(719*p*S,p**3)
assert step==(1,826*p*p) and pow(11,(p-1)//2,p)==p-1
x,z=pell(E+1010400*S,p**3)
higher=[]
for k in range(p):
    Z=z+k*x*step[1]
    W=(100*Z**4+36*Z**2+5)%p**3
    assert W==((757+516*k)%p)*p*p
    if not W:
        higher.append(k)
assert higher==[230]
p=4259
_,z=pell(E,p*p)
assert (2*(5*(100*z**4+36*z*z+5)-25)+73)%(p*p)==4017*p
print("frozen denominator, e73 and exceptional 1439 carry",higher)
