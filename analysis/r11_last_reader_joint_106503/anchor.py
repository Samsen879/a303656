from fractions import Fraction as F
from functools import cache
from collections import defaultdict
from math import gcd,lcm,isqrt
from itertools import product

T=10**12
W=(7,11,23,43,67,79,131)
HARD={0,6,8,9,12,14,15,16}
A=((7,19,163),(11,151,251,2251),(23,67),(307,))
Q=(3,5,11,17)
def up(a,b):
 return -(-a//b)
def read_base():
 with open('base.tsv') as f:
  R={p:(a,b) for p,a,b in (map(int,s.split()) for s in f)}
 for p in W:
  h=[]
  for z in (9,5**18):
   i,x=1,z%p
   while x!=1:i,x=i+1,x*z%p
   h.append(i)
  R[p]=tuple(h)
 return R
@cache
def primitive(p):
 z=p-1;D=[]
 for d in range(2,isqrt(z)+1):
  if z%d:continue
  D.append(d)
  while z%d==0:z//=d
 if z>1:D.append(z)
 return next(k for k in range(2,p) if all(pow(k,(p-1)//d,p)!=1 for d in D))
@cache
def cycle(z,p,n):
 A=[];x=1
 for _ in range(n):A.append(x);x=x*z%p
 assert x==1
 return A
@cache
def setup(p,a,b,g):
 a//=g;h=gcd(a,b);L=lcm(a,b)
 A,B=a//h,b//h
 r=pow(B,-1,A) if A>1 else 0
 s=(1-B*r)//A
 u=pow(primitive(p),(p-1)//L,p)
 X=cycle(pow(u,r*B,p),p,L)
 Y=cycle(pow(u,-s*A,p),p,L)
 keys=[pow(t,h,p) for t in range(p)]
 return h,X,Y,keys
def bins(p,a,b,c,d,g):
 h,X,Y,keys=setup(p,a,b,g)
 u=pow(3,c,p);v=pow(5,d,p)
 YY=[v*y%p for y in Y]
 out=[]
 for r in range(g):
  D=defaultdict(int)
  for x,y in zip(X,YY):
   k=keys[(u*x+y)%p]
   D[k]+=1 if k else h
  out.append(D);u=u*9%p
 return out

def exact(p,a,b,c,d,g,weights):
 D=bins(p,a,b,c,d,g);K=set().union(*D)
 return [max(sum(w*H.get(k,0) for w,H in zip(W,D)) for k in K) for W in weights]

def masks(p,c,d,U,V):
 D=defaultdict(int)
 for x,y in product(range(U),range(V)):
  t=(pow(3,c+2*x,p)+pow(5,d+18*y,p))%p
  D[t]|=1<<(x*V+y)
 return list(D.values())+[0]

def union_beta(R,G,c,d,E=None):
 if len(G)==1 and E is not None:
  p=G[0];a,b=R[p];g=gcd(a,9)
  weights=[sum(x%g==r for x in E) for r in range(g)]
  u=exact(p,a,b,c,d,g,[weights])[0]
  return 1-F(u,len(E)*(a//g)*b)
 if G==A[1] or len(G)==1:
  return 1-sum(F(exact(p,*R[p],c,d,1,[[1]])[0],R[p][0]*R[p][1]) for p in G)
 U=lcm(*(R[p][0] for p in G));V=lcm(*(R[p][1] for p in G))
 B=max((x|y|z).bit_count() for x,y,z in product(*([masks(p,c,d,U,V) for p in G]+[[0]]*(3-len(G)))))
 return 1-F(B,U*V)

@cache
def jac(p,a,b):
 m,n=(p-1)//a,(p-1)//b;g=gcd(m,n)
 D=m+n+g-3+(m*n-m-n-g+2)*(isqrt(p-1)+1)
 return max(0,up(p-2-D,m*n)),min(a,b,(p-2+D)//(m*n))

def upper(p,a,b,c,d,g,weights):
 A=a//g;h=gcd(A,b);L=lcm(A,b)
 z=pow(-pow(3,c,p)*pow(5,-d,p),L,p)
 h9=pow(9,L,p);Z=[]
 for r in range(g):
  Z.append(h if z==1 else 0);z=z*h9%p
 lo,hi=jac(p,A,b);_,full=jac(p,a,b)
 result=[]
 for W in weights:
  remain=full-g*lo
  assert remain>=0
  s=lo*sum(W)
  for w in sorted(W,reverse=True):
   j=min(hi-lo,remain);remain-=j;s+=w*j
  result.append(max(s,sum(w*z for w,z in zip(W,Z))))
 return result

def domains(c,d):
 E=set()
 for r in range(3):
  I={x for x in range(9) if x%3!=r and x!=(4+2*d)%9}
  for j in range(-1,9):
   D=I-{j}
   if (c,d,r)==(1,6,0):
    D={2:{1,5,8},5:{1,2,7,8},8:{1,2,5}}.get(j,D)
   assert all(x%3!=r and x!=j for x in D)
   cut=12000 if (c,d,r,j) in [(1,6,0,2),(1,6,0,5)] else 6000
   E.add((tuple(sorted(D)),cut))
 assert len(E)==19
 return sorted(E)

def ledger(R,c,d,Ecut):
 out=[]
 for E,cut in Ecut:
  G=A if E is None else ((163,),)+A[1:]
  B=tuple(union_beta(R,g,c,d,E) for g in G)
  prod=B[0]*B[1]*B[2]*B[3]
  assert all(x>0 for x in B)
  mask={p:sum(1<<j for j,q in enumerate(Q) if lcm(*R[p])%q==0) for p in R}
  odds=[]
  for m in range(16):
   x=F(1)
   for j in range(4):
    if not (m>>j)&1:x*=B[j]
   odds.append(x)
  out.append((up((1-prod).numerator*T,(1-prod).denominator),odds,prod))
 vals=[x[0] for x in out]; norm=[0]*len(out)
 for p,(a,b) in R.items():
  if p in {7,19,163,11,151,251,2251,23,67,307}:continue
  tag=mask[p];g=gcd(a,9) if Ecut[0][0] is not None else 1
  Ds=[len(E) if E is not None else 1 for E,_ in Ecut]
  W=[[sum(x%g==r for x in E) for r in range(g)] if E is not None else [1] for E,_ in Ecut]
  small=[j for j,(_,cut) in enumerate(Ecut) if p<=cut]
  big=[j for j,(_,cut) in enumerate(Ecut) if p>cut]
  for idx,op in ((small,exact),(big,upper)):
   if not idx:continue
   H=op(p,a,b,c,d,g,[W[j] for j in idx])
   for j,k in zip(idx,H):
    o,pr=out[j][1][tag],out[j][2]
    n=T*k*o.numerator;den=Ds[j]*(a//g)*b*o.denominator
    vals[j]+=up(n,den)
    norm[j]+=up(n*pr.denominator,den*pr.numerator)
 return [(E,cut,v,n,F(1 if E is None else len(E),1 if E is None else 9)*F(T-v,T))
  for (E,cut),v,n in zip(Ecut,vals,norm)]

def check_domains():
 num=0
 for d in HARD:
  c=1; E=domains(c,d)
  x7={(pow(3,c+2*x,7)+pow(5,d,7))%7:x for x in range(3)}
  x19={(pow(3,c+2*x,19)+pow(5,d,19))%19:x for x in range(9)}
  assert len(x7)==3 and len(x19)==9
  for t7,t19 in product(range(7),range(19)):
   r=x7.get(t7,0);j=x19.get(t19,-1)
   I={x for x in range(9) if x%3!=r and x!=(4+2*d)%9}
   D=I-{j}
   if d==6 and r==0:
    D={2:{1,5,8},5:{1,2,7,8},8:{1,2,5}}.get(j,D)
   assert any(tuple(sorted(D))==E0 for E0,_ in E)
   assert all((pow(3,c+2*x,7)+pow(5,d,7))%7!=t7
           and (pow(3,c+2*x,19)+pow(5,d,19))%19!=t19 for x in D)
   num+=1
 return num

def main():
 R=read_base()
 assert len(R)==9819
 for q,G in zip(Q,A):
  for p in G:
   for i in R[p]:
    while i%q==0:i//=q
    assert i==1
 assert R[7]==(3,1) and R[19]==(9,1)
 print('phase domain physical targets:',check_domains(),flush=True)
 A0=[];A1=[]
 for c,d in product(range(2),range(18)):
  J=ledger(R,c,d,[(None,6000)])
  assert (J[0][2]>=T)==(c==1 and d in HARD)
  if J[0][2]<T:
   A0+=J;A1+=J
   continue
  E=domains(c,d);J=ledger(R,c,d,E)
  A0+=J
  K=ledger(R,c,d,[(U,12000) for U,_ in E]) if d in (0,6) else J
  A1+=K
 a,b=[min(U,key=lambda x:x[-1]) for U in (A0,A1)]
 print('minimum',a,b,flush=True)
 assert a[-1]==F(874050643,2250000000000)
 assert b[-1]==F(5990395697,2250000000000)
if __name__=='__main__':main()
