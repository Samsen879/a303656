import random,math
from fractions import Fraction as Q
random.seed(17)
n=0
for i in range(10000):
 F,z,a,b,rho,u,w=[Q(random.randint(-8,8),random.randint(1,8)) for _ in range(7)]
 if not F or not z or not rho or not a+b or not u or not w:continue
 v=u/w;u,w=v.numerator,v.denominator;q,r=rho.numerator,rho.denominator
 P,Qq,T=r*u*u-q*w*w,r*u*u+q*w*w,r*u*w
 if not P:continue
 W,S=Q(P,T),Q(Qq,T)
 delta=a*rho-1;D=4*z*z*rho+delta*delta
 N=F*((1+z*S/W)**2+((a+b)*W/4+delta/W)**2)
 m=math.lcm(*(x.denominator for x in (F,z,a,b)))
 f,h,A,B=map(int,(m*F,m*z,m*a,m*b))
 dd=4*h*h*q*r+(A*q-m*r)**2
 R=f*(16*T*T*(m*P+h*Qq)**2+(A*Qq*Qq+B*P*P-4*m*T*T)**2)
 assert N==Q(R,16*m**3*T*T*P*P)
 assert (r*r*R-16*f*(dd*T**4+2*m*h*r*r*T*T*P*Qq))%(P*P)==0
 assert q*q*r**6%math.gcd(P,T**4)==0 and abs(q)*r**3%math.gcd(P,T*T)==0 and 2*abs(q)*r%math.gcd(P,Qq)==0
 if N.denominator==1:
  assert f*(A+B)**2*q**4%(u*u)==0 and f*(A+B)**2*r**4%(w*w)==0
  assert (16*f*dd*q*q*r**6 if dd else 64*f*m*h*q*q*r**6)%P==0
 n+=1
print("PASS independent exact rational controls:",n)
