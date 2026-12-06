from pathlib import Path
from hashlib import sha256
from sys import argv

src=Path(argv[1]).read_text().rstrip()
assert sha256(src.encode()).hexdigest()==(
 "d2f8e1e640e51f19317a282c90588ee39fa9fb16ed5a3d1b9368c59ff5c090fe")
ns={"__name__":"frozen_rank_three"}
exec(compile(src.split("\nlive={}")[0]+"\n",argv[1],"exec"),ns)
for name in ("p product comb unit add frame affine digit quo graph free residual k_orig "
             "Z lin Nvalue packet gate7 eighth split8 nine fg F").split():
 globals()[name]=ns[name]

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

# Free-coordinate supports at weights 2 through 6.
old=[[(1,0,0,0,0)],[(2,0,0,0,0),(0,1,0,0)],
 [(3,0,0,0,0),(1,1,0,0,0),(0,0,1,0,0)],
 [(4,0,0,0,0),(2,1,0,0,0),(0,2,0,0,0),(1,0,1,0,0),(0,0,0,1,0)],
 [(5,0,0,0,0),(3,1,0,0,0),(1,2,0,0,0),(2,0,1,0,0),
  (0,1,1,0,0),(1,0,0,1,0),(0,0,0,0,1)]]

def section_for(P,n,rows,pivots):
 S=[{zero} for _ in range(n)]
 keep=[i for i in range(n) if i not in pivots]
 for k,i in enumerate(keep):S[i].add(unit(len(zero),k))
 done=set(keep)
 steps=[]
 for row,j in zip(rows,pivots):
  R={e:(v[row],) for e,v in P.items() if v[row]}
  a=R.pop(unit(n,j))[0]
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

def dg(P):
 return sha256(repr(sorted(P.items())).encode()).hexdigest()

def pot(x,L):
 blocks=[[k_orig[i]]+list(x[8*i:8*i+8]) for i in range(4)]
 _,H=residual(blocks,p**L,twist=1,full=True)
 return tuple(v[16] for v in H[:3])

def tenth(rec,Q,G):
 _,hs,J,*_,K=rec
 _,solve=frame(J)
 j=next(j for j in (1,2) if Q.get(unit(13,j),(0,)*5)[1])
 section,S=section_for(Q,13,[1,0],[j,9])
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
 assert (len(hn),len(nn)) in ((58,106),(70,127))
 assert max(map(max,hn+nn))<p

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

def pivots(C):
 def available(i,j):
  u=unit(15,j)
  return C.get(u,(0,)*5)[i] and all(
      not v[i] or not e[j] or e==u for e,v in C.items())
 def absent(i,j):
  return all(not v[i] or not e[j] for e,v in C.items())
 h=next(j for j in range(11,15)
        if available(0,j) and absent(1,j) and absent(2,j))
 j,k=next((j,k) for j,k in product(range(11),repeat=2)
          if j!=k and available(2,j) and available(1,k) and absent(2,k))
 return [j,k,h]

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

def prefix(S,sec,lift):
 def values(q,L):
  return pot(lift(sec(q),L=L)[1],L)

 N=support(S,4)
 assert max(map(max,N))<p and all(not any(values(q,4)) for q in N)
 N=support(S,7)
 assert 17<=len(N)<=37 and max(map(max,N))<=9
 H=coefficients(lambda q:quo(values(q,7),p**4),N,p**3)
 B={add(e,f,1) for e,v in H.items() for f,w in H.items()
    if (v[0]*w[1]-v[2]*w[2])%p**3}
 N=sorted(lower(B|{zero}))
 assert max(map(max,N))<p

 def product31(q):
  a,b,c=Nvalue(H,q,3)
  return ((a*b-c*c)%p**3,0,0)

 return {e:quo(v,p*p)[0] for e,v in coefficients(product31,N,p**3).items()}

def control(rec,sec,lift,carry):
 _,hs,J,*_=rec
 t=sec(zero)
 f,_=lift(t)
 W,_=affine(J,[-quo(f,p**9)[i] for i in hs])
 f,x=lift(t,W=W)
 assert tuple(v%p**2 for v in x)==fg(rec[0],2)[1]
 assert not any(f) and not any(F(x,p**10))
 cols,c=digit(x,10)
 assert c[31]==carry and all(not col[31] for col in cols)
 assert frame(list(zip(*cols)))[1]([-v for v in c]) is None
 return x

def main(side):
 global zero
 oldhash,newhash=sha256(),sha256()
 count=0
 for s in range(p):
  rec,h,ds,d,l,m=gate7(side,(6,9)[side],s)
  P,g=eighth(rec,h,ds,d,l,m)
  parent=fg(rec[0],2)[1]
  for z,par in split8(P):
   Q,G=nine(rec,g,par,1,2,3,3)
   assert all(not any(v[3:]) and (not sum(e) or not v[2])
              for e,v in Q.items())
   if Q.get((0,)*13,(0,)*5)[2]:continue
   z=tuple(i%p for i in z)
   C,lift,S=tenth(rec,Q,G)
   assert all(not v[4] and (not sum(e) or not v[3]) for e,v in C.items())
   key=(side,s,parent,z,dg(P),dg(Q),dg(C))
   oldhash.update((repr(key)+"\n").encode())
   if C.get(zero,(0,)*5)[3]:continue

   piv=pivots(C)
   zero=(0,)*16
   sec,T=section_for(C,15,[2,1,0],piv)
   S={i:compose(A,T) for i,A in S.items()}
   D=prefix(S,sec,lift)
   assert len(D)==1 and D.get(zero), (side,s,z,D)
   carry=D[zero]
   x=control(rec,sec,lift,carry)
   newhash.update((repr(key+(carry,))+"\n").encode())
   print("check",side,s,z,carry)
   if not count:print("original tenth root",x)
   count+=1
   zero=(0,)*15

 assert count==7
 assert oldhash.hexdigest()==(
  "0bf45a55b36744488ff7cc96d91f4fdece95f53fcdfbc4a88fcee53e067d63f7",
  "dd8f7a3bda4c5e9b8a9b8f71ed289be331a72afdc39bfd32645174835d333146")[side]
 assert newhash.hexdigest()==(
  "6d89942a6107676dee11ac3776b62e9eb7bb0387df4f470c8b2ca4f99b1be0e7",
  "466343f835b0886399a127ae3b58b84d8dd60334cd4530fa062fdb22907b2662")[side]
 print("DONE",side,count,newhash.hexdigest())

for side in (0,1):main(side)
print("split tenth roots",14*p**23,"split eleventh roots",0)
