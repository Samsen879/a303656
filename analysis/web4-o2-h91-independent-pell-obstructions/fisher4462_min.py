#!/usr/bin/env python3
"""Exact arithmetic for an explicit Fisher/Cassels–Tate obstruction.
Standard library only. The companion proof cites Fisher (2022), Thm 3.1.
This checker does not call PARI or rely on a reported rank or Selmer matrix.
"""
from fractions import Fraction as F
from math import gcd,isqrt,lcm,comb
from functools import reduce

I=396392871162548922816
J=15784060915137480529782977206272
roots=(-39819235104,19909081896,19910153208)
# Descending coefficients.  Names q2,q3,q5 are fixed data labels.
q2=(-763136464,6822856472,-12918387648,-10416859384,-1778834576)
q3=(-4223779975,1708399720,9695960724,-1995706544,-5764047548)
q5=(290018441,423879344,10186869684,7331508320,86759880100)
q23=(-450438355152560951,-3603506861130640596,-10810520633167304478,-14414027563983480972,-7207013801901893639)
q25=(499108225,-18059360,9955297044,-180576704,49637650436)
# g = x^4 f(1+1/x), f=-M x^4+(500M+4D)x^2-62500M.
g=(-1234404770335,19830515452,9835619970,-79637756,-19909439)
# t = x^4 t0(1+1/x), t0=121x^4+9954540948x^2+204752056251473956.
t=(204752066206015025,19909082380,9954541674,484,121)
G3=(76631864863978444325,-15678276979476615600,-91039988620426306492)
G5=(394833833014,261402577774,6810819690797)
BAD=(2,5,11,2029,4271,52973,1809949)
S=(2,3,5,7,11,2029,4271,52973,1809949,47696029)

def ev(f,x):
 r=F(0)
 for c in f:r=r*x+c
 return r

def inv(f):
 a,b,c,d,e=f
 return 12*a*e-3*b*d+c*c,72*a*c*e-27*a*d*d-27*b*b*e+9*b*c*d-2*c**3

def z(f,r):
 a,b,c,_,_=f
 return F(4*a*r+3*b*b-8*a*c,3)

def sqrtq(v):
 v=F(v);assert v>0
 n,d=isqrt(v.numerator),isqrt(v.denominator)
 assert n*n==v.numerator and d*d==v.denominator
 return F(n,d)

def unit(v,p):
 v=F(v);assert v
 n,d=v.numerator,v.denominator;e=0
 while n%p==0:n//=p;e+=1
 while d%p==0:d//=p;e-=1
 mod=8 if p==2 else p
 return e,(n*pow(d,-1,mod))%mod

def squarep(v,p):
 if not v:return True
 e,u=unit(v,p)
 return e%2==0 and (u==1 if p==2 else pow(u,(p-1)//2,p)==1)

def gamma(f1,f2,f3):
 """36 times Fisher's H; positive roots m in the split etale algebra."""
 a,b,c,d,e=f1;v=[F(0)]*3
 for i,r in enumerate(roots):
  z1,z2,z3=(z(f,r) for f in (f1,f2,f3))
  m=sqrtq(z1*z2*z3)
  den=reduce(lambda x,y:x*y,(r-rj for j,rj in enumerate(roots) if j!=i),1)
  H=(48*a*r+12*(3*b*b-8*a*c),24*b*r+24*(b*c-6*a*d),-8*r*r+8*c*r+8*c*c-96*a*e-12*b*d+8*I)
  for j in range(3):v[j]+=m/z1/den*H[j]
 den=lcm(*(x.denominator for x in v))
 v=[int(x*den) for x in v];d=gcd(*v);v=[x//d for x in v]
 if v[0]<0:v=[-x for x in v]
 return tuple(v)

def change(f):
 # x^4 f(1+1/x), ascending accumulation then descending result.
 out=[0]*5
 for k,c in enumerate(reversed(f)):
  for j in range(k+1):out[4-j]+=c*comb(k,j)
 return tuple(reversed(out))
D,M=89276,19909439
assert g==change((-M,0,500*M+4*D,0,-62500*M))
assert t==change((121,0,9954540948,0,204752056251473956))
assert all(r**3-3*I*r+J==0 for r in roots)
assert len(set(roots))==3
assert all(inv(f)==(I,J) for f in (q2,q3,q5,q23,q25,g,t))
assert all(z(f,r) for f in (q2,q3,q5,q23,q25,g,t) for r in roots)
assert 16*(4*I**3-J**2)//27==2**24*5**6*11**6*2029**2*4271**2*52973**2*1809949**2
assert (4*I**3-J**2)%27==0
assert q2[0]==-16*47696029
assert all(all(p%d for d in range(2,isqrt(p)+1)) for p in S)
assert t[-1]==11**2  # a rational point, hence its pairing with every class is 1.
# Exact cubic-invariant identity: [g]=[q2]+[q3]+[q5]+[t].
for r in roots:sqrtq(reduce(lambda x,y:x*y,(z(f,r) for f in (g,q2,q3,q5,t)),F(1)))
assert gamma(q3,q2,q23)==G3
assert gamma(q5,q2,q25)==G5
assert gcd(*G3)==gcd(*G5)==1

# Each chosen t has f(t) an exact nonzero square in Q_p (valuation/unit test).
P2={2:F(4),3:F(0),5:F(2),7:F(1,7),11:F(9),2029:F(531),4271:F(81),52973:F(20591),1809949:F(1544921)}
P3={2:F(1),3:F(0),5:F(617),7:F(43),11:F(9),2029:F(1534),4271:F(1,3032),52973:F(25891),1809949:F(1116164),47696029:F(1676067)}
P5={2:F(1),3:F(0),5:F(1),7:F(2),11:F(9),2029:F(1996),4271:F(3060),52973:F(5552),1809949:F(1,1455325),47696029:F(40440681)}
P23={2:F(2),3:F(0),5:F(0),7:F(6),11:F(1,34),2029:F(1311),4271:F(2933),52973:F(42114),1809949:F(1,805629)}
P25={2:F(1),3:F(1,3),5:F(2),7:F(1,14),11:F(1,22861),2029:F(1674),4271:F(3007),52973:F(46684),1809949:F(1222853)}
PG={2:F(0),5:F(0),11:F(1),2029:F(0),4271:F(0),52973:F(0),1809949:F(1,688039)}

for f,ps in ((q2,P2),(q3,P3),(q5,P5),(q23,P23),(q25,P25),(g,PG)):
 assert set(BAD)<=ps.keys(),('missing local points',f)
 for p,x in ps.items():assert ev(f,x)!=0 and squarep(ev(f,x),p),(f,p,x)
# Real choices for q2,q3,q5 and their sums.
assert ev(q23,F(-400021,200000))>0 and ev(q25,F(0))>0
assert ev(g,F(5,74))>0
assert ev(q2,F(19,4))>0
assert ev(q3,F(13,11))>0 and ev(G3,F(13,11))<0
assert ev(q5,F(0))>0 and ev(G5,F(0))>0

for f,G,ps,real_sign in ((q3,G3,P3,-1),(q5,G5,P5,1)):
 assert set(S)==ps.keys()
 hs=[]
 for p in S:
  b=ev(G,ps[p]);assert b
  vb,ub=unit(b,p)
  assert vb==(1 if G==G5 and p==5 else 0)
  if p in (2,47696029):assert squarep(b,p)
  elif p==5:assert squarep(q2[0],p)
  else:assert unit(q2[0],p)[0]==vb==0  # two odd-prime units
  hs.append(1)
 assert hs==[1]*len(S)
 print('Finite Hilbert symbols:',hs,'real symbol:',real_sign)
print('Arithmetic certificate PASS: Fisher pairings <q3,q2>=-1, <q5,q2>=+1.')
print('Together with the stated all-place local and Fisher-theorem arguments, g(Q)=empty.')
