from math import gcd,isqrt
from collections import Counter,defaultdict
from sympy.ntheory.residue_ntheory import sqrt_mod
R=325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M=1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
def pell(e,n):
 a,b=1,0; x,y=39480499%n,2496966%n
 while e:
  if e&1:a,b=(a*x+250*b*y)%n,(a*y+b*x)%n
  x,y=(x*x+250*y*y)%n,2*x*y%n
  e//=2
 return a,b
p,k,L=2959609,36906,123317
assert all(p%i for i in range(2,isqrt(p)+1))
assert 1005779**2%p==250
assert (39480499+2496966*1005779)%p==37883
from sympy import factorint
assert pell(2*M*L,p)==(1,0) and all(pell(2*M*L//i,p)!=(1,0) for i in factorint(L))
assert pell(2*M*L//8,p)==(1,0) and pell(2*M,p)!=(1,0)
assert pell(2*M*p*L,p*p)==(1,0)
for z,u in [(k,2332954),(48020,1027370)]:
 w=pell(2*(R+M*z),p*p)[1]*pow(3,-1,p*p)%(p*p)
 assert (1+30*w*w)%(p*p)==u*p
u=(p-1)//8
phase=[pell(2*(R+M*k)//(2**j),p) for j in range(4)]
assert phase==[(1774011,1369153),(972238,2587014),(2701759,1290963),(1537653,1331793)]
tests=[(pow(y,2*u,p),pow(w,2*u,p)) for y,w in phase]
assert tests[:3]==[(1,1)]*3 and tests[-1]==(1081532,1878077)
assert all(t*t%p==p-1 for t in tests[-1])
print('A control passes',flush=True)
X=15000000
prime=bytearray(b'\1')*(X+1);prime[0:2]=b'\0\0'
for k in range(2,isqrt(X)+1):
 if prime[k]:prime[k*k::k]=b'\0'*((X-k*k)//k+1)
small=[k for k in range(2,isqrt(X)+1) if prime[k]]
def ordp(g,p):
 n=p-1; f=[]
 for d in small:
  if d*d>n:break
  if n%d==0:
   f.append(d)
   while n%d==0:n//=d
 if n>1:f.append(n)
 o=p-1
 for d in f:
  while o%d==0 and pow(g,o//d,p)==1:o//=d
 return o
ret=targets=0;hits=Counter();ps=defaultdict(set);relaxed=set()
for p in range(17,X+1,8):
 if not prime[p]:continue
 u=(p-1)//((p-1)&-(p-1))
 if pow(2,2*u,p)!=1 or pow(250,(p-1)//2,p)!=1:continue
 ret+=1; rr=sqrt_mod(250,p);g=(39480499+2496966*rr)%p
 phases=set()
 for a in (74,14):
  y=sqrt_mod(-a,p); j=sqrt_mod(-a-1,p)
  if y is None or j is None:continue
  phases.update((b*y+c*j)%p for b in (1,-1) for c in (1,-1))
 if not phases:continue
 o=ordp(g,p)
 inds=[o//gcd(o,2*M//2**d) for d in range(4)]
 offs=[pow(g,2*R//2**d,p) for d in range(4)]
 invs=[pow(x,-1,p) for x in offs]
 inv2=pow(2,-1,p); inv2r=pow(2*rr,-1,p)
 def explore(b,d,strict,seed):
  if strict and pow(b*invs[d]%p,inds[d],p)!=1:return
  if not d and strict:
   global targets
   targets+=1
  a=pow(b,-1,p)
  if pow((b+a)*inv2%p,2*u,p)!=1 or pow((b-a)*inv2r%p,2*u,p)!=1:return
  if strict:
   hits[d]+=1;ps[d].add(p)
  elif d==3:
   relaxed.add((p,seed))
  if d<3:
   c=sqrt_mod(b,p)
   if c is not None:
    explore(c,d+1,strict,seed)
    explore(-c%p,d+1,strict,seed)
 for b in phases:
  if pow(b*invs[0]%p,inds[0],p)==1:
   explore(b,0,True,b)
   explore(b,0,False,b)
print(ret,targets,dict(hits),{d:sorted(v) for d,v in ps.items()},sorted(relaxed),flush=True)
assert (ret,targets)==(40247,523)
assert [hits[i] for i in range(4)]==[30,10,4,0]
assert [len(ps[i]) for i in range(4)]==[15,5,2,0]
assert ps[2]=={2959609,6039289}
assert len(relaxed)==2 and {p for p,b in relaxed}=={6039289}
