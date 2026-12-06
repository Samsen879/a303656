from itertools import product
from math import gcd
p2=((211,106,(56,49)),(179,89,(32,56)))
p6=((97843,48921,(48645,275)),(23,12,(4,7)),(107,27,(8,18)))
p10=((107,27,(1,25)),(1187,297,(21,275)),(283,141,(42,98)))
bases=((423,709,1551,4717,11891),(423,1551,2127,4717),(423,1551,4717,19143,99969))
for width,basis in enumerate(bases,1):
   routes=[]
   for sel in product(p2,p6[:width],p10):
      if len({p for p,_,_ in sel})!=3: continue
      h=tuple(x[1] for x in sel)
      for a in product(*(x[2] for x in sel)):
         if all((a[i]-a[j])%gcd(h[i],h[j])==0 for i in range(3) for j in range(i)):
            routes.append(tuple(zip(h,a)))
   for k in range(1,100001):
      feasible=any(all(a%gcd(k,h)==0 for h,a in row) for row in routes)
      assert feasible==all(k%d!=0 for d in basis),(k,width)
print("Three native panels agree with independent direct-CRT controls through 100,000 orders.")
