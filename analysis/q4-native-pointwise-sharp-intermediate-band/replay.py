from collections import Counter
from fractions import Fraction as F
from math import gcd,isqrt,sqrt,pi,sin,cos,fsum

X,Z,H,B=46656,22321,1296,3314
assert B**500<=X**377<(B+1)**500 and X**29<2**10000
assert 352**100<=108**100*X**11<353**100
assert 384**500<=108**500*X**59<385**500
contents=(1,2,3,4,6,8,12,24)
panels={73:[],181:[]}
for a in range(2,isqrt(X//16)+1):
  for b in range(1-a,a):
    q=a*a+b*b
    if not X//32<q<=X//16 or gcd(a,b)!=1: continue
    for g in contents:
      n=24//g
      M=F(g*g*q-48,4)+F(n*n,4*q)
      hi=F(Z+H)-M
      if hi<=0: continue
      lo=max(F(0),F(Z)-M)
      c0=(-n*pow(b,-1,a))%a
      e0=(n+b*c0)//a
      r0=a*c0+b*e0
      def roots(P,alpha):
        R=[]
        for t in range(P):
          c,e=c0+a*t,e0+b*t
          if (c-g*b)%2 or (e-g*a)%2: continue
          shift=g*g*q+c*c+e*e-48
          assert shift%4==0
          if shift//4%216==alpha: R.append((r0+q*t)%(q*P))
        return R
      for alpha in panels:
        R=roots(216,alpha)
        R4=roots(864,alpha)
        assert Counter(R4)==Counter(x+k*216*q for x in R for k in range(4))
        if not R: continue
        m=min(max(lo,B),hi)
        K=[4*v/q for v in (lo,m,hi)]
        nums=(K[0],K[1],K[2])
        keys=Counter()
        for x,y in zip(nums,nums[1:]):
          keys[y]+=1;keys[x]-=1
        exp=Counter();exp[K[2]]+=1;exp[K[0]]-=1
        assert {k:v for k,v in keys.items() if v}=={k:v for k,v in exp.items() if v}
        panels[alpha].append((q,R,R4,nums))
expected={73:(.189652162559,-1.313580087222),181:(-.930415960263,2.132030412025)}
for alpha,V in panels.items():
  assert (sum(len(r)for q,r,s,y in V),sum(len(s)for q,r,s,y in V))==(3956,15824)
  assert sum(y[0]<y[1] for q,r,s,y in V)==100
  assert sum(y[1]<y[2] for q,r,s,y in V)==1150
  assert sum(y[0]<y[1]<y[2] for q,r,s,y in V)==32
  for i in (0,1):
    out=fsum(8/(pi*h)*(sin(2*pi*h*sqrt(y[i+1])/216)-sin(2*pi*h*sqrt(y[i])/216))*cos(2*pi*h*t/(216*q))
          for q,R,R4,y in V for h in range(353,385) for t in R)
    assert abs(out-expected[alpha][i])<1e-8
  print(alpha,3956,15824,100,1150,32)
for p,peak in [(5,15),(13,48),(17,64),(29,112)]:
  m=0
  for g in contents:
    n=24//g
    for a in range(p):
      total=0
      for b in range(p):
        if a==b==0:continue
        q=(a*a+b*b)%p
        R=[]
        for t in range(p):
          c,e=(t,(n+b*t)*pow(a,-1,p)%p) if a else (-n*pow(b,-1,p)%p,t)
          Y=(g*g*q+c*c+e*e-48)*pow(4,-1,p)%p
          if Y*(Y+24)%p==0: R.append((c,e))
        assert len(R)<=4
        if q==0: assert len(R)==2
        if (p,g,a,b)==(5,1,1,2):assert R==[(1,1),(2,3)]
        total+=len(R)
      assert total<=4*p
      m=max(m,total)
  assert m==peak
  print("native local",p,peak)
