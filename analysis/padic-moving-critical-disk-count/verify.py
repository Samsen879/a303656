from collections import Counter
p=11;k=8;q=p**k
identity=Counter((p*x+x*x+p*x**3)%q for x in range(0,q,p*p))
assert len(identity)==p**5 and all(t%p**3==0 and n==p for t,n in identity.items())
beta=(-p**4*pow(4,-1,q)-p**7*pow(8,-1,q))%q
rough=-p**4*pow(4,-1,q)%q
b=r=0
for x in range(0,q,p*p):
 t=(p*p*x+x*x+p*x**3)%q
 b+=t==beta;r+=t==rough
assert (b,r)==(p**4,0)
print(len(identity),p,b,r)
