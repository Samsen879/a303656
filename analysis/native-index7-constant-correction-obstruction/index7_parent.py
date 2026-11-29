from hashlib import sha256
from pathlib import Path
from sys import argv
from itertools import product
from math import comb, prod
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
p,residual,k_orig=(ns[k] for k in ("p","residual","k"))
seed=tuple(a for row in catalog[7][0] for a in row[1:])
assert seed==(0,1,4,6,1,5,0,0,5,8,8,9,8,4,0,0,
              3,7,1,10,10,9,0,0,5,2,10,9,6,3,0,0)

def F(x,m):
 blocks=[[k_orig[i]]+list(x[8*i:8*i+8]) for i in range(4)]
 return tuple(residual(blocks,m,twist=1))+((x[1]-1)%m,)

def unit(n,j):
 return tuple(int(i==j) for i in range(n))

def add(a,b,c):
 return tuple(x+c*y for x,y in zip(a,b))

def dot(a,b):
 return sum(x*y for x,y in zip(a,b))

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
  c=[dot(row[n:],b)%p for row in R]
  if any(c[len(pivots):]):return None
  z=[0]*n
  for j,v in zip(pivots,c):z[j]=v
  return z

 return pivots,solve

def digit(x,k):
 q=p**k
 f=F(x,p*q)
 return [quo(tuple((v-u)%(p*q) for u,v in
                   zip(f,F(add(x,unit(32,j),q),p*q))),q)
         for j in range(32)],quo(f,q)

cols,c=digit(seed,1)
J=list(zip(*cols))
piv,sol=frame(J)
rows,_=frame(cols)
free=[i for i in range(32) if i not in piv]
out=[i for i in range(33) if i not in rows]
_,regular=frame([[J[i][j] for j in piv] for i in rows])
base=tuple(a%p**2 for a in add(seed,sol([-v for v in c]),p))
assert not any(F(base,p**2))
assert len(piv)==27 and free==[27,28,29,30,31]
assert out==[14,15,28,29,30,31]

def graph(h,k):
 x=list(seed)
 for j,a in zip(free,h):x[j]=a%p**k
 for d in range(1,k):
  q=p**d
  f=F(x,p*q)
  step=regular([-v for v in quo(tuple(f[i] for i in rows),q)])
  for i,v in zip(piv,step):x[i]=(x[i]+q*v)%p**k
 f=F(x,p**k)
 assert all(not f[i] for i in rows)
 return tuple(f[i] for i in out),tuple(x)

h=tuple(base[i]+p*u for i,u in zip(free,(10,2,10,0,0)))
_,parent=graph(h,2)
assert not any(F(parent,p**2))
h=tuple(parent[i] for i in free)

def check(fun,want,n,m):
 N=[e for e in product(range(3),repeat=n) if sum(e)<=2]
 V={e:fun(e) for e in N}
 W={e:want(e) for e in N}
 for e in N:
  c=[0]*m
  for f in product(*(range(i+1) for i in e)):
   w=(-1)**(sum(e)-sum(f))*prod(comb(i,j) for i,j in zip(e,f))
   for j in range(m):c[j]+=w*(V[f][j]-W[f][j])
  assert all(v%p==0 for v in c)

L=(2,2,3,6,1)
a=(3,1,8,9,10)

def fifth_packet(t):
 f,_=graph(add(h,t,p**2),5)
 return quo(f[:1],p**3)+quo(f[1:],p**4)

check(fifth_packet,
      lambda t:(2+dot(L,t),10+dot(a,t)+7*dot(L,t)**2,0,0,0,0),5,6)

def drow(x,r):
 f,_=graph(x,6)
 return tuple(((graph(add(x,unit(5,i),p**3),6)[0][r]-f[r])%p**6)//p**3
              for i in range(5))

u,v=map(lambda x:[drow(x,j) for j in range(6)],
        (h,add(h,unit(5,0),p**2)))
assert tuple(i//p%p for i in u[0])==L
assert all(not i%p**2 for w in (u,v) for r in w[1:] for i in r)
assert all((i-j)%p**2==0 for i,j in zip(u[0],v[0]))
assert all((i-j)%p**3==0 for r,s in zip(u[2:],v[2:]) for i,j in zip(r,s))
assert tuple((j-i)%p**3//p**2 for i,j in zip(u[1],v[1]))==(1,1,7,3,6)

pivot,solve=frame([L,a])
assert pivot==[0,1]
u=solve([-2,-5])
K=[add(solve([-L[j],-a[j]]),unit(5,j),1) for j in (2,3,4)]

def sec(t):
 return tuple(v+dot(w,t) for v,w in zip(u,zip(*K)))

def tail(t):
 f,_=graph(add(h,sec(t),p**2),6)
 return quo(f[2:],p**5)

check(tail,lambda t:(4*t[2]*(t[2]+2),0,0,0),3,4)

def control(w):
 t=sec((0,0,w))
 v=add(h,t,p**2)
 f,_=graph(v,6)
 c=-quo(f[:1],p**4)[0]
 r=solve([c,-quo(f[1:2],p**5)[0]-14*dot(L,t)*c])
 assert r is not None
 v=add(v,r,p**3)
 f,_=graph(v,6)
 x=add(v,unit(5,0),-pow(L[0],-1,p)*quo(f[:1],p**5)[0]*p**4)
 f,y=graph(x,6)
 assert not any(F(y,p**5))
 assert tuple(i%p**2 for i in y)==parent
 if w in (0,9):
  assert not any(f) and not any(F(y,p**6))
  print("p6 root",w,y)
 else:
  y=tuple(v%p**5 for v in y)
  cols,c=digit(y,5)
  assert c[28]==1
  assert frame(list(zip(*cols)))[1]([-v for v in c]) is None
  print("rejected p5 root",w,y,"row-28 carry",c[28])

for w in (0,9,1):control(w)
print("literal parent",parent)
print("counts p3 p4 p5 p6",p**5,p**9,p**12,2*p**14)
