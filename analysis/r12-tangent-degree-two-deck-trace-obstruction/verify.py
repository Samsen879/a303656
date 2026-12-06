from fractions import Fraction as Q
from math import prod

R = (prod((103,127,131,151))+1)//2
C,U,V = 20186395111860173428050,696150,156026934144900
B = (Q(36583480988743621527728343103506158134432055850749773277896359978846115805661067748540736067,6),
     Q(23122898807311856197945900702290181598183493558190596499394551249552972676533085395907803329,2))
w = (49638263732345081873048739699875000082264244801514623155805228234296522015218813238998360612,
     42846490410616713182768619149478905302062494551910223215854730342255804992475581614522269140)
z = (52498533093778106765765544227648373909789473703246068113105717946370654496206978359702640775,
     2463009727900660324283915010027071907035613776490966491008755029841614080850919965050907919)

def mod(x,p):
    x=Q(x)
    return x.numerator*pow(x.denominator,-1,p)%p

def norm(a):
    return sum(x*x for x in a)

def native(p):
    m=p**5
    d,e=[[(pow(b,C,m)-pow(b,C-L*j,m))%m for j in js]
         for b,L,js in ((3,U,(R-1,R)),(5,V,(R,R-1)))]
    wb=norm(B)
    det=2*(w[0]*z[1]-w[1]*z[0])
    assert mod(wb,p) and mod(det,p)
    f,g=-d[0]*wb-norm(w),(d[1]-d[0])*wb-norm(z)
    A=((f*z[1]-g*w[1])/det,(w[0]*g-z[0]*f)/det)
    J=norm(A)
    M=norm(tuple(x+y for x,y in zip(A,w)))
    N=norm(tuple(x+y for x,y in zip(A,z)))
    L=-J*J+2*d[0]*wb*J+d[0]*(d[1]-d[0])*wb**2
    assert all(mod(x,p) for x in (J,M,N,L))
    F=L*L/(4*wb*J*M*N)
    assert all(mod(F+x,p) for x in d)
    a1,a2=(x/(F+x) for x in d)
    b1,b2=(x/F for x in e)
    s1=1/(1-2*d[0]*wb*N/L)
    s2=1/(1-2*d[1]*wb*J/L)
    assert (s1*s1,s2*s2)==(1-a1,1-a2)
    return a1,a2,b1,b2,s1,s2

p=23
a1,a2,b1,b2,_,_=native(p)
J=a1*b2-a2*b1
r=b2*(b1-b2)/(J*b1)
h=a2*(a1-a2)/(J*a1)
assert [mod(x,p) for x in
        (r,h,4*r+(a1*r-1)**2,(b1-b2)/(a2-a1))]==[15,3,3,14]
assert pow(14,11,p)==22

p=173
a1,a2,b1,b2,s1,s2=native(p)
ratios=[mod(((1-e*s1)*b2-(1-f*s2)*b1)/
            ((1-e*s1)*a2-(1-f*s2)*a1),p)
        for e in (1,-1) for f in (1,-1)]
assert ratios==[8,86,147,97]
assert pow(-1,86,p)==1 and all(pow(a,86,p)==172 for a in ratios)

# Synthetic split conic over Q(sqrt(-2)).
assert 7**2-2*4**2==Q(-1,5)*5**2-11*(-2)
for t in range(-4,5):
    x=Q(5*t*t+1,t*t+11)
    y=(5-x)*t
    assert y*y==-11*x*x+56*x-5
    assert (5*t*t+1)**2+2*(t*t+11)**2==27*(t*t-2*t+3)*(t*t+2*t+3)

# Exceptional split K, and exceptional split L or D.
for M in range(0,17,4):
    for pole in (True,False):
        omega=(1 if pole else 2)-M//2
        rho_order=-1 if pole else 1
        siblings=(0,-1) if pole else (0,1)
        for mu in (omega,rho_order-omega):
            if min(mu,rho_order-mu)==omega:
                assert 2*max(abs(mu-j) for j in siblings)+4 < 4+M

print("PASS: native field gates, split conic control, exceptional trace bounds")
