from fractions import Fraction as Q
from math import prod

R=(prod((103,127,131,151))+1)//2
C,U,V=20186395111860173428050,696150,156026934144900
B=(Q(36583480988743621527728343103506158134432055850749773277896359978846115805661067748540736067,6),
   Q(23122898807311856197945900702290181598183493558190596499394551249552972676533085395907803329,2))
w=(49638263732345081873048739699875000082264244801514623155805228234296522015218813238998360612,
   42846490410616713182768619149478905302062494551910223215854730342255804992475581614522269140)
z=(52498533093778106765765544227648373909789473703246068113105717946370654496206978359702640775,
   2463009727900660324283915010027071907035613776490966491008755029841614080850919965050907919)

def mod(x,m):
    x=Q(x)
    return x.numerator*pow(x.denominator,-1,m)%m

def norm(a): return sum(x*x for x in a)
def add(a,b): return tuple(x+y for x,y in zip(a,b))

def native(p):
    m=p**5
    d,e=[[(pow(b,C,m)-pow(b,C-L*j,m))%m for j in js]
         for b,L,js in ((3,U,(R-1,R)),(5,V,(R,R-1)))]
    wb=norm(B)
    det=2*(w[0]*z[1]-w[1]*z[0])
    assert mod(wb,p) and mod(det,p)
    f,g=-d[0]*wb-norm(w),(d[1]-d[0])*wb-norm(z)
    A=((f*z[1]-g*w[1])/det,(w[0]*g-z[0]*f)/det)
    J,M,N=map(norm,(A,add(A,w),add(A,z)))
    L=-J*J+2*d[0]*wb*J+d[0]*(d[1]-d[0])*wb*wb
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
    return b2*(b1-b2)/(j*b1), a2*(a1-a2)/(j*a1)

def at_zero(data,c,v):
    F,_,a1,a2,b1,b2,_,_,ds=data
    r,h=axes(data)
    x,v=-c*r/h,Q(v)
    k,l=a1*x*x+b1,a2*x*x+b2
    rho=l*(k-l)/((a1*b2-a2*b1)*x*x*k)
    W,S=v-rho/v,v+rho/v
    N=F*((1+x*S/W)**2+(k*W/4+(a1*x*x*rho-1)/W)**2)
    return W,[N+d for d in ds]

covered=set()
for p,c,cert,control in (
    (23,6,{0:(22,19),2:(7,7)},[19,15,14]),
    (173,38,{1:(120,156),3:(80,99),4:(170,168),
             5:(171,63),6:(26,115)},[152,150,92]),
):
    data=native(p)
    _,_,a1,a2,b1,b2,s1,s2,_=data
    r,h=axes(data)
    pairs=[(a1,b1),(a2,b2),(a1-a2,b1-b2)]
    pairs += [((1-e*s1)*a2-(1-f*s2)*a1,
               (1-e*s1)*b2-(1-f*s2)*b1)
              for e in (1,-1) for f in (1,-1)]
    for i,expected in cert.items():
        a,b=pairs[i]
        lead=a*c*c+b
        assert mod(lead,p)
        disc=-4*a*b*c*c*(r+h)**2/lead**2
        constant=(a*c*c*r*r+b*h*h)/lead
        got=tuple(mod(x,p) for x in (disc,constant))
        assert got==expected
        assert all(pow(x,(p-1)//2,p)==p-1 for x in got)
        covered.add(i)
    W,ns=at_zero(data,c,1)
    assert mod(W,p) and [mod(n,p) for n in ns]==control

assert covered==set(range(7))
data=native(23)
r,h=axes(data)
assert [mod(x,23) for x in (r,h,4*r+(data[2]*r-1)**2)]==[15,3,3]
assert mod(r+h,23)==18
assert all(pow(mod(x,23),11,23)==22 for x in (r,-h))

data=native(113)
r,h=axes(data)
_,ns=at_zero(data,-7*data[1]*h/r,5471)
assert [mod(113**2*n,113**2) for n in ns]==[0,0,0]
print("PASS: seven irreducible quartics, both axes, three native controls")
