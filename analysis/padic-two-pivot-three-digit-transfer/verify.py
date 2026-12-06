from collections import Counter
from itertools import product
def run(p):
 q=p**4
 cnt=Counter()
 for a,c,b in product(range(p),repeat=3):
  x=p*a;w1=p*c;w2=p*p*b
  z1=(w1-x)*pow(1+w2,-1,q)%q
  z2=w2
  assert ((1+z2)*z1+x-w1)%q==0
  G=(z1*z2+p*x*x)%q
  assert G%(p**3)==0
  t=G//(p**3)
  assert t==((c-a)*b+a*a)%p
  cnt[t]+=1
 assert [cnt[i] for i in (0,1,2)]==[121,132,110] if p==11 else sum(cnt.values())==p**3
 print(p,[cnt[i] for i in (0,1,2)])
run(11)
q=11**4
assert ((1+121)*11,11)==(1342,11)
assert (22*121)%(11**4)==2*11**3

