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

D=2*(w[0]*z[1]-w[1]*z[0])
WB=norm(B)
assert C-V*R==U and C>2000
assert 4*((C-V-U)//3)>C+U*R+2000 and 32*10**610<3**2000
assert all(abs(c)<10**100 for c in B+w+z) and WB>1 and abs(D)>=1

def mod(x,m):
    x=Q(x)
    return x.numerator*pow(x.denominator,-1,m)%m

def val(x,p):
    x=Q(x)
    assert x
    def depth(n):
        j=0
        while n%p==0:
            n//=p
            j+=1
        return j
    return depth(x.numerator)-depth(x.denominator)

def native(p):
    m=p**12
    d,e=[[(pow(b,C,m)-pow(b,C-L*j,m))%m for j in js]
         for b,L,js in ((3,U,(R-1,R)),(5,V,(R,R-1)))]
    assert mod(D,p) and mod(WB,p)
    f,g=-d[0]*WB-norm(w),(d[1]-d[0])*WB-norm(z)
    A=((f*z[1]-g*w[1])/D,(w[0]*g-z[0]*f)/D)
    J,M,N=map(norm,(A,add(A,w),add(A,z)))
    L=-J*J+2*d[0]*WB*J+d[0]*(d[1]-d[0])*WB*WB
    assert all(mod(x,p) for x in (J,M,N,L))
    F=L*L/(4*WB*J*M*N)
    assert all(mod(F+x,p) for x in d)
    a1,a2=(x/(F+x) for x in d)
    b1,b2=(x/F for x in e)
    sigma=Q(pow(3,1-(C-U*R)//2,m),2)
    s1=1/(1-2*d[0]*WB*N/L)
    s2=1/(1-2*d[1]*WB*J/L)
    assert (s1*s1,s2*s2)==(1-a1,1-a2)
    return F,sigma,a1,a2,b1,b2,s1,s2,(0,d[0]+e[0],d[1]+e[1])

def read(data,x,v):
    F,_,a1,a2,b1,b2,s1,s2,ds=data
    x,v=Q(x),Q(v)
    k,l=a1*x*x+b1,a2*x*x+b2
    j=a1*b2-a2*b1
    rho=l*(k-l)/(j*x*x*k)
    W,S=v-rho/v,v+rho/v
    delta=a1*x*x*rho-1
    Delta=4*x*x*rho+delta*delta
    factors=[(1-e*s1)*l-(1-f*s2)*k
             for e in (1,-1) for f in (1,-1)]
    assert Delta==prod(factors)/(j*j*k*k)
    imag=k*W/4+delta/W
    N=F*((1+x*S/W)**2+imag**2)
    return l,rho,W,S,Delta,factors,imag,[N+d for d in ds]

p=23
data=native(p)
F,sigma,a1,a2,b1,b2,*_=data
j=a1*b2-a2*b1
R0=b2*(b1-b2)/(j*b1)
Ri=a2*(a1-a2)/(j*a1)
D0=4*R0+(a1*R0-1)**2
assert [mod(c,p) for c in
        (F,a1,a2,b1,b2,a1-a2,b1-b2,j,R0,Ri,D0)] == [
        10,16,20,16,6,19,10,6,15,3,3]
assert all(pow(mod(c,p),(p-1)//2,p)==p-1
           for c in (R0,-Ri,(b1-b2)/(a2-a1)))
assert [mod(n,p) for n in read(data,sigma,2)[-1]]==[11,7,6]
for x,v,h in ((23,Q(1,23),-2),(Q(1,23),1,-4)):
    assert [val(n,p) for n in read(data,x,v)[-1]]==[h]*3
for v,h in ((1,0),(23,-2),(529,0)):
    l,rho,*_,ns=read(data,304,v)
    assert val(l,p)==val(rho,p)==2
    assert [val(n,p) for n in ns]==[h]*3
print("p=23: both endpoint characters fail; L depths 0,1,2 give 0,-2,0")

p=113
data=native(p)
x=7*data[1]
s1=data[6]
for v,w0,n0 in ((5471,11187,0),(5584,11413,5650)):
    _,rho,W,S,Delta,fs,imag,ns=read(data,x,v)
    assert [mod(c,p*p) for c in fs]==[9322,9718,12748,375]
    assert [mod(c,p*p) for c in (rho,W,Delta)]==[11814,w0,6441]
    assert [mod(p*p*n,p*p) for n in ns]==[n0]*3
    i=mod((1-s1)*x*v,p)
    assert i==98
    i+=p*(((-1-i*i)//p)*pow(2*i,-1,p)%p)
    assert mod(W+x*S-i*W*imag,p)!=0
    assert (mod(W+x*S+i*W*imag,p*p)==0)==(n0==0)
print("p=113: only (+,-) contributes; the same orientation splits at depth 2")
