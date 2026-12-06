from collections import Counter
p=11; q=p**4; eps=p**3
for sign in (1,-1):
 z_by_square={z*z%q:z for z in range(sign%p,q,p)}
 assert len(z_by_square)==p**3
 full=short=0
 wrong=2*eps
 for x in range(0,q,p):
  base=1+p*x
  z=z_by_square[base%q]
  assert (z*z-base)%q==0
  z_short=[z_by_square[(base+eps*j)%q] for j in range(p)]
  for y in range(0,q,p):
   U=(x*x+p*y*y)%q
   full+=U==eps
   if (wrong-U)%eps==0:
    j=(wrong-U)//eps*pow(sign,-1,p)%p
    Z=z_short[j]
    assert ((Z*Z-base)%eps,(U+Z*(Z*Z-base)-wrong)%q)==(0,0)
    short+=1
 assert (full,short)==(29282,161051)
 print(sign,full,short)

# Independent singular carry/transverse-derivative example at k=2.
q=p*p
rel=Counter();strict=Counter()
for x in range(q):
 for y in range(q):
  for z in range(0,q,p):
   G=(x*x*(x-1)**2+p*((1-x)*y*y+x)+x*z)%q
   if G%p:continue
   rel[G//p]+=1
   if z==0:strict[G//p]+=1
for t in range(p):
 ch=0 if t==0 else (1 if pow(t,(p-1)//2,p)==1 else -1)
 assert rel[t]==(2+ch)*p**3
 assert strict[t]==(1+ch)*p**2+(t==1)*p**3
print(rel[2],strict[2])

