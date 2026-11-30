from itertools import product
p=11;d=2
want={3:(242,242),4:(242,1452),5:(242,14762)}
for k,counts in want.items():
 q=p**(k-2);target=3*pow(4,-1,q)%q
 a=b=0
 for x,y in product(range(q),repeat=2):
  r=(x*x+d*y*y)%q;i=(2*x*y)%q
  a+=(r==target and i==0)
  b+=((r+x)%q==target and (i-y)%q==0)
 assert (a*p*p,b*p*p)==counts
 print(k,a*p*p,b*p*p)

from collections import defaultdict
p=11;d=2
for n,want in enumerate((363,1573,1573,14883),1):
 q=p**n
 sq=defaultdict(list)
 for x in range(q):sq[x*x%q].append(x)
 cnt=sum(2*(x-1)*y%q==0 for y in range(q) for x in sq[-d*y*y%q])
 assert cnt*p*p==want
 print(n+2,cnt*p*p)
q=p
ws=[(a,b) for a in range(p) for b in range(p) if (a*a-d*b*b)%p==1]
critical={((a*a+d*b*b+2*a)*pow(4,-1,p)%p,
           (2*a*b-2*b)*pow(4,-1,p)%p) for a,b in ws}
assert len(critical)==p+1 and (0,0) not in critical
