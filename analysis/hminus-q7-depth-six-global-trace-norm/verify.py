from math import comb
from sympy import Poly, symbols

z=symbols('z')
t=5**10
j=[1262378016842056331057095518900,
   11537212789122740103355209,96681450538372321944,
   73537484158587515568781932781316410294422,
   1112708390335816053880288912559075518,
   3232120046333129426631037033169,
   5381284837157576560703925766973939987866125002085904]
A7=[2,0,3,4,4,0,0,0,5,4,3,4,3,3,1]
g=[(comb(27,i)*t**(27-i) if i<=27 else 0)
   -(comb(20,i)*t**(20-i) if i<=20 else 0) for i in range(28)]
g[0]+=3**540-3**113+7986363
p=7

def vp(n):
    v=0
    while n%p==0:
        n//=p
        v+=1
    return v,n%p

assert [vp(n)[0] for n in j]==[16,8,8,5,0,0,0]
assert (vp(g[0]),g[1]%p,vp(-g[0]*j[0]))==((2,2),5,(18,6))
assert (vp(j[0]),vp(j[1]),j[4]%p)==((16,4),(8,2),5)
assert -2*pow(5,-1,p)%p==1
# Constant vs leading term at the cubic root for m=0,...,5.
bad=[]
for m in range(6):
  for w in range(6):
    if 8+3*w<3*m and (8+3*w-3*m)%2==0:
      bad.append((m,w))
assert bad==[(4,0),(5,1)]
assert (-2*2)%7==3 and pow(3,3,7)==6

def P(s):
    return Poly.from_list(s[::-1],z,modulus=p)

def power(s,e,f):
    r=P([1]); s=s.rem(f)
    while e:
        if e&1:
            r=(r*s).rem(f)
        s=(s*s).rem(f)
        e//=2
    return r

def square(s,f):
    return power(s,(p**f.degree()-1)//2,f)==P([1])

assert P([3,1,1]).is_irreducible
A=P(A7)
G,J=P(g),P(j)
F=[f for q in (G,J) for f,e in q.factor_list()[1] if f!=P([0,1])]
assert sorted(x.degree() for x in F)==[1,2,2,3,20]
assert all(square(P([0,4])*A,f) for f in F)
N=[(f.degree(),e,square(-P([0,1])*G*J,f)) for f,e in A.factor_list()[1]]
assert sorted(N)==[(3,1,True),(5,1,True),(6,1,True)]
def ev(a,x):
    y=0
    for n in reversed(a):
        y=y*x+n
    return y
def shift(a,x):
    return [sum(comb(i,k)*x**(i-k)*a[i] for i in range(k,len(a))) for k in range(len(a))]
L=[0]*17
for i,c in enumerate(A7):
    L[i]+=3*7**6*c
    L[i+1]+=7**3*c
    L[i+2]+=c
assert vp(L[0])==(6,6)
Q=7**7
m=528*Q
U=[-134,-56,80,96,24,128,88,116,-52,-20,70,-92,9,-55,-115,93,1]
s7=shift(L,-t)
w=[a+528*((b-a)*pow(528,-1,Q)%Q) for a,b in zip(U[:-1],s7[:-1])]+[1]
wt=ev(w,t)
assert all((a-b)%528==0 and (a-c)%Q==0 for a,b,c in zip(w,U,s7))
assert (m,wt%m,vp(wt)[0])==(434830704,377065045,6)
assert 71312235456%m==0 and (wt+71312235456)%361==19
assert (346712289**2+114473506**2-wt)%m==0
print("sharp depth-6 finite-field and CRT controls", sorted(x.degree() for x in F), sorted(N))
