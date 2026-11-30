from fractions import Fraction as Q
from math import prod

R=(prod((103,127,131,151))+1)//2
C,U,V=20186395111860173428050,696150,156026934144900
B=(Q(36583480988743621527728343103506158134432055850749773277896359978846115805661067748540736067,6),
   Q(23122898807311856197945900702290181598183493558190596499394551249552972676533085395907803329,2))
w=(49638263732345081873048739699875000082264244801514623155805228234296522015218813238998360612,
   42846490410616713182768619149478905302062494551910223215854730342255804992475581614522269140)
z1=(52498533093778106765765544227648373909789473703246068113105717946370654496206978359702640775,
    2463009727900660324283915010027071907035613776490966491008755029841614080850919965050907919)

def mod(x,m):
    x=Q(x)
    return x.numerator*pow(x.denominator,-1,m)%m

def norm(a): return sum(x*x for x in a)
def add(a,b): return tuple(x+y for x,y in zip(a,b))

def native(p):
    m=p**12
    d,e=[[(pow(b,C,m)-pow(b,C-L*j,m))%m for j in js]
         for b,L,js in ((3,U,(R-1,R)),(5,V,(R,R-1)))]
    wb=norm(B)
    det=2*(w[0]*z1[1]-w[1]*z1[0])
    assert mod(wb,p) and mod(det,p)
    f,g=-d[0]*wb-norm(w),(d[1]-d[0])*wb-norm(z1)
    A=((f*z1[1]-g*w[1])/det,(w[0]*g-z1[0]*f)/det)
    J,M,N=map(norm,(A,add(A,w),add(A,z1)))
    L=-J*J+2*d[0]*wb*J+d[0]*(d[1]-d[0])*wb**2
    assert all(mod(x,p) for x in (J,M,N,L))
    F=L*L/(4*wb*J*M*N)
    assert all(mod(F+x,p) for x in d)
    a1,a2=(x/(F+x) for x in d)
    b1,b2=(x/F for x in e)
    s1=1/(1-2*d[0]*wb*N/L)
    s2=1/(1-2*d[1]*wb*J/L)
    assert (s1*s1,s2*s2)==(1-a1,1-a2)
    sig=Q(pow(3,1-(C-U*R)//2,m),2)
    return F,sig,a1,a2,b1,b2,s1,s2,(0,d[0]+e[0],d[1]+e[1])

def axes(data):
    _,_,a1,a2,b1,b2,*_=data
    j=a1*b2-a2*b1
    return b2*(b1-b2)/(j*b1),a2*(a1-a2)/(j*a1)

p=127
data=native(p)
_,_,a1,a2,b1,b2,*_=data
r,h=axes(data)
assert [mod(p*p*y,p) for y in (r,h)]==[83,44]
assert pow(83,63,p)==126
assert [mod(y,p) for y in
        (-b1/a1,-b2/a2,-(b1-b2)/(a1-a2))]==[1,1,1]

p=173
_,_,a1,a2,b1,b2,s1,s2,_=native(p)
ratios=[mod(((1-e*s1)*b2-(1-f*s2)*b1)/
            ((1-e*s1)*a2-(1-f*s2)*a1),p)
        for e in (1,-1) for f in (1,-1)]
assert ratios==[8,86,147,97]
assert pow(-1,86,p)==1 and all(pow(a,86,p)==172 for a in ratios)

shift=3979
data=native(113)
r,h=axes(data)
assert mod(shift*shift+h,113)==48
assert mod((shift*shift+h+r)**2-4*shift*shift*r,113)==54
assert pow(54,56,113)==112

def norms(data,x,v):
    F,_,a1,a2,b1,b2,_,_,ds=data
    v=Q(v)
    k,l=a1*x*x+b1,a2*x*x+b2
    rho=l*(k-l)/((a1*b2-a2*b1)*x*x*k)
    W,S=v-rho/v,v+rho/v
    N=F*((1+x*S/W)**2+(k*W/4+(a1*x*x*rho-1)/W)**2)
    return W,[N+d for d in ds]

_,ns=norms(data,7*data[1],5471)
assert [mod(113**2*n,113**2) for n in ns]==[0,0,0]
for p,c,expected in ((23,6,[19,15,14]),(173,38,[152,150,92])):
    data=native(p)
    r,h=axes(data)
    W,ns=norms(data,-c*r/(shift*shift+h),1)
    assert mod(W,p) and [mod(n,p) for n in ns]==expected

# First noncollapsed class: Z=127*z=1, c=6 modulo 127.
for e,T,d in ((1,52,49),(-1,42,124)):
    c,p,r,Z=6,127,83,1
    assert (r*(c-e)**2+c*e*Z*Z)%p==d and pow(d,63,p)==1
    assert ((c-e)*T*T+2*e*Z*T-c*r-e*(Z*Z-r))%p==0
    assert (2*(c-e)*T+2*e*Z)%p

print("PASS: uniform 127 obstruction, four M fields, nonsplit deck, marked controls")
