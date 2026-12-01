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
p=2447
F=g*j
h=-Poly(x,x)*F
red=lambda f: Poly(f,x,modulus=p)
gr,jr,hr=map(red,(g,j,h))
assert (gr.degree(),jr.degree(),hr.degree())==(27,6,34)
assert gr.gcd(gr.diff()).degree()==jr.gcd(jr.diff()).degree()==0
bad=hr.gcd(hr.diff())
r=1075
assert bad.degree()==1 and bad.eval(r)==0
alpha,beta=407277,4674845
assert (alpha%p,beta%p)==(r,r)
assert int(g.eval(alpha))%p**2==int(j.eval(beta))%p**2==0
assert (beta-alpha)//p%p==1744
v=(int(g.diff().eval(r))%p,int(j.diff().eval(r))%p)
assert v==(110,1054)
unit=-r*v[0]*v[1]%p
a=-int(F.eval(0))
assert unit==p-2 and pow(unit,(p-1)//2,p)==p-1
assert a*pow(r,-1,p)%p==1862
dg,dj,rj=int(g.discriminant()),int(j.discriminant()),int(g.resultant(j))
assert int(F.discriminant())==dg*dj*rj*rj
def val(n,p):
    k=0
    while n%p==0:
        k+=1
        n//=p
    return k
pr=(2,3,5,7,11,13,17,37,863,2447,39929)
vals=[tuple(val(n,p) for n in (a,dg,dj,rj)) for p in pr]
assert vals==[(2,0,4,0),(18,19,37,10),(2,0,0,0),(18,0,32,8),
              (0,0,0,0),(1,38,0,1),(1,0,0,0),(0,0,0,0),(0,0,0,0),
              (0,0,0,1),(2,0,0,1)]
for p,v in ((3,6),(7,5)):
    assert [val(n,p) for n in (g.eval(0),g.diff().eval(0))]==[2,0]
    assert [val(n,p) for n in cs]==[16,8,8,v,0,0,0]
print("unique bad node, thickness-two input, and discriminant support verified",vals)
