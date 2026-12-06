from pathlib import Path
from hashlib import sha256
from sys import argv

src=Path(argv[1]).read_text().rstrip()
assert sha256(src.encode()).hexdigest()==(
 "d2f8e1e640e51f19317a282c90588ee39fa9fb16ed5a3d1b9368c59ff5c090fe")
exec(src.split("\nlive={}")[0]+"\n")

zero=(0,)*15

def mul(A,B):
 return {add(e,f,1) for e in A for f in B}

def lower(A):
 return {u for e in A for u in product(*(range(i+1) for i in e))}

def compose(E,S):
 out=set()
 for e in E:
  X={zero}
  for i,n in enumerate(e):
   for _ in range(n):X=mul(X,S[i])
  out|=X
 return lower(out)

def support(S,L):
 D=[{zero} for _ in range(L)]
 for i in range(2,L):
  for k,A in S.items():
   if k<=i:D[i]|=mul(D[i-k],A)
 return sorted(lower(D[-1]))

# Bounds for the free-coordinate increments at weights 2 through 6.
old=[[(1,0,0,0,0)],[(2,0,0,0,0),(0,1,0,0,0)],
 [(3,0,0,0,0),(1,1,0,0,0),(0,0,1,0,0)],
 [(4,0,0,0,0),(2,1,0,0,0),(0,2,0,0,0),(1,0,1,0,0),(0,0,0,1,0)],
 [(5,0,0,0,0),(3,1,0,0,0),(1,2,0,0,0),(2,0,1,0,0),
  (0,1,1,0,0),(1,0,0,1,0),(0,0,0,0,1)]]

def section_for(P,n,pivots,rows):
 S=[{zero} for _ in range(n)]
 keep=[i for i in range(n) if i not in pivots]
 for k,i in enumerate(keep):S[i].add(unit(len(zero),k))
 done=set(keep)
 steps=[]
 for j,row in zip(pivots,rows):
  R={e:(v[row],) for e,v in P.items() if v[row]}
  a=R.pop(unit(n,j))[0]
  assert j not in done
  assert all(not e[k] for e in R for k in range(n) if k not in done)
  S[j]=compose(R,S)|{zero}
  done.add(j)
  steps.append((j,R,pow(a,-1,p)))
 def section(q):
  x=[0]*n
  for i,v in zip(keep,q):x[i]=v
  for j,R,inv in steps:x[j]=-inv*Nvalue(R,x,1)[0]
  return tuple(x)
 return section,S

def tenth(rec,Q,G):
 _,hs,J,*_,K=rec
 _,solve=frame(J)
 section,S=section_for(Q,13,[1,9],[1,0])
 groups=[S[0],S[1]|S[2],set.union(*S[3:6]),
         set.union(*S[6:9]),set.union(*S[9:])]
 S={j+2:compose(E,groups) for j,E in enumerate(old)}
 def head(q):
  f,_=G(section(q))
  return quo(tuple(f[i] for i in hs),p**8)
 hn=support(S,9)
 H={e:solve([-v for v in c]) for e,c in packet(head,hn).items()}
 S[7]=lower(set(H)|{zero}|{unit(15,j) for j in range(11,15)})
 nn=support(S,10)
 assert (len(hn),len(nn))==(58,106) and max(map(max,hn+nn))<p

 def lift(q,L=10,W=Z):
  U=lin(Nvalue(H,q,7),K,q[11:])
  f,x=G(section(q),L,U=U)
  if not any(W):return f,x
  return graph(tuple(x[i]+p**8*a for i,a in zip(free,W)),L)

 ix=[i for i in range(8) if i not in hs]
 def val(q):
  f,_=lift(q)
  return quo(tuple(f[i] for i in ix),p**9)
 return packet(val,nn),lift,S

def dg(P):
 return sha256(repr(sorted(P.items())).encode()).hexdigest()

def pot(x,L):
 blocks=[[k_orig[i]]+list(x[8*i:8*i+8]) for i in range(4)]
 _,Y=residual(blocks,p**L,twist=1,full=True)
 return tuple(t[16] for t in Y[:3])

def coefficients(fun,N,mod):
 values={e:fun(e) for e in N}
 B={}
 for e in N:
  y=[0]*3
  for f in product(*(range(i+1) for i in e)):
   w=(-1)**(sum(e)-sum(f))
   for i,j in zip(e,f):w*=comb(i,j)
   for j,v in enumerate(values[f]):y[j]+=w*v
  c=tuple(v%mod for v in y)
  if any(c):B[e]=c
 return B

rec,h,ds,d,l,m=gate7(0,6,1)
P,g=eighth(rec,h,ds,d,l,m)
z,par=next((z,par) for z,par in split8(P)
           if tuple(x%p for x in z)==(10,10,0,0,0))
Q,G=nine(rec,g,par,1,2,3,3)
C,lift,S=tenth(rec,Q,G)
assert (dg(P),dg(Q),dg(C))==(
 "0b5c55ccd25095e71461eb658fd4d7e56e2669625937f89ebf7b4786b8733830",
 "f5497b22d580928616a558440419479aeadc345bd9f03d3c16fe9409a6d9ee59",
 "4d51551c766c170af5b4eed63e6480ca992a5e8fa5e5618746b55353571c66e7")
assert all(not any(v[2:]) for v in Q.values())
assert all(not any(v[3:]) for v in C.values())

zero=(0,)*16
section,T=section_for(C,15,[1,2,11],[2,1,0])
S={i:compose(A,T) for i,A in S.items()}
X,Y=unit(16,0),unit(16,2)
XX=add(X,X,1)
N4=support(S,4)
assert set(N4)=={zero,X,Y,XX}
for e in N4:
 assert not any(pot(lift(section(e),L=4)[1],4))

def normalized(q):
 _,x=lift(section(q),L=7)
 return quo(pot(x,7),p**4)

N=support(S,7)
assert len(N)==29 and max(map(max,N))<p
H=coefficients(normalized,N,p**3)
assert H=={zero:(154,121,374),Y:(605,121,847),
           X:(649,880,1320),XX:(1089,484,726)}

B={add(e,f,1) for e,v in H.items() for f,w in H.items()
   if (v[0]*w[1]-v[2]*w[2])%p**3}
N=sorted(lower(B|{zero}))
assert N==[zero,X]

def product31(q):
 a,b,c=Nvalue(H,q,3)
 return ((a*b-c*c)%p**3,0,0)

assert coefficients(product31,N,p**3)=={zero:(10*p*p,0,0)}

_,hs,J,*_=rec
a=section(zero)
f,_=lift(a)
W,_=affine(J,[-quo(f,p**9)[j] for j in hs])
f,x=lift(a,W=W)
assert not any(f) and not any(F(x,p**10))
parent=fg(rec[0],2)[1]
assert tuple(v%p**2 for v in x)==parent
cols,c=digit(x,10)
assert c[31]==10 and all(not v[31] for v in cols)
assert frame(list(zip(*cols)))[1]([-v for v in c]) is None
print("parent",parent)
print("original tenth root",x)
print("tenth",p**23,"eleventh",0,"row31",c[31])
