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
from sympy import jacobi_symbol
F=g*j
n,b=int(g.TC()),int(g.nth(1))
C,rr=divmod(n,441*39929)
assert rr==0 and C>0 and C.bit_length()==832 and C%4==1
assert gcd(C,2*3*7*863*int(j.TC())*int(j.LC()))==1
assert gcd(C,int(g.discriminant()))==gcd(C,int(j.discriminant()))==1
assert gcd(C,int(g.resultant(j)))==1 and gcd(n,b)==1
assert 39929==100**2+173**2 and gcd(100,173)==1
u,v=501228532251972,1005558538971546
assert j.TC()==u*u+v*v and gcd(u,v)==2*21**8
u,v=73357241204652567645542560,-258332181548692548
assert j.LC()==K*K==u*u+v*v and gcd(u,v)==4*863
p=863
assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
ff=Poly(F,x,modulus=p)
assert ff.degree()==32 and ff.gcd(ff.diff()).degree()==0 and ff.TC()
assert jacobi_symbol(int(j.TC())*b,C)==-1
print("exact C finite-place support, square norm factors, and unresolved Jacobi sign verified")
