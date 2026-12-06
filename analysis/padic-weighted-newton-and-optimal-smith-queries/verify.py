from math import comb, factorial
from itertools import product
assert all(comb(11*z,121)*comb(11*w,11)%11==0
           for z,w in product(range(12),repeat=2) if z+w<12)
assert comb(121,121)*comb(11,11)%11==1
def v(n,p):
 if not n:return 10**6
 out=0
 while n%p==0:n//=p;out+=1
 return out
def coeff(P,Q,d):
 r=[0]*(d+1)
 for i,a in enumerate(P):
  for j,b in enumerate(Q[:d-i+1]):r[i+j]+=a*b
 return r
def fd(alpha,g):return sum((-1)**(alpha-j)*comb(alpha,j)*g(j) for j in range(alpha+1))
for p,r,d in ((3,1,16),(5,1,14),(3,2,24)):
 k=p**r; R=[0]+[comb(k,j) for j in range(1,k+1)];Q=[1]
 for alpha in range(d+1):
  expected=min(v(q,p) for q in Q)
  for A in (0,1,2,7):
   seen=min(v(fd(alpha,lambda j:comb(A+k*j,beta)),p) for beta in range(d+1))
   assert expected==seen
  assert fd(alpha,lambda j:k**alpha*factorial(alpha)*comb(j,alpha))==k**alpha*factorial(alpha)
  Q=coeff(Q,R,d)
print('factorial weights, global stencil and degree-12 literal counterexample PASS')
