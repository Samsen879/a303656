from fractions import Fraction as Q
from random import Random
rng=Random(36)
def val(z,p):
 z=Q(z)
 if not z:return 10000
 a,b=z.numerator,z.denominator
 k=0
 while a%p==0:a//=p;k+=1
 while b%p==0:b//=p;k-=1
 return k
def pcase(p,a,b,c,d,x,v):
 J=a*d-b*c
 D0=4*(R0:=d*(b-d)/(J*b))+(a*R0-1)**2
 if not all(val(f,p)==0 for f in (a,b,c,d,a-c,b-d,J,D0)):return None
 k,l=a*x*x+b,c*x*x+d
 if not (k and l and k!=l):return None
 rho=l*(k-l)/(J*x*x*k)
 W,S=v-rho/v,v+rho/v
 if not W:return None
 v0=val(v,p);X=val(x,p);j=val(k,p);h=val(W,p)
 r=x*x*rho;D=4*r+(a*r-1)**2
 N=(1+x*S/W)**2+(k*W/4+(a*r-1)/W)**2
 if X>0: tag='X'; pred=v0==-X and val((x*v)**2-r,p)==X
 elif X<0: tag='Y'; pred=v0==0 and val(v*v+rho,p)>=-X
 elif j>0:tag='K';pred=v0 in (0,-j)
 elif (j:=max(val(l,p),val(k-l,p)))>0:tag='LD';pred=v0 in (0,j)
 else:tag='unit';pred=v0==0 and (h<=0 or (val(D,p)==h and val(D/W+2*x*S,p)>=h))
 assert pred==(val(N,p)>=0),(p,a,b,c,d,x,v,tag,pred,N)
 return tag
from collections import Counter
counts=Counter()
for p in (5,7,11,13,17,19,23,29):
 for i in range(5000):
  a,b,c,d=(Q(rng.randrange(1,90),rng.randrange(1,15)) for _ in range(4))
  if a*d==b*c:continue
  x,v=(Q(rng.randrange(1,p**2),rng.randrange(1,p+1))*Q(p)**rng.randrange(-3,4) for _ in range(2))
  t=pcase(p,a,b,c,d,x,v)
  if t:counts[t]+=1
assert len(counts)==5
print(counts)
