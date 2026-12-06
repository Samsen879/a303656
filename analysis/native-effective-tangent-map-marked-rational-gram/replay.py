from fractions import Fraction as Q
from math import prod

P = (103,127,131,151)
R = (prod(P)+1)//2
C,U,V = 20186395111860173428050,696150,156026934144900
r0 = 2349199168378848088
B = (Q(36583480988743621527728343103506158134432055850749773277896359978846115805661067748540736067,6),
     Q(23122898807311856197945900702290181598183493558190596499394551249552972676533085395907803329,2))
w = (49638263732345081873048739699875000082264244801514623155805228234296522015218813238998360612,
     42846490410616713182768619149478905302062494551910223215854730342255804992475581614522269140)
z = (52498533093778106765765544227648373909789473703246068113105717946370654496206978359702640775,
     2463009727900660324283915010027071907035613776490966491008755029841614080850919965050907919)

def norm(a): return sum(x*x for x in a)
def add(a,b): return tuple(x+y for x,y in zip(a,b))

def gaps(m):
    return [[(pow(b,C,m)-pow(b,C-L*j,m))%m for j in jj]
            for b,L,jj in ((3,U,(R-1,R)),(5,V,(R,R-1)))]

def val(x,p):
    assert x
    x=Q(x)
    def vm(y):
        e=0
        while y%p==0:
            y//=p
            e+=1
        return e
    return vm(x.numerator)-vm(x.denominator)

def mod(x,p,k):
    x=Q(x)
    m=p**k
    return x.numerator*pow(x.denominator,-1,m)%m

def root(c,p,e,s,k=30):
    u=mod(c/Q(p)**(2*e),p,k)
    assert (u-s*s)%(8 if p==2 else p)==0
    if p==2:
        xs=[a for a in range(8) if a*a%8==u%8 and a%4==s%4]
        for j in range(3,k):
            m=2**j
            xs=[a+b*m for a in xs for b in (0,1)
                if ((a+b*m)**2-u)%(2*m)==0]
        a=xs[0]
    else:
        a=s%p
        for j in range(1,k):
            m=p**j
            a+=m*((u-a*a)//m*pow(2*a,-1,p)%p)
    return a*Q(p)**e

D=2*(w[0]*z[1]-w[1]*z[0])
W=norm(B)
K=C-U*R
assert C>V*R and D and K%2==0 and 2**80>K+600
for p,k,f0,(i,j),(s1,s2),row in zip(
    (2,3)+P,(9,5,3,3,3,3),(128,198,0,127**2,0,0),
    ((3,2),(0,0))+((1,1),)*4,
    ((-1,-1),(1,-1),(10,51),(22,10),(38,53),(46,2)),
    ((3,2,7,3,-1,-1,4,-6,-3,-3),
     (3,0,3,3,-3,-3,0,-6,-3,-3))+((1,1,2,2,0,0,1,-1,-1,-1),)*4
):
    (d1,d2),(e1,e2)=gaps(p**45)
    f,g=-d1*W-norm(w),(d2-d1)*W-norm(z)
    A=((f*z[1]-g*w[1])/D,(w[0]*g-z[0]*f)/D)
    assert all(val(a,p)>=0 for a in A)
    J,M,N=map(norm,(A,add(A,w),add(A,z)))
    L=-J*J+2*d1*W*J+d1*(d2-d1)*W*W
    F=L*L/(4*W*J*M*N)
    assert val(W,p)>=-2 and 45+val(W,p)-val(D,p)>38
    assert [val(t,p) for t in (J,M,N,L)]==[0]*4
    assert all(t*t==1+d/F for t,d in zip(
        (1-2*d1*W*N/L,1-2*d2*W*J/L),(d1,d2)))
    a1,a2=d1/(F+d1),d2/(F+d2)
    b1,b2=e1/F,e2/F
    lm,r=(15,32) if p==2 else (-1,r0)
    assert mod(F*((1+lm)**2+r*r),p,k)==f0
    x=root(r*r+a1*lm*lm+b1,p,i,s1)-r
    y=root(r*r+a2*lm*lm+b2,p,j,s2)-r
    if p==3:
        assert d1==d2==0 and val(F,p)==2
        assert mod(F/9,p,1)==mod(r,p,1)==1
        A1,A2=0,-9/(4*F)
    else:
        sig=Q(pow(3,1-K//2,p**35),2)
        A1,A2=a1*sig**2,a2*sig**2
    den=A1*y-A2*x
    G=(b2*x-b1*y)/den
    seed=1 if p in (2,3) else -mod(1/sig,p,1)
    eta=root(G,p,0,seed)
    t=(A2*G+b2)/(A1*G+b1)
    c=b2-t*b1
    rho=t*(1-t)/c
    v=(1 if p==3 else 1+lm/(sig*eta))/x
    Z=(v-rho/v)/2
    assert [val(d,p) for d in
            (x,y,den,A1*G+b1,t,1-t,c,rho,v,Z)]==list(row)
    assert t==y/x
    if p==3:
        assert mod(x/27,3,1)==2 and mod(y,3,1)==mod(G,3,1)==1
    else:
        X=sig*eta*(v+rho/v)/2
        Y=(a1*X*X+b1*Z*Z-1)/2
        assert all(not d or val(d,p)>=12 for d in (X/Z-lm,Y/Z-r))
    if p in (2,3):
        h=8 if p==2 else 9
        assert (pow(3,C,h)+pow(5,C,h)+f0)%h==(2 if p==2 else 1)
    else:
        want={103:(85,40),127:(1,122),131:(15,70),151:(30,36)}[p]
        assert tuple((f0+d+e)%p**3 for d,e in ((d1,e1),(d2,e2))) == \
               tuple(p*p*u for u in want)

print("PASS: six native tangent-map lifts, original markings, scaled 3-adic check")
