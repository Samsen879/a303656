from hashlib import sha256
from itertools import product
from math import comb, prod
from pathlib import Path
from sys import argv

def pinned(path,want):
 s=Path(path).read_text().rstrip()
 assert sha256(s.encode()).hexdigest()==want
 return s

s9=pinned(argv[1],"76eecfb4f2de3eca21a876c494170215158b5ff93140f686c357de6493c63806")
s10=pinned(argv[2],"cf1c6f23ddaa30981dcbf29341f8ebf29ac65215a5d1eaa859133aab26299273")
n9={"__name__":"frozen_ninth"}
exec(s9.split("ledger=sha256()")[0],n9)
n10={"__name__":"frozen_tenth","sha256":sha256,
     "product":product,"prod":prod,"comb":comb}
for name in ("p F frame affine unit add dot quo graph free digit Z fg lin nodes "
             "packet Nvalue gate7 eighth zero_plane cut ninth op kform").split():
 n10[name]=n9[name]
body=s10[s10.index("def zsum"):s10.index("\nseen=set()")]
old_return="return ds,len(hn),len(nn),packet(val,nn),lift"
assert body.count(old_return)==1
exec(body.replace(old_return,"return ds,packet(val,nn),lift,S"),n10)
for name in ("p F frame affine unit add dot quo graph free digit Z fg lin "
             "packet Nvalue gate7 eighth zero_plane cut ninth op translations "
             "chart10 verify mul down lower digest P0").split():
 globals()[name]=n10[name]

def eval_support(poly,S,z):
 R={z}
 for powers in poly:
  X={z}
  for A,k in zip(S,powers):
   for _ in range(k):X=mul(X,A)
  R|=X
 return down(R)

def specialize(C,ds,b,minor):
 # The last group is reserved for weight-eight digits.
 dims=ds[:3]+(3,5,5,5)
 z=(0,)*len(dims)
 j=next(i+1 for i,d in enumerate(minor) if d)
 p0,p1=5,5+j
 keep=[i for i in range(sum(ds)) if i not in (p0,p1)]
 C0={e:(v[0],) for e,v in C.items() if v[0]}
 C1={e:(v[1],) for e,v in C.items() if v[1]}
 del C1[unit(sum(ds),p0)]
 inv=pow(b[0],-1,p)
 slope=-minor[j-1]*inv%p

 def section(q):
  u=[0]*sum(ds)
  for i,w in zip(keep,q):u[i]=w
  u[p0]=-inv*Nvalue(C1,u,1)[0]
  u[p1]=-pow(slope,-1,p)*Nvalue(C0,u,1)[0]
  u[p0]=-inv*Nvalue(C1,u,1)[0]
  return tuple(u)

 T=[{z} for _ in range(sum(ds))]
 for k,i in enumerate(keep):
  g=next(g for g in range(len(dims)) if k<sum(dims[:g+1]))
  T[i].add(unit(len(dims),g))
 T[p0]=eval_support(C1,T,z)
 T[p1]=eval_support(C0,T,z)
 T[p0]=eval_support(C1,T,z)
 groups=[]
 for d in ds:
  groups.append(set.union(*T[:d]) if d else {z})
  T=T[d:]
 return dims[:-1],section,groups

def derivative_correction(parent,rec):
 h=tuple(parent[i] for i in free)
 assert tuple(rec[1])==(2,3)

 def derivative(z):
  g,_=graph(z,6)
  D=[]
  for i in range(7):
   f,_=graph(add(z,unit(7,i),p**3),6)
   D.append(quo(tuple((v-u)%p**6 for u,v in zip(g,f)),p**3))
  return D

 _,solve=frame(list(zip(*rec[2])))
 D=derivative(h)
 lam=[solve(quo(tuple(v[j] for v in D),p**2)) for j in (4,5,6,7)]
 assert all(v is not None for v in lam)
 for z in [h]+[add(h,unit(7,i),p**2) for i in range(7)]:
  for e in derivative(z):
   assert all((e[j]-p*dot(v,e[2:4]))%p**3==0
              for j,v in zip((4,5,6,7),lam))
 return lam

def compile_jet(parent):
 h=tuple(parent[i] for i in free)
 N=n9["nodes"]((1,)*7,5)
 assert len(N)==792
 vals={e:graph(add(h,e,p**2),11)[0] for e in N}
 terms={}
 for e in N:
  c=[0]*8
  for q in product(*(range(k+1) for k in e)):
   a=(-1)**(sum(e)-sum(q))*prod(comb(i,j) for i,j in zip(e,q))
   for j,v in enumerate(vals[q]):c[j]+=a*v
  terms[e]=tuple(v%p**11 for v in c)
 tables={}
 for L in (3,5,8,9,10,11):
  tables[L]=[(tuple((i,k) for i,k in enumerate(e) if k),c0)
             for e,c in terms.items()
             if any(c0:=tuple(v%p**L for v in c))]

 def evaluate(x,L):
  ys=quo(tuple((a-b)%p**L for a,b in zip(x,h)),p**2)
  bv=[[comb(v,k)%p**L for k in range(6)] for v in ys]
  q=[0]*8
  for e,c in tables[L]:
   t=prod(bv[i][k] for i,k in e)
   for j,v in enumerate(c):q[j]+=t*v
  y=[None]*32
  for i,v in zip(free,x):y[i]=v%p**L
  return tuple(v%p**L for v in q),tuple(y)

 return evaluate

def prefix(ds,C,lift,S,b,minor,lam):
 dims,sec,U=specialize(C,ds,b,minor)
 z=(0,)*7
 S={j:eval_support(A,U,z) for j,A in S.items()}
 D=[{z} for _ in range(11)]
 for k in range(2,11):
  for j,A in S.items():
   if j<=k:D[k]|=mul(D[k-j],A)
 N=[e for e in lower(down(D[-1]),dims) if max(e)<p]

 def value(q):
  f,_=lift(sec(q),11)
  return quo(tuple((f[j]-p*dot(v,f[2:4]))%p**11
                   for j,v in zip((4,5,6,7),lam)),p**10)

 return {value(q) for q in N},sec,len(N)

for side,s in product((0,1),range(p)):
 r=gate7(side,(8,6)[side],s)[0]
 parent=fg(r[0],2)[1]
 want=[[8,s],[0,8],[0,0],[0,0]] if side==0 else [
       [6,(s+1)%p],[0,6],[0,0],[0,0]]
 assert derivative_correction(parent,r)==want
print("derivative parents",22)

rec,h,y,d,l,m=gate7(0,8,0)
P,g=eighth(rec,h,y,d,l,m)
Q,g9=ninth(rec,g,*zero_plane(cut(P,1,5)))
roots,ell,G,A,_,B=op(Q)
M=translations(g9,B)
parent=fg(rec[0],2)[1]
assert parent==P0[0] and len(roots)==12
assert digest(P)=="f1c4968417310affdac0c4633db9185609efb935c31f15767a458a6defcda003"
assert digest(Q)=="964c1781212cdc736f52c7ff1cdb6b0e89daa117ebc3dfd793121230b655d62f"
lam=[[8,0],[0,8],[0,0],[0,0]]
fast=compile_jet(parent)
D=sha256()

for e,t in roots:
 n9["graph"]=n10["graph"]=fast
 try:
  ds,C,lift,S=chart10(e,t,ell,G,A,Q,g9,rec,M)
  b,minor=verify(C,ds,t,0)
  D.update((repr((e,t,sorted(C.items())))+"\n").encode())
  hist,sec,N=prefix(ds,C,lift,S,b,minor,lam)
 finally:
  n9["graph"]=n10["graph"]=graph

 expected={1:7,2:4,4:5,5:8,9:3,10:6}[e]
 assert hist=={(expected,0,0,0)}
 assert N==(1490 if (e,t) in ((4,2),(10,9)) else 1515)
 q=sec((0,)*18)
 f,_=lift(q)
 _,hs,J,*_=rec
 W,_=affine(J,[-quo(f,p**9)[j] for j in hs])
 f,x=lift(q,W=W)
 assert not any(f) and not any(F(x,p**10))
 assert tuple(v%p**2 for v in x)==parent
 cols,c=digit(x,10)
 assert c[28]==expected and not any(c[29:32])
 assert all(not v[28] for v in cols)
 assert frame(list(zip(*cols)))[1]([-v for v in c]) is None
 print("branch",e,t,"row-28 carry",c[28])
 if (e,t)==roots[0]:print("original tenth root",x)

assert D.hexdigest()=="59437de679b0896080fde1663bcd14f7cbaec03ca44bac74f40f0fa3b9fd4789"
print("tenth roots",12*p**30,"eleventh roots",0)
