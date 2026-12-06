from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod

P0=list(product(range(2),range(18)))
def phase_sets(n):
 old,new=[],[]
 for c,d in P0:
  tri=(n-pow(5,d,27))%27
  if tri%3==0 and tri not in (9,18):continue
  dy=(n-3**c-5**d)%8
  if dy==2-n%2:old.append((c,d))
  if dy in ((1,5) if n%2 else (0,2,4)):new.append((c,d))
 choices=[old,new,*[[z for z in new if z[0]==i] for i in range(2)],*[[z for z in new if z[1]%2==i] for i in range(2)]]
 return [tuple(x) for x in choices if x]
def cap(P,e,f):
 W=Counter((c%e,d%f) for c,d in P)
 return sum(max(W[i,j] for j in range(f)) for i in range(e)),sum(max(W[i,j] for i in range(e)) for j in range(f))
groups=[phase_sets(n) for n in range(216)]
mix=sorted(set(z for g in groups for z in g))
pos={x:i for i,x in enumerate(mix)}
assert len(mix)==174
geom={(e,f):[(len(J),*cap(J,e,f)) for J in mix] for e,f in product((1,2),(1,2,3,6,9,18))}
for m in (8,16,32,64,128,256):
 S=Counter(x*x%m for x in range(m)); B=Counter()
 for a,x in S.items():
  for b,y in S.items():B[(a+b)%m]+=x*y
 assert all(B[t]==2*m for t in range(m) if t%8 in (1,5,2) or m>=64 and t%64 in (4,8))
checks=0
for n in range(1728):
 old,new,*_=groups[n%216]
 for c,d in new:
  dy=(n-3**c-5**d)%8
  for y in range(8):
   if dy in (0,4):
    tgt=8 if dy==0 else 4
    assert sum((n-pow(3,c+2*x,64)-pow(5,d+18*y,64))%64==tgt for x in range(8))==1
   checks+=1
assert checks==230400
for p in (7,11,19,23,31,43,67):
 def ordsmall(base):
  return next(k for k in range(1,p) if pow(base,k,p)==1)
 b3,b5=ordsmall(3),ordsmall(5)
 e,f=gcd(b3,2),gcd(b5,18); a,b=b3//e,b5//f
 assert a%2==b%2==1
 U=[pow(9,x,p) for x in range(a)]; V=[pow(5,18*y,p) for y in range(b)]
 for P in mix:
  z=Counter((pow(3,c,p)*x+pow(5,d,p)*y)%p for c,d in P for x in U for y in V)
  r,s=cap(P,e,f); atom=F(max(z.values()),len(P)*a*b)
  assert atom<=min(F(r,len(P)*b),F(s,len(P)*a))

Y,XX,R,T=35801,3000000,10**16,10**7
spf=list(range(XX+1))
for d in range(2,isqrt(XX)+1):
 if spf[d]!=d:continue
 for q in range(d*d,XX+1,d):
  if spf[q]==q:spf[q]=d
def ordprime(a,p):
 h=n=p-1
 while h>1:
  q=spf[h]
  while n%q==0 and pow(a,n//q,p)==1:n//=q
  while h%q==0:h//=q
 return n
D=0; gain=[0]*len(mix); rows=0; oldnew2=0; oldnew9=0
for p in range(Y+((3-Y)%4),XX+1,4):
 if p<=Y or spf[p]!=p:continue
 e0,f0=ordprime(3,p),ordprime(5,p)
 e,f=gcd(e0,2),gcd(f0,18); a,b=e0//e,f0//f
 assert a%2==b%2==1
 h=max(a,b); k=(p-1)**2
 rp=R*p
 D+=R//k; rows+=1
 for i,(j,r,s) in enumerate(geom[e,f]):
  # Bound min(r/(j*b),s/(j*a)) by cross multiplication.
  num,den=(r,j*b) if r*a<=s*b else (s,j*a)
  assert den>=num*h
  gain[i]+=rp*(den-num*h)//(k*h*den)
 if p<=180000:
  h2=max(a,b*(1+(f0//gcd(f0,6)>b)))
  h9=max(a,f0//gcd(f0,2))
  oldnew2+=rp*(h2-h)//(k*h*h2);oldnew9+=rp*(h9-h)//(k*h*h9)
assert (rows,D)==(106618,12135403623)
assert (oldnew2,oldnew9)==(1805576720,8772730997)
g=F(339970117,10**9)*F(891,500)*F(513,512)/3
C0=F(11597226,10**12)+g*F(T,T-1)**2*(F(205,24*isqrt(T))+F(11,10*T))
assert prod(F(p*p-1,p*p) for p in range(5,Y+1,4) if spf[p]==p)<F(946808,10**6)
assert prod(F(p,p-1) for p in range(7,Y+1,4) if spf[p]==p)>F(621,250)
M=F(10769,9040); N=10**12
def final(g):
 h=M*(F(946808,10**6)*C0-F(621,250)*F(g,R))-F(D,R)
 assert h>0
 return h/(1+h)
def up(a):return (N*a.numerator+a.denominator-1)//a.denominator
ceilings={}
best_all=old_all=F(0)
for n,G in enumerate(groups):
 old,full,*_=G
 best=final(max(gain[pos[X]] for X in G));base=final(gain[pos[old]])
 assert best<=base
 ceilings.setdefault((n%2,len(old),len(full)),set()).add(up(best))
 best_all+=best;old_all+=base
assert all(len(s)==1 for s in ceilings.values())
assert ceilings=={(0,9,27):{622751700},(1,9,11):{624483936},
 (0,2,13):{624177508},(1,9,18):{623030749},(0,9,20):{622886537},(1,2,11):{624483936}}
assert up(best_all/216)<=623635728 and up(old_all/216)<=625672413
print("PASS", checks, len(mix),rows,D,up(best_all/216),up(old_all/216))
