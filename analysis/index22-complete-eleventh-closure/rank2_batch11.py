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

 # Pack the eight nonnegative dot products with room for every sum.
 width=96
 mask=(1<<width)-1
 assert len(N)*(p**11-1)**2<=mask
 tables={}
 for L in (3,5,8,9,10,11):
  mod=p**L
  tables[L]=[(tuple((i,k) for i,k in enumerate(e) if k),word)
             for e,c in terms.items()
             if (word:=sum((v%mod)<<(width*j) for j,v in enumerate(c)))]

 def evaluate(x,L):
  mod=p**L
  ys=quo(tuple((a-b)%mod for a,b in zip(x,h)),p**2)
  bv=[[comb(v,k)%mod for k in range(6)] for v in ys]
  total=0
  for e,c in tables[L]:
   t=1
   for i,k in e:t*=bv[i][k]
   total+=(t%mod)*c
  q=tuple(((total>>(width*j))&mask)%mod for j in range(8))
  y=[None]*32
  for i,v in zip(free,x):y[i]=v%mod
  return q,tuple(y)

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

def check(side,s):
 rec,h,y,d,l,m=gate7(side,(8,6)[side],s)
 P,g=eighth(rec,h,y,d,l,m)
 Q,g9=ninth(rec,g,*zero_plane(cut(P,1,5)))
 roots,ell,G,A,_,B=op(Q)
 M=translations(g9,B)
 parent=fg(rec[0],2)[1]
 assert parent==tuple(a%p**2 for a in add(P0[side],n10["V"],p*s))
 lam=derivative_correction(parent,rec)
 expect=[[8,s],[0,8],[0,0],[0,0]] if side==0 else [
         [6,(s+1)%p],[0,6],[0,0],[0,0]]
 assert lam==expect
 fast=compile_jet(parent)
 D,proof=sha256(),sha256()
 rows=[]

 for e,t in roots:
  n9["graph"]=n10["graph"]=fast
  try:
   ds,C,lift,S=chart10(e,t,ell,G,A,Q,g9,rec,M)
   b,minor=verify(C,ds,t,side)
   D.update((repr((e,t,sorted(C.items())))+"\n").encode())
   hist,sec,N=prefix(ds,C,lift,S,b,minor,lam)
  finally:
   n9["graph"]=n10["graph"]=graph

  assert len(hist)==1,(side,s,e,t,hist)
  carry=next(iter(hist))
  assert carry[0] and carry[1:]==(0,0,0),(side,s,e,t,carry)
  tag=(e,t,sorted(hist),N)
  rows.append(tag)
  proof.update((repr(tag)+"\n").encode())

  if (e,t)==roots[0]:
   q=sec((0,)*(sum(ds)-2))
   f,_=lift(q)
   _,hs,J,*_=rec
   W,_=affine(J,[-quo(f,p**9)[j] for j in hs])
   f,x=lift(q,W=W)
   assert tuple(v%p**2 for v in x)==parent
   assert not any(f) and not any(F(x,p**10))
   cols,c=digit(x,10)
   assert c[28:32]==carry and all(not v[28] for v in cols)
   assert frame(list(zip(*cols)))[1]([-v for v in c]) is None
   if s==1:print("original control",side,x)

 assert len(rows)==12
 assert all(a[0]==b[0] and a[1]+b[1]==p and a[2]==b[2]
            for a,b in zip(rows[::2],rows[1::2]))
 print("parent",side,s,[(e,h[0][0]) for e,_,h,_ in rows[::2]],flush=True)
 return (s,parent,digest(P),digest(Q),D.hexdigest()),proof.hexdigest()

oldpins=("e4d859625b4b03a3bdefe7b0a7489cbf3b2f8964cc8ffa4e2dff807c38b1adb8",
         "a8f71ecf79ee17910f5182e163c4395c947a0fb7e9868657f22ccf19bac42afc")
newpins=("c58920500e314676c144ae77cc420fc77bbb43967d1afa24f8a60a7a4cdd8db9",
         "8de48739c700fc4715023e8c65e688ead8f0a9afa66ea3e9b2af87e8ffed7c6c")
for side in ((int(argv[3]),) if len(argv)>3 else (0,1)):
 old,new=sha256(),sha256()
 for s in range(p):
  row,proof=check(side,s)
  old.update((repr(row)+"\n").encode())
  new.update((repr(row+(proof,))+"\n").encode())
 assert old.hexdigest()==oldpins[side]
 assert new.hexdigest()==newpins[side]
 print("closed",side,11,132,new.hexdigest(),flush=True)
