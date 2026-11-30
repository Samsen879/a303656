from fractions import Fraction as Q
from math import prod, lcm

def mul(a,b):
    x,y=a; u,v=b
    return x*u-y*v,x*v+y*u

def conj(z): return z[0],-z[1]
def norm(z): return sum(x*x for x in z)

def gcd_i(a,b):
    while b != (0,0):
        d=norm(b)
        q=tuple((2*x+d)//(2*d) for x in mul(a,conj(b)))
        r=mul(q,b)
        a,b=b,(a[0]-r[0],a[1]-r[1])
    return a

def den(zs):
    D=lcm(*(Q(x).denominator for z in zs for x in z))
    g=(D*D,0)
    for z in zs:
        g=gcd_i(g,tuple(int(D*x) for x in z))
    return D*D//norm(g)

H=(3**3+5**2,3**2+5**2,3**3+5)
T=((0,4),(3,5),(0,6))
assert [norm(z)+h for z,h in zip(T,H)]==[68]*3
u=(Q(3,5),Q(4,5))
S=[mul(u,z) for z in T]
O=[S[0],mul(conj(u),T[1]),S[2]]
assert [den([z]) for z in O]==[1,1,1]
assert den(S)==1 and den(O)==25
assert [norm(z)+h for z,h in zip(O,H)]==[68]*3
print("native n=68: individual denominators 1, common charges 1 and 25")

p=23
P=(103,127,131,151)
R=(prod(P)+1)//2
C,U,V=20186395111860173428050,696150,156026934144900
B=(Q(36583480988743621527728343103506158134432055850749773277896359978846115805661067748540736067,6),
   Q(23122898807311856197945900702290181598183493558190596499394551249552972676533085395907803329,2))
w=(49638263732345081873048739699875000082264244801514623155805228234296522015218813238998360612,
   42846490410616713182768619149478905302062494551910223215854730342255804992475581614522269140)
z=(52498533093778106765765544227648373909789473703246068113105717946370654496206978359702640775,
   2463009727900660324283915010027071907035613776490966491008755029841614080850919965050907919)

def add(a,b): return tuple(x+y for x,y in zip(a,b))
def mod(x,m):
    x=Q(x)
    return x.numerator*pow(x.denominator,-1,m)%m

M0=p**4
(d1,d2),(e1,e2)=[
    [(pow(b,C,M0)-pow(b,C-L*j,M0))%M0 for j in js]
    for b,L,js in ((3,U,(R-1,R)),(5,V,(R,R-1)))]
D=2*(w[0]*z[1]-w[1]*z[0])
W=norm(B)
assert all(mod(s,p) for s in (D,W))
f,g=-d1*W-norm(w),(d2-d1)*W-norm(z)
A=((f*z[1]-g*w[1])/D,(w[0]*g-z[0]*f)/D)
J,M,N=map(norm,(A,add(A,w),add(A,z)))
L=-J*J+2*d1*W*J+d1*(d2-d1)*W*W
assert all(mod(s,p) for s in (J,M,N,L))
F=L*L/(4*W*J*M*N)
a1,a2=d1/(F+d1),d2/(F+d2)
b1,b2=e1/F,e2/F
sigma=Q(pow(3,1-(C-U*R)//2,M0),2)
g=a1*sigma**2+b1
t=(a2*sigma**2+b2)/g
c=b2-t*b1
rho=t*(1-t)/c
assert all(mod(s,p) for s in (F,F+d1,F+d2,g,c))
assert [mod(s,p) for s in (F,sigma,a1,a2,b1,b2,t,c,rho)] == [
    10,12,16,20,16,6,4,11,1]
assert mod(rho,p*p)==415
for v,j in ((1,1),(2,0)):
    X=sigma*(v+rho/v)/2
    Z=(v-rho/v)/2
    Y=(a1*X*X+b1*Z*Z-1)/2
    assert mod(Z/p**j,p)
    h=F*((Z+X)**2+Y*Y)/(Z/p**j)**2
    assert [mod(h+p**(2*j)*d,p) for d in (0,d1+e1,d2+e2)] == (
        [4,4,4] if j else [11,7,6])
print("native p=23: rho=415 mod 529, v=1 gives -2 each, v=2 gives 0 each")
