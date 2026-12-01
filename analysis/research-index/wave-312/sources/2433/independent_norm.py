from fractions import Fraction as F
from math import gcd
def coeff(e):return 11000*e*e+35600*e-15989,40000*e*e-492800,-640000
W=145136801226917022041956472894336429954
V=145143196559569287228686761269362984834
for e in (W,V):
 a,b,c=coeff(e)
 D=a*a*b*b-4*b**3-4*a**3*c-27*c*c+18*a*b*c
 U=1000*e*e+4895*e+7921
 def mul(u,v):
  w=[0]*5
  for i,x in enumerate(u):
   for j,y in enumerate(v):
    w[i+j]+=x*y
  for k in (4,3):
   v=w[k]
   w[k-1]-=a*v
   w[k-2]-=b*v
   w[k-3]-=c*v
  return tuple(w[:3])
 def col(k,t):
  return mul(tuple(1 if i==k else 0 for i in range(3)),t)
 def norm(t):
  M=[col(k,t) for k in range(3)]
  return sum(M[0][i]*(M[1][(i+1)%3]*M[2][(i+2)%3]-M[2][(i+1)%3]*M[1][(i+2)%3]) for i in range(3))
 def tr(t):return sum(col(i,t)[i] for i in range(3))
 P=(40,11,1)
 beta=tuple(F(x,40)for x in P)
 t=tr(beta); p2=tr(mul(beta,beta)); n=norm(beta)
 M=(F(3600,20),F(11-200*e,20),F(1,20))
 lam=(125,-F(11*e*e+36*e-16,4),0)
 al=tuple(10*x for x in P)
 assert mul(lam,al)==mul(M,M)
 assert n==U**2 and t.denominator==((t*t-p2)/2).denominator==1
 assert gcd(U,2*5)==1 and gcd(U,D)==3
 # Reduce g modulo P: x²=-11x-40 ; x³=81x+440.
 assert gcd(81-11*a+b,440-40*a+c)==120
 p=9438893953
 r0,r1=3951764118,985457145
 assert [(10*(r*r+11*r+40))%p for r in [r0,r1]]==[5655280059,6693899053]
 assert all(pow((10*(r*r+11*r+40))%p,(p-1)//2,p)==1 for r in (r0,r1))
 print(e, t.denominator, n==U**2, gcd(U,D))
