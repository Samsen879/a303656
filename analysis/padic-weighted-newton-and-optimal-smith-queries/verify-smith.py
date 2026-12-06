from math import comb
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form
def delta(q,a,i,j):
 return sum((-1)**(i-k)*comb(i,k)*comb(a+q*k,j) for k in range(i+1))
def v(a,p):
 assert a
 e=0
 while a%p==0:a//=p;e+=1
 return e
for p in (3,5,11):
 for r in (1,2,3):
  D=Matrix([[delta(p**r,7,i,j) for j in range(p+1)] for i in range(p+1)])
  S=smith_normal_form(D,domain=ZZ)
  assert sorted(v(S[i,i],p) for i in range(p+1))==[0,r-1]+[j*r for j in range(2,p)]+[p*r+1]
p=11;k=12
for j in range(p+1):
 b1=delta(p,0,1,j);b11=delta(p,0,11,j)
 assert (b11-p**11*b1)%p**k==0
assert all(any(delta(p,0,i,j)%p**k for j in range(12)) for i in range(12))
print('nine exact Smith lists and sharp 11-query dependence verified')

for p in (2,3,5,11):
 for r in (1,2):
  for a in (0,1):
   for d in range(p):
    n=p+d
    m=Matrix([[comb(a+p**r*i,j) for j in range(n+1)] for i in range(n+1)])
    e=sorted(v(Sii,p) for Sii in smith_normal_form(m,domain=ZZ).diagonal())
    if d<p-1:
     f=[0]+[r*i for i in range(d+2,p)]+[z for j in range(d+1) for z in (r*(j+1)-1,r*(p+j)+1)]
    else:
     f=[0]+[r*i-1 for i in range(1,p)]+[r*p]+[r*i+1 for i in range(p+1,2*p)]
    assert e==sorted(f)
print('all 84 interpolation matrices p≤degree≤2p−1 verified')
