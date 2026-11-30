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

def norm(v): return sum(x*x for x in v)
def add(v,w): return tuple(x+y for x,y in zip(v,w))

def mod(x,m):
    x=Q(x)
    return x.numerator*pow(x.denominator,-1,m)%m

def native(p,eta):
    m=p**4
    d,e=[[(pow(b,C,m)-pow(b,C-L*j,m))%m for j in js]
         for b,L,js in ((3,U,(R-1,R)),(5,V,(R,R-1)))]
    D=2*(w[0]*z[1]-w[1]*z[0])
    W=norm(B)
    assert mod(D,p) and mod(W,p)
    f,g=-d[0]*W-norm(w),(d[1]-d[0])*W-norm(z)
    A=((f*z[1]-g*w[1])/D,(w[0]*g-z[0]*f)/D)
    J,M,N=map(norm,(A,add(A,w),add(A,z)))
    L=-J*J+2*d[0]*W*J+d[0]*(d[1]-d[0])*W*W
    assert all(mod(x,p) for x in (J,M,N,L))
    F=L*L/(4*W*J*M*N)
    assert all(mod(F+x,p) for x in d)
    a1,a2=(x/(F+x) for x in d)
    b1,b2=(x/F for x in e)
    zz=Q(pow(3,1-(C-U*R)//2,m)*eta,2)
    a=a1*zz**2
    assert mod(a+b1,p)
    t=(a2*zz**2+b2)/(a+b1)
    c=b2-t*b1
    assert mod(c,p)
    return F,zz,a,b1,t*(1-t)/c,(0,d[0]+e[0],d[1]+e[1])

def evaluate(data,v):
    F,zz,a,b,rho,ds=data
    v=Q(v)
    W,S=v-rho/v,v+rho/v
    delta=a*rho-1
    Delta=4*zz*zz*rho+delta*delta
    N=F*((1+zz*S/W)**2+((a+b)*W/4+delta/W)**2)
    return W,Delta,Delta/W+2*zz*S,[N+d for d in ds]

data=native(113,7)
assert mod(data[4],113**2)==11814
for v,ww,nn in ((5471,11187,0),(5584,11413,5650)):
    W,D,check,Ns=evaluate(data,v)
    assert mod(D,113**2)==6441 and mod(W,113**2)==ww
    assert [mod(113**2*x,113**2) for x in Ns]==[nn]*3
    assert (mod(check,113)==0)==(nn==0)

W,D,_,Ns=evaluate(native(23,1),2)
assert mod(W,23) and mod(D,23)==10
assert [mod(x,23) for x in Ns]==[11,7,6]
print("PASS: 113 lifts split; all three norms pass at 23")
