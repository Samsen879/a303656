from hashlib import sha256
from itertools import product
from math import comb,prod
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

def check_derivatives(parent):
 h=tuple(parent[i] for i in free)
 for z in [h]+[add(h,unit(7,i),p**2) for i in range(7)]:
  g,_=graph(z,6)
  for i in range(7):
   vals,_=graph(add(z,unit(7,i),p**3),6)
   D=quo(tuple((v-u)%p**6 for u,v in zip(g,vals)),p**3)
   assert (D[4]-p*(6*D[2]+D[3]))%p**3==0
   assert D[7]==0

def prefix_packet(rec,ds,C,lift,S,b,minor):
 assert tuple(rec[1])==(2,3)
 dims,sec,U=specialize(C,ds,b,minor)
 z=(0,)*7
 S={v:eval_support(A,U,z) for v,A in S.items()}
 out=[{z} for _ in range(11)]
 for v in range(2,11):
  for i,A in S.items():
   if i<=v:out[v]|=mul(out[v-i],A)
 NN=lower(down(out[-1]),dims)
 N=[e for e in NN if max(e)<p]
 assert (len(NN),len(N))==(1517,1515)

 def val(q):
  f,_=lift(sec(q),11)
  return quo(((f[4]-p*(6*f[2]+f[3]))%p**11,f[7]),p**10)

 return packet(val,N),sec

rec,h,y,d,l,m=gate7(1,6,0)
P,g=eighth(rec,h,y,d,l,m)
Q,g9=ninth(rec,g,*zero_plane(cut(P,1,5)))
assert digest(P)=="ab071b66ee3a37205eb77cb3457665efe8fee1151b30fc3d82fe23b9096afa18"
assert digest(Q)=="4c841dfcdd14e6492952cc9af03bdc118899e39a73ef4d5572827fbc2b994fd2"
roots,ell,G,A,_,B=op(Q)
M=translations(g9,B)
parent=fg(rec[0],2)[1]
assert parent==P0[1] and len(roots)==12
check_derivatives(parent)

blocks=[[n9["k_orig"][i]]+list(parent[8*i:8*i+8]) for i in range(4)]
_,H=n9["residual"](blocks,p**2,twist=1,full=True)
assert all(not v[16] for v in H[:3])

D=sha256()
expected={0:2,2:9,5:4,6:3,7:8,8:7}
for e,t in roots:
 ds,C,lift,S=chart10(e,t,ell,G,A,Q,g9,rec,M)
 b,minor=verify(C,ds,t,1)
 D.update((repr((e,t,sorted(C.items())))+"\n").encode())
 R,sec=prefix_packet(rec,ds,C,lift,S,b,minor)
 assert R=={(0,)*18:(expected[e],0)}

 _,hs,J,*_=rec
 q=sec((0,)*18)
 f,_=lift(q)
 W,_=affine(J,[-quo(f,p**9)[j] for j in hs])
 f,x=lift(q,W=W)
 assert tuple(v%p**2 for v in x)==parent
 assert not any(f) and not any(F(x,p**10))
 cols,c=digit(x,10)
 assert c[28]==expected[e] and c[31]==0
 assert all(not v[28] for v in cols)
 assert frame(list(zip(*cols)))[1]([-v for v in c]) is None
 print("branch",e,t,"eleventh veto",c[28])
 if (e,t)==roots[0]:print("original tenth root",x)

assert D.hexdigest()=="1128ffdd0b3358d02016bcba4dd4c2053c5a616cee5647785400dcb0a6f9c8c9"
print("tenth roots",12*p**30,"eleventh roots",0)
