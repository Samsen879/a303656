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
assert j.LC()==K*K
def fac(p,f):
    return Poly(f,x,modulus=p).factor_list()[1]
assert sorted(f.degree() for f,m in fac(2,G))==[8,19]
assert sorted(f.degree() for f,m in fac(5,G))==[10,17]
assert len(fac(73,J))==1 and fac(73,J)[0][0].degree()==6
assert (27**2+1)%73==0
p=2447
assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
res=int(j.resultant(g))
assert res%(p*p)==p*1012 and (K*int(g.eval(0)))%p!=0
j7=Poly(J,x,modulus=p)
g7=Poly(g,x,modulus=p)
assert j7.gcd(g7).degree()==1 and j7.eval(1075)==g7.eval(1075)==0
assert int(j.diff().eval(1075))%p==1054
assert int(j.eval(4674845))%p**2==0 and int(g.eval(4674845))%p**2==p*974
F=Poly(g*j,x,modulus=11)
H=Poly(-x,x,modulus=11)*F
D=Poly(K*x**16+sum(c*x**i for i,c in enumerate([2,5,8,4,9,4,3,5,1,8,5,3,4,4,6,6])),x,modulus=11)
R=F-Poly(x,x,modulus=11)*D*D
assert H.degree()==34 and H.gcd(H.diff()).degree()==0
assert R.degree()==32 and R.LC()%11==4 and R.gcd(H).degree()==0
assert sorted((f.degree(),m) for f,m in R.factor_list()[1])==[(4,1),(28,1)]
print("nontrace torsion resultant and exact 11-adic seed", res%(p*p), p)
