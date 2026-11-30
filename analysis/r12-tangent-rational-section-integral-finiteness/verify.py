from fractions import Fraction as Q
from math import prod, gcd, isqrt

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

def norm(x): return sum(t*t for t in x)
def add(x,y): return tuple(a+b for a,b in zip(x,y))

def coefficients(p):
    m=p**5
    d,e=[[(pow(b,C,m)-pow(b,C-L*j,m))%m for j in js]
         for b,L,js in ((3,U,(R-1,R)),(5,V,(R,R-1)))]
    WB=norm(B)
    det=2*(w[0]*z[1]-w[1]*z[0])
    assert mod(WB,p) and mod(det,p)
    f,g=-d[0]*WB-norm(w),(d[1]-d[0])*WB-norm(z)
    A=((f*z[1]-g*w[1])/det,(w[0]*g-z[0]*f)/det)
    J,M,N=map(norm,(A,add(A,w),add(A,z)))
    L=-J*J+2*d[0]*WB*J+d[0]*(d[1]-d[0])*WB*WB
    assert all(mod(t,p) for t in (J,M,N,L))
    F=L*L/(4*WB*J*M*N)
    assert all(mod(F+t,p) for t in d)
    a1,a2=(t/(F+t) for t in d)
    b1,b2=(t/F for t in e)
    sig=Q(pow(3,1-(C-U*R)//2,m),2)
    return F,sig,a1,a2,b1,b2,(0,d[0]+e[0],d[1]+e[1])

def evaluate(data,eta,v):
    F,sig,a1,a2,b1,b2,ds=data
    x,v=sig*eta,Q(v)
    k,l=a1*x*x+b1,a2*x*x+b2
    j=a1*b2-a2*b1
    rho=l*(k-l)/(j*x*x*k)
    W,S=v-rho/v,v+rho/v
    N=F*((1+x*S/W)**2+(k*W/4+(a1*x*x*rho-1)/W)**2)
    return x,W,[N+d for d in ds]

data=coefficients(23)
_,_,a1,a2,b1,b2,_=data
j=a1*b2-a2*b1
R0=b2*(b1-b2)/(j*b1)
Ri=a2*(a1-a2)/(j*a1)
assert [mod(x,23) for x in
        (R0,Ri,4*R0+(a1*R0-1)**2,3*R0+Ri)]==[15,3,3,2]
assert pow(mod((b1-b2)/(a2-a1),23),11,23)==22
x,W,N=evaluate(data,1,2)
assert mod(x,23) and mod(W,23)
assert [mod(n,23) for n in N]==[11,7,6]
for v,answer in ((5471,0),(5584,5650)):
    _,W,ns=evaluate(coefficients(113),7,v)
    assert mod(W,113)==0 and mod(W,113**2)!=0
    assert [mod(113**2*n,113**2) for n in ns]==[answer]*3
print("native: unit at 23; 113 accepts 5471 and rejects 5584")

def divisors(n):
    out=set()
    for d in range(1,isqrt(n)+1):
        if n%d==0:
            out.update((d,n//d))
    return sorted(out)

def graph_candidates(p0,pinf,evaluate,allowed=lambda x: True):
    result={}
    for a in divisors(abs(p0)):
        for b in divisors(abs(pinf)):
            if gcd(a,b)!=1:
                continue
            for x in (Q(a,b),Q(-a,b)):
                if allowed(x):
                    n=evaluate(x)
                    if n is not None and n.denominator==1:
                        result[x]=int(n)
    return result

def toy(x):
    # F=14400, a1=1/2, a2=2/3, b1=2, b2=1, v=x.
    A=15*x**6+56*x**4+18*x*x+36
    B=15*x**6+64*x**4-18*x*x-36
    C=2*x**4-24*x*x-78
    if not x*A or x*x==6:
        return None
    # Numerator constant and leading coefficients are 36**4 and 15**4.
    return ((120*x**3*(A+x*B))**2+(A*A+120*x**6*C)**2)/(x**6*A*A)

assert graph_candidates(36**4,15**4,toy)=={Q(-1):10057,Q(1):21577}
print("toy: complete integer-output list has x=-1,+1")
