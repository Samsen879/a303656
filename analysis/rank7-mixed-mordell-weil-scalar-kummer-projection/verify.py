from math import isqrt
from sympy import Poly, symbols
x=symbols('x')
t=5**10
G=x**27-x**20+3**540-3**113+7986363
cs=[1262378016842056331057095518900,11537212789122740103355209,
   96681450538372321944,73537484158587515568781932781316410294422,
   1112708390335816053880288912559075518,
   3232120046333129426631037033169,
   5381284837157576560703925766973939987866125002085904]
J=sum(c*x**i for i,c in enumerate(cs))
K=73357241204652568100409148
g=Poly(G.subs(x,x+t),x)
j=Poly(J,x)
from math import gcd
g0,j0=map(int,(g.TC(),j.TC()))
a=-g0*j0
C,r=divmod(g0,441*39929)
assert r==0 and C.bit_length()==832
def fac_deg(q,mod):
    return sorted(f.degree() for f,e in Poly(q,x,modulus=mod).factor_list()[1])
assert fac_deg(g,2)==[8,19] and fac_deg(g,5)==[10,17]
assert fac_deg(j,73)==[6] and (27**2+1)%73==0
D=13*17*39929
assert j0==(2*21**8*5)**2*D and D==8824309
mul=lambda z,w:(z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
u,v=mul(mul((3,2),(4,1)),(100,173))
assert (u,v)==(-903,2830) and u*u+v*v==D and gcd(u,v)==1
for p in (13,17,39929,2447):
    assert all(p%d for d in range(2,isqrt(p)+1))
p=2447
M=p*p
R=int(j.resultant(g))
assert p%4==3 and R%M==1012*p and gcd(a,M)==1
def recip(q):
    d=q.degree()
    lc_inv=pow(int(q.TC()),-1,M)
    return Poly(sum((int(q.nth(k))*pow(a,k,M)*lc_inv%M)*x**(d-k) for k in range(d+1)),x)
jr,gr=recip(j),recip(g)
rr=int(jr.resultant(gr))%M
assert rr%p==0 and rr!=0
assert jr.LC()==gr.LC()==1 and jr.TC()==pow(a,6,M)*K*K*pow(j0,-1,M)%M
assert rr*pow(j0,27,M)*pow(g0,6,M)%M==R*pow(a,162,M)%M
print("literal scalar Kummer norm and reciprocal torsion valuation verified",D,rr)
