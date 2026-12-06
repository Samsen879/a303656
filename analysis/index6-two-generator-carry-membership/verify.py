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

source=checked("ramified.py",
 "277f20025fb32d7680c535985fa05588c589bcbc7a845840b0ed08a2f75b0d40")
catalog=json.loads(checked("final_cpp_canonical.json",
 "9c630bd0d81a8ca9bcf25b1dc37384b2e4f58d2fcdf0056aee3e14ca3ed4c463"))
ns={"__name__":"frozen"}
exec(source,ns)
p,residual,k=(ns[name] for name in ("p","residual","k"))
seed=tuple(a for row in catalog[6][0] for a in row[1:])
assert seed==(0,1,0,10,0,6,0,3,0,2,0,6,0,6,0,10,
              0,8,0,0,0,7,0,4,0,2,0,7,0,0,0,5)

def F(x,m):
 blocks=[[k[i]]+list(x[8*i:8*i+8]) for i in range(4)]
 return tuple(residual(blocks,m,twist=1))+((x[1]-1)%m,)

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

f=F(seed,p**2)
cols=[quo(tuple((v-u)%p**2 for u,v in
                zip(f,F(add(seed,unit(32,j),p),p**2))),p)
      for j in range(32)]
J=list(zip(*cols))
pivots,solve=frame(J)
regular_rows,_=frame(cols)
free=[i for i in range(32) if i not in pivots]
out=[i for i in range(33) if i not in regular_rows]
assert len(pivots)==29 and free==[28,29,30] and out==[28,29,30,31]
_,regular=frame([[J[i][j] for j in pivots] for i in regular_rows])
base=tuple(a%p**2 for a in add(seed,solve([-v for v in quo(f,p)]),p))
assert not any(F(base,p**2))

def graph(h,L):
 x=list(seed)
 for i,v in zip(free,h):x[i]=v%p**L
 for j in range(1,L):
  q=p**j
  f=F(x,p*q)
  step=regular([-v for v in quo(tuple(f[i] for i in regular_rows),q)])
  for i,v in zip(pivots,step):x[i]=(x[i]+q*v)%p**L
 f=F(x,p**L)
 assert all(not f[i] for i in regular_rows)
 return tuple(f[i] for i in out),tuple(x)

h=tuple(base[i]+p*u for i,u in zip(free,(0,3,0)))
_,parent=graph(h,2)
assert parent==(0,1,0,87,0,72,0,102,0,112,0,39,0,105,0,54,
                0,85,0,66,0,29,0,103,0,112,0,117,0,33,0,82)
assert not any(F(parent,p**2))
h=tuple(parent[i] for i in free)
mod,M=p**2,p**5
base_rows,_=graph(h,5)
assert base_rows[1]==136488

def packet_at(t):
 r,x=graph(add(h,t,p**2),5)
 assert tuple(v%p**2 for v in x)==parent
 assert F(x,M)==tuple(r[out.index(i)] if i in out else 0
                       for i in range(33))
 return quo((r[0],r[3],(r[1]-base_rows[1])%M),p**3),x

def expected(t):
 a,b,_=t
 return tuple(v%mod for v in (10*a+88*a*b,
        6+33*a*a+77*b+22*b*b,10*b+44*a*a+44*b*b))

N=[t for t in product(range(3),repeat=3) if sum(t)<=2]
assert len(N)==10
for t in N:
 r,_=packet_at(t)
 assert r==expected(t)
 # The B and H quadratic terms are multiples of p, so the
 # proposed identity has degree at most two modulo p^2.
 H,T,B=expected(t)
 assert (T-(6+33*H*H-77*B+22*B*B))%mod==0

for t,want in [((0,0,0),(0,6,0)),((0,1,0),(0,105,54))]:
 r,x=packet_at(t)
 assert r==want and not any(F(x,p**2))
 print("original coordinates",t,x)
 print("original packet",F(x,M)[28:32],"normalized H,T,B",r)

for q in (3,5):
 def control(x,y):
  return ((x+q*y)%(q*q),(x*x+2*q*x*y)%(q*q),x*x%(q*q))
 a,b=control(1,0),control(1-q,1)
 assert a[:2]==b[:2]==(1,1) and a[2]!=b[2]
 print("synthetic head-lift control",q,a,b)

