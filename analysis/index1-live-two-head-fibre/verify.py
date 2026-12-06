from hashlib import sha256
from itertools import product
from pathlib import Path
from sys import argv
import json

path=Path(argv[1])
def checked(name,want):
 data=(path/name).read_bytes()
 assert sha256(data).hexdigest()==want
 return data

ns={"__name__":"frozen"}
exec(checked("ramified.py",
 "277f20025fb32d7680c535985fa05588c589bcbc7a845840b0ed08a2f75b0d40"),ns)
catalog=json.loads(checked("final_cpp_canonical.json",
 "9c630bd0d81a8ca9bcf25b1dc37384b2e4f58d2fcdf0056aee3e14ca3ed4c463"))
p,residual,k=(ns[name] for name in ("p","residual","k"))
seed=tuple(v for row in catalog[1][0] for v in row[1:])
assert seed==(0,0,1,0,2,6,0,0,8,4,1,7,8,2,0,0,
              7,4,5,6,1,3,0,0,4,7,2,4,0,8,0,0)

def F(x,m):
 blocks=[[k[i]]+list(x[8*i:8*i+8]) for i in range(4)]
 return tuple(residual(blocks,m,twist=1))+((x[2]-1)%m,)

def unit(n,j):
 return tuple(int(i==j) for i in range(n))

def add(a,b,c):
 return tuple(x+c*y for x,y in zip(a,b))

def quo(v,q):
 assert all(a%q==0 for a in v)
 return tuple(a//q for a in v)

def frame(A):
 n,m=len(A[0]),len(A)
 R=[list(row)+[int(i==j) for j in range(m)] for i,row in enumerate(A)]
 pivots=[]
 for j in range(n):
  i=len(pivots)
  t=next((t for t in range(i,m) if R[t][j]%p),None)
  if t is None:continue
  R[i],R[t]=R[t],R[i]
  a=pow(R[i][j],-1,p)
  R[i]=[a*x%p for x in R[i]]
  for t,row in enumerate(R):
   if t!=i and row[j]%p:
    R[t]=[(x-row[j]*y)%p for x,y in zip(row,R[i])]
  pivots.append(j)
 def solve(b):
  c=[sum(x*y for x,y in zip(row[n:],b))%p for row in R]
  if any(c[len(pivots):]):return None
  z=[0]*n
  for j,a in zip(pivots,c):z[j]=a
  return z
 return pivots,solve

def digit(x,L):
 q=p**L
 f=F(x,p*q)
 cols=[quo(tuple((v-u)%(p*q) for u,v in
                zip(f,F(add(x,unit(32,j),q),p*q))),q)
       for j in range(32)]
 return cols,quo(f,q)

cols,_=digit(seed,1)
J=list(zip(*cols))
pivots,_=frame(J)
regular_rows,_=frame(cols)
free=[j for j in range(32) if j not in pivots]
out=[j for j in range(33) if j not in regular_rows]
assert len(pivots)==27 and free==[27,28,29,30,31]
assert out==[14,15,28,29,30,31]
_,regular=frame([[J[i][j] for j in pivots] for i in regular_rows])

def graph(h,L):
 x=list(seed)
 for j,v in zip(free,h):x[j]=v%p**L
 for d in range(1,L):
  q=p**d
  f=F(x,p*q)
  step=regular([-v for v in quo(tuple(f[i] for i in regular_rows),q)])
  for j,v in zip(pivots,step):x[j]=(x[j]+q*v)%p**L
 f=F(x,p**L)
 assert all(not f[i] for i in regular_rows)
 return tuple(f[i] for i in out),tuple(x)

h2=(114,0,41,33,44)
assert graph(h2,2)[1]==(
 110,66,1,77,35,17,66,33,85,70,78,29,107,57,22,11,
 62,59,49,105,45,102,33,77,26,62,35,114,0,41,33,44)
h3=add(h2,(0,2,3,8,6),p**2)
f,parent=graph(h3,3)
assert not any(f) and not any(F(parent,p**3))
assert parent==(
 1320,1155,1,198,1124,380,913,880,932,1159,1046,29,712,662,869,253,
 1030,543,775,831,408,707,1001,440,510,62,519,114,242,404,1001,770)

def packet(u):
 f,x=graph(add(h3,u,p**3),8)
 return quo(f[:2],p**6)+quo(f[2:],p**7),x

def leading(u):
 x,y,r,s,t=u
 X=x-2*r-7*s-t
 Y=y-7*r-4*s-t
 return tuple(v%p for v in (
     4+2*X+2*Y+X*X+7*X*Y+10*Y*Y+6*r+9*t,
     8*((X+5*Y)**2-1),4,0,0,0))

nodes=[u for u in product(range(3),repeat=5) if sum(u)<=2]
assert len(nodes)==21
for u in nodes:
 R,_=packet(u)
 assert tuple(v%p for v in R)==leading(u)

K=(2,7,1,0,0)
def control(X,good):
 u=(X,0,0,0,0)
 u=add(u,K,-pow(6,-1,p)*leading(u)[0]%p)
 f,_=packet(u)
 assert f[0]%p==0 and f[1]%p==(0 if good else 3)
 n=2 if good else 1
 D=[]
 for i in range(5):
  g,_=packet(add(u,unit(5,i),p))
  D.append(quo(tuple((v-w)%p**2
                     for v,w in zip(g[:n],f[:n])),p))
 piv,solve=frame(list(zip(*D)))
 assert len(piv)==n
 u=add(u,solve([-v for v in quo(f[:n],p)]),p)
 f,x=packet(u)
 assert tuple(v%p**3 for v in x)==parent
 assert not any(F(x,p**6)) and f[0]==0
 if good:
  assert f==(0,0,4,0,0,0) and not any(F(x,p**7))
  cols,c=digit(x,7)
  assert c[28]==4
 else:
  assert f[1]%p==3
  cols,c=digit(x,6)
  assert c[15]==3
 assert frame(list(zip(*cols)))[1]([-v for v in c]) is None
 print("control",X,"heads",f[:2],"original coordinates",x)

for X,good in ((1,True),(10,True),(0,False)):
 control(X,good)
print("counts at levels 6, 7, 8",p**15,22*p**17,0)

