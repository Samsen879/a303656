from pathlib import Path
from hashlib import sha256
from sys import argv

src=Path(argv[1]).read_text().rstrip()
assert sha256(src.encode()).hexdigest()==(
 "d2f8e1e640e51f19317a282c90588ee39fa9fb16ed5a3d1b9368c59ff5c090fe")
exec(src.split("\nlive={}")[0]+"\n")

zero=(0,)*9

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

# Free-coordinate supports at p-weights 2 through 6.
old=[[(1,0,0,0,0)],[(2,0,0,0,0),(0,1,0,0,0)],
 [(3,0,0,0,0),(1,1,0,0,0),(0,0,1,0,0)],
 [(4,0,0,0,0),(2,1,0,0,0),(0,2,0,0,0),(1,0,1,0,0),(0,0,0,1,0)],
 [(5,0,0,0,0),(3,1,0,0,0),(1,2,0,0,0),(2,0,1,0,0),
  (0,1,1,0,0),(1,0,0,1,0),(0,0,0,0,1)]]

def transport(Q):
 S=[{zero} for _ in range(12)]
 steps=[]
 for row,I in [(2,range(1,3)),(1,range(3,8)),(0,range(8,12))]:
  j=next(j for j in I if Q.get(unit(12,j),(0,)*5)[row])
  P={e:(v[row],) for e,v in Q.items() if v[row]}
  a=P.pop(unit(12,j))[0]
  assert all(not e[j] for e in P)
  steps.append((j,P,pow(a,-1,p)))

 pivots=[j for j,_,_ in steps]
 assert pivots==[1,3,8]
 free0=[i for i in range(12) if i not in pivots]
 for k,i in enumerate(free0):S[i].add(unit(9,k))
 done=set(free0)
 for j,P,_ in steps:
  assert all(not e[k] for e in P for k in range(12) if k not in done)
  S[j]=compose(P,S)|{zero}
  done.add(j)

 def section(q):
  x=[0]*12
  for i,v in zip(free0,q):x[i]=v
  for j,P,inv in steps:x[j]=-inv*Nvalue(P,x,1)[0]
  return tuple(x)

 groups=[S[0],S[1]|S[2],S[3]|S[4],S[5]|S[6]|S[7],set.union(*S[8:])]
 return section,{j+2:compose(E,groups) for j,E in enumerate(old)}

def dg(P):
 return sha256(repr(sorted(P.items())).encode()).hexdigest()

def potentials(x):
 blocks=[[k_orig[i]]+list(x[8*i:8*i+8]) for i in range(4)]
 _,H=residual(blocks,p**3,twist=1,full=True)
 return [v[16] for v in H[:3]]

def audit():
 data=[
 (0,5,5,2,"a22e92f0a9def3f84382e4735b47100a25400b6f6d62e19d9745f9c204a02747",
  "ec4843d30bacf9d74a52f0d5ecdce8581200bdb0ee5b0db21f3a0e0191ea4bfc"),
 (1,0,7,5,"6562549ffc49d6e97ea2cd127d483de93eb13efd771e3d20e3b20a6df3265781",
  "8d928895e97ef3ed4a1fa32e8f5a0b6c8a66a05462cc249c4e497a3b74ab56b5")]
 for side,r,s,carry,h8,h9 in data:
  rec,h,ds,d,l,m=gate7(side,r,s)
  P,g=eighth(rec,h,ds,d,l,m)
  Q,G=nine(rec,g,gen8(P),1,2,2,3)
  assert dg(P)==h8 and dg(Q)==h9
  assert all(not any(v[3:]) for v in Q.values())
  section,S=transport(Q)

  ns=support(S,3)
  assert ns==[zero,unit(9,0)]
  for q in ns:
   _,x=G(section(q),3)
   assert not any(potentials(x))

  def value(q):
   _,x=G(section(q),7)
   return quo(F(x,p**10)[31:32],p**9)

  nn=support(S,10)
  assert len(nn)==72 and max(map(max,nn))<p
  assert packet(value,nn)=={zero:(carry,)}

  f,_=G(section(zero))
  _,hs,J,*_=rec
  U,_=affine(J,[-quo(f,p**8)[i] for i in hs])
  f,x=G(section(zero),9,U)
  assert not any(f) and not any(F(x,p**9))
  parent=fg(rec[0],2)[1]
  assert tuple(v%p**2 for v in x)==parent
  cols,c=digit(x,9)
  assert c[31]==carry and all(col[31]==0 for col in cols)
  assert frame(list(zip(*cols)))[1]([-v for v in c]) is None
  print((side,r,s),parent)
  print("original ninth root",x)
  print("ninth",p**20,"tenth",0,"row-31 carry",carry)

audit()
