from collections import Counter
from itertools import product
p=11
chi=lambda t:0 if t%p==0 else (1 if pow(t%p,(p-1)//2,p)==1 else -1)
for l,m in product(range(p),repeat=2):
 h=Counter((a*a%p,(l*a*b+m*b*b)%p) for a,b in product(range(p),repeat=2))
 for r,s in product(range(p),repeat=2):
  if m:
   expected=(1+chi(r))*(1+chi(l*l*r+4*m*s))
  else:
   expected=sum((1 if l*a%p else p*(s==0)) for a in range(p) if a*a%p==r)
  assert h[r,s]==expected
x,y,z1,z2=-6765,-2970,11,55
assert (z1-x-z1*z1-p*z1*z2,z2-y-z2*z2)==(0,0)
assert (z1-x)%p**3==p*p and p*(z2-y)%p**4==3*p**3
assert (1+chi(1))*(1+chi(12))*p**4==58564
assert (1+chi(1))*(1+chi(13))*p**4==0
print('all field coefficient pairs and native quadruple PASS')

