from hashlib import sha256
from pathlib import Path
from sys import argv
from itertools import product
from math import comb, prod

src=Path(argv[1]).read_text().rstrip()
assert sha256(src.encode()).hexdigest()==(
 "7ac4a8af1ebb09aaf4b2278fdf015dfe6700be94036a461eafc1958addaaea92")
ns={"__name__":"frozen"}
exec(src.split("\nzero = (0,)*5")[0],ns)
start=src.index("def old_parent(")
end=src.index("\nfor x,m,e,s",start)
exec(src[start:end],ns)
p,F,frame,digit,graph0,free,y,old_parent=(
 ns[k] for k in ("p","F","frame","digit","graph0","free","y","old_parent"))

z0=(0,)*5
a0=old_parent(1,0,0,0)
assert a0==(21,2,10,0,0)
_,parent=graph0(a0,z0,2)
assert parent==(77,1,81,116,1,38,33,0,104,41,96,20,96,70,11,0,
 113,106,23,109,98,53,99,0,82,35,43,119,28,113,0,0)
assert not any(F(parent,p**2))
for s in range(p):
 assert ns["graph"](s,z0,2)[1]!=parent

def unit(n,j):
 return tuple(int(i==j) for i in range(n))

def add(a,b,c=1):
 return tuple(x+c*y for x,y in zip(a,b))

def dot(a,b):
 return sum(x*y for x,y in zip(a,b))

def quo(v,q):
 assert all(a%q==0 for a in v)
 return tuple(a//q for a in v)

offset=quo(tuple(parent[i]-y[i]-p*a for i,a in zip(free,a0)),p*p)
assert offset==(-1,0,0,0,0)

def G(t,L):
 return graph0(a0,add(t,offset),L)

def coeff_check(fun,want,n,d,mod):
 N=[e for e in product(range(d+1),repeat=n) if sum(e)<=d]
 D={e:add(fun(e),want(e),-1) for e in N}
 for e in N:
  c=(0,)*len(D[e])
  for f in product(*(range(k+1) for k in e)):
   a=(-1)**(sum(e)-sum(f))*prod(comb(i,j) for i,j in zip(e,f))
   c=add(c,D[f],a)
  assert all(v%mod==0 for v in c)

L=(2,2,3,6,1)
a=(3,1,8,9,10)

def fifth(t):
 f,_=G(t,5)
 return quo(f[:1],p**3)+quo(f[1:],p**4)

coeff_check(fifth,
 lambda t:(2+dot(L,t),10+dot(a,t)+7*dot(L,t)**2,0,0,0,0),
 5,2,p)

def third_difference(j):
 vals=[]
 for k in range(4):
  f,_=G(add(z0,unit(5,j),k),6)
  g=quo(f[:1],p**3)[0]
  q=quo(f[1:2],p**4)[0]
  vals.append((q-7*g*g)%p**2)
 return sum(a*b for a,b in zip((-1,3,-3,1),vals))%p**2

d=[third_difference(j) for j in (0,2)]
assert d==[11,33]
assert [u//p*pow(6*L[j]**3,-1,p)%p
        for j,u in zip((0,2),d)]==[3,10]

piv,solve=frame([L,a])
assert piv==[0,1]
base=solve([-2,-5])
K=[add(solve([-L[j],-a[j]]),unit(5,j)) for j in (2,3,4)]

def sec(v,k,w):
 return add(add(add(base,K[0],v),K[1],k),K[2],w)

coeff_check(lambda q:quo(G(sec(*q),6)[0][2:],p**5),
            lambda q:(4*q[2]*(q[2]+2),0,0,0),3,2,p)

# A p^2 step in t is a p^4 step in the physical free coordinates.
for e in [z0]+[unit(5,j) for j in range(5)]:
 f=G(e,8)[0][3]
 for j in range(5):
  g=G(add(e,unit(5,j),p**2),8)[0][3]
  assert (g-f)%p**8==0

for w,carry in ((0,1),(9,5)):
 def seventh(q):
  return quo(G(sec(*q,w),7)[0][3:4],p**6)
 coeff_check(seventh,lambda q:(carry,),2,3,p)

 t=sec(0,0,w)
 f,_=G(t,6)
 c=-quo(f[:1],p**4)[0]
 r=solve([c,-quo(f[1:2],p**5)[0]-14*dot(L,t)*c])
 t=add(t,r,p)
 f,_=G(t,6)
 t=add(t,unit(5,0),-pow(L[0],-1,p)*quo(f[:1],p**5)[0]*p**2)
 f,x=G(t,6)
 assert not any(f) and not any(F(x,p**6))
 assert tuple(v%p**2 for v in x)==parent
 cols,c=digit(x,6)
 assert c[29]==carry and all(not col[29] for col in cols)
 assert frame(list(zip(*cols)))[1]([-v for v in c]) is None
 print("original sixth root",w,x)
 print("seventh veto",w,c[29])

print("literal parent",parent)
print("counts at levels 6 and 7",2*p**14,0)

