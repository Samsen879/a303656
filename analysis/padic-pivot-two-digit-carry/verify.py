from collections import Counter
p=11;q=p**3
n=0;digits=Counter();N=Counter()
for x in range(0,q,p):
 for z in range(0,q,p):
  w=(z+z*z-x)%q
  if (z-x+x*x)%q==p:
   n+=p*p
   assert w% (p*p)==p
   j=(w-p)//(p*p)
   assert j==(2*((x//p)%p)+1)%p
   digits[j]+=p*p
  V=(x*x-z*z)%q
  assert V%(p*p)==0
  N[V//(p*p)]+=p*p
assert n==p**4 and set(digits.values())=={p**3}
assert N[0]==21*p**4 and all(N[t]==10*p**4 for t in range(1,p))
print(n,N[0],N[1])

