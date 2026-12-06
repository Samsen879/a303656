from collections import Counter,defaultdict
from math import gcd,lcm,isqrt
from hashlib import sha256
from catalog import sift,factor,groups
S=(45045,5005)
def digest(C,R):
 return sha256(''.join(f'{p}\t{R[p][1]}\t{R[p][2]}\n' for p in sorted(C)).encode()).hexdigest()
def source():
 fn='core.tsv'
 sp=sift(5_000_000)
 with open(fn) as f:
  return {p:(m,a,b,factor(a,sp),factor(b,sp)) for p,m,a,b in (map(int,s.split()) for s in f)}
def periods(C,R):
 return tuple(lcm(*(R[p][j+1] for p in C)) for j in (0,1))
def tops(C,R):
 I=defaultdict(set)
 for p in C:
  for g in groups(R[p]):I[g].add(p)
 return I,{(j,q):max(e for k,r,e in I if (j,q)==(k,r)) for j,q,_ in I}
def geometric(q,v,h,buckets,parallel,extra=0):
 v,h=min(v,q),min(h,q)
 T=extra+sum(sum(l) for l in buckets.values())
 U=q*(v+h)-v*h+T
 costs=sorted(min(x) for x in buckets.values())
 cost=0
 for d,c in enumerate(costs,1):
  cost+=c
  forms=[q*(v+h)+1+d*(q-v-h-1)]
  if v:forms.append(q*(v+h)-h+d*(q-v-h))
  if h:forms.append(q*(v+h)-v+d*(q-v-h))
  if v and h:forms.append((q-1)*(v+h)+1+d*(q-v-h+1))
  U=max(U,max(forms)+T-cost)
 if parallel:
  for l in buckets.values():
   cost=0
   for d,c in enumerate(sorted(l)[:q],1):
    cost+=c
    U=max(U,min(q*(v+h)-v*h+d*(q-max(v,h)),q*(v+h)+d*(q-v-h))+T-cost)
 return U
def capsfile():
 with open('caps.out') as f:
  return {(p,q):L for p,q,*L in (list(map(int,s.split())) for s in f)}
def bound(C,R,q,e,X,Y,M,N,F):
 B=defaultdict(list)
 for p in X&Y:
  _,a,b,_,_=R[p];L=lcm(a,b)
  x=pow(9,(M//q)%a,p); y=pow(5**18,(N//q)%b,p)
  assert x!=1 and y!=1 and pow(x,q,p)==pow(y,q,p)==1
  d=1
  z=x
  while z!=y:z=z*x%p;d+=1
  B[d].append((F[p,q],p,pow(3,L,p),pow(pow(5,-1,p),L,p),L%2))
 B0=[defaultdict(list) for _ in range(36)]; E=[0]*36
 for d,rows in B.items():
  for caps,p,A,Z,o in rows:
   for c,x in enumerate((1,A)):
    for b in range(18):
     i=18*c+b
     if x==(-1 if o else 1)%p:B0[i][d].append(caps[i])
     else:E[i]+=caps[i]
     x=x*Z%p
 return max(geometric(q,len(X-Y),len(Y-X),B0[i],e>1,E[i]) for i in range(36))
def main():
 R=source();F=capsfile();C=set(R); print(len(C),digest(C,R),flush=True)
 assert (len(C),digest(C,R))==(23793,'7911b950a40d170406f4969daac4eb55edcbc4e8df4564f6581b2981883794b6')
 trace=[]
 for stage in (0,1):
  while True:
   I,T=tops(C,R); M,N=periods(C,R)
   for (j,q),e in sorted(T.items(),key=lambda x:(-x[0][1],x[0][0])):
    X=I[j,q,e]
    if len(X)<q and S[j]%q**e:
     trace.append((j,q,e,X,q-len(X))); C-=X; print('1d',j,q,e,len(X),len(C),flush=True);break
   else:
    for q in sorted({k for j,k in T},reverse=True):
     if q<17:break
     e=T.get((0,q),0)
     if not e or (e!=1)!=(stage!=0) or e!=T.get((1,q),0):continue
     X,Y=I[0,q,e],I[1,q,e]
     B=bound(C,R,q,e,X,Y,M,N,F)
     if B>=q*q:continue
     trace.append((2,q,e,X|Y,q*q-B)); C-=X|Y
     print('2d',q,e,len(X|Y),q*q-B,len(C),flush=True)
     break
    else:
     break
    if q<17:break
  print('stage',stage,len(C),digest(C,R),flush=True)
  expect=((10094,'82c1263f486ea84a3b78c6e67cd90de47c9213d47ce32d3036f11bd48aa4787e'),(9812,'76513661c9dcd24a2665b0aa2130ed9597fd7d8cb2e44e04656d3c84ab6fd668'))[stage]
  assert (len(C),digest(C,R))==expect
 assert len(trace)==42 and sum(j==2 for j,*_ in trace)==40
 assert [(j,e,len(U),s) for j,q,e,U,s in trace if q==193]==[(2,1,410,8079)]
 assert 8079-193==7886
 from fractions import Fraction
 mu=Fraction(1)
 M=list(periods(C,R)); live=set(C)
 assert M[0]%45045==M[1]%5005==0
 for j,q,e,U,s in reversed(trace):
  V=(0,1) if j==2 else (j,)
  assert not live&U and s>0
  for v in V:
   assert M[v]%q**e!=0 and S[v]%q**e!=0
  if j==2:
   assert all(any(R[p][3+v].get(q,0)==e for v in V) for p in U)
  else:
   assert all(R[p][3+j][q]==e for p in U)
  for p in U:
   for v in (0,1):M[v]=lcm(M[v],R[p][1+v])
  for v in V:assert M[v]%q**e==0
  live|=U
  mu*=Fraction(s,q**len(V))
 assert live==set(R) and tuple(M)==periods(live,R)
 assert mu>0
 assert digest(C,R)=='76513661c9dcd24a2665b0aa2130ed9597fd7d8cb2e44e04656d3c84ab6fd668'
 with open('digits.tsv','w') as f:
  for j,q,e,U,s in reversed(trace):
   f.write(f'{j} {q} {e} {s}\n')
 with open('base.tsv','w') as f:
  for p in sorted(C):f.write(f'{p}\t{R[p][1]}\t{R[p][2]}\n')
if __name__=='__main__':
 import sys
 if sys.argv[1:]==['--input']:
  for p,(_,a,b,A,B) in source().items():
   for q in sorted(A.keys()&B.keys()):
    if q>=17: print(p,q,a,b)
 else: main()
