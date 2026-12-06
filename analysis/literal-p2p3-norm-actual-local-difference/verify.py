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
from sympy import Matrix
def val(n,p):
    n=int(n)
    if n==0: return 10**6,0
    k=0
    while n%p==0:
        n//=p
        k+=1
    return (k,n%p)
assert j.LC()==K*K and K%3
assert val(g.TC(),3)==(2,1) and val(g.nth(1),3)[1]==1
assert [val(n,3) for n in cs]==[(16,1),(8,1),(8,2),(6,2),(0,1),(0,2),(0,1)]
A=x**6+x**5+2*x**3+2*x**2+1
p3=lambda f:Poly(f,x,modulus=3)
assert p3(g)==p3(x*(x+1)**20*A) and p3(j)==p3(x**4*(x+1)**2)
assert p3(A)==p3((1+x+x**3)**2+x*(1+2*x+x*x)**2)
def polynomial(a):
    return Poly.from_list(a[::-1],x)
P=polynomial([485,168,1007,102,646,960,462,15,817,524,511,621,343,542,218,681,156])
Q=polynomial([935,516,479,258,306,636,202,543,89,1002,153,411,995,522,924,300,997])
D=polynomial([308,608,781,300,452,484,888,992,792,684,40,976,113,72,80,877,316])
z=Poly(x-t,x)
f=Poly(G*J.subs(x,x-t),x)
err=P*P+Q*Q+z*D*D-f
assert min(val(v,2)[0] for v in err.all_coeffs())==11
columns=[2*P*Poly(x**k,x) for k in range(16)]+[2*Q*Poly(x**k,x) for k in range(17)]+[2*z*D*Poly(x**16,x)]
mm=Matrix(34,34,lambda i,k:columns[k].nth(i))
mi=mm.inv()
assert mi*mm==Matrix.eye(34)
def qval(x,p):
    n,d=x.as_numer_denom()
    return val(n,p)[0]-val(d,p)[0]
assert min(qval(x,2) for x in mi)==-4
assert (K-316)%128==0 and (K+316)%128!=0
print("literal 3-adic residues and 34-variable dyadic contraction verified")
