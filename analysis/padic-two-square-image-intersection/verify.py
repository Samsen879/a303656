from collections import Counter
from itertools import product
def chi(a,p):
 a%=p
 return 0 if not a else (1 if pow(a,(p-1)//2,p)==1 else -1)
def predict(p,k,b1,b2,C1,C2):
 q=p**k
 def val(x):
  if not x:return k
  n=0
  while x%p==0:x//=p;n+=1
  return n
 s1,s2=val(C1),val(C2)
 e1,e2=chi(C1//p**s1,p),chi(C2//p**s2,p)
 E1=set(range(s1,k,2));E2=set(range(s2,k,2))
 m=lambda r:(p-1)//2*p**(k-r-1)
 h=(b2-b1)%q;d=val(h)
 n=sum(m(r) for r in E1&E2 if r<d and e1==e2)
 if d==k:return n+1
 a=h//p**d%p
 if d in E1&E2:n+=(p-2-e1*chi(a,p)-e2*chi(-a,p)-e1*e2)//4*p**(k-d-1)
 if d in E1 and chi(a,p)==e1:n+=1+sum(m(r) for r in E2 if r>d)
 if d in E2 and chi(-a,p)==e2:n+=1+sum(m(r) for r in E1 if r>d)
 return n
for p,k in ((3,3),(7,3),(11,3)):
 q=p**k
 for e1,e2,s1,s2,h in product((1,2),(1,2),range(k),range(k),[0,1,2,p,p*2,p*p]):
  c1=e1*p**s1;c2=e2*p**s2
  A={c1*w*w%q for w in range(q)};B={(h+c2*w*w)%q for w in range(q)}
  assert len(A&B)==predict(p,k,0,h,c1,c2)
p=11
for k,want in ((4,(56,23,89)),(5,(611,248,974))):
 q=p**k
 F=lambda x:((x*x-1)**2+p*p*pow(4,-1,q)*(3*x-x**3))%q
 left=Counter(F(x) for x in range(p-1,q,p));right=Counter(F(x) for x in range(1,q,p))
 A,B=set(left),set(right)
 assert (len(A),len(A&B),len(A|B))==want and len(A)==len(B)
 if k==4:
  b2=p*p*pow(2,-1,q)%q
  assert (left[b2],right[b2])==(22,121)
print('exact shell tables and polynomial fibers PASS')

