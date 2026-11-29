from pathlib import Path
from hashlib import sha256
from sys import argv

src=Path(argv[1]).read_text().rstrip()
assert sha256(src.encode()).hexdigest()==(
 "d2f8e1e640e51f19317a282c90588ee39fa9fb16ed5a3d1b9368c59ff5c090fe")
base_ns = {}
exec(src.split("\nlive={}")[0]+"\n", base_ns)
for name in ("F Nvalue Z add affine digit eighth fg frame free gate7 graph k_orig lin nine p packet product quo residual split8 unit").split():
 globals()[name] = base_ns[name]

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

# Free-coordinate support bounds at weights 2 through 6.
old=[[(1,0,0,0,0)],[(2,0,0,0,0),(0,1,0,0,0)],
 [(3,0,0,0,0),(1,1,0,0,0),(0,0,1,0,0)],
 [(4,0,0,0,0),(2,1,0,0,0),(0,2,0,0,0),(1,0,1,0,0),(0,0,0,1,0)],
 [(5,0,0,0,0),(3,1,0,0,0),(1,2,0,0,0),(2,0,1,0,0),
  (0,1,1,0,0),(1,0,0,1,0),(0,0,0,0,1)]]

def transport(Q):
 S=[{zero} for _ in range(13)]
 steps=[]
 for row,I in [(1,range(1,3)),(0,range(9,13))]:
  j=next(j for j in I if Q.get(unit(13,j),(0,)*5)[row])
  P={e:(v[row],) for e,v in Q.items() if v[row]}
  a=P.pop(unit(13,j))[0]
  assert all(not e[j] for e in P)
  steps.append((j,P,pow(a,-1,p)))
 piv=[j for j,_,_ in steps]
 assert piv in ([1,9],[2,9])
 keep=[i for i in range(13) if i not in piv]
 for k,i in enumerate(keep):S[i].add(unit(15,k))
 done=set(keep)
 for j,P,_ in steps:
  assert all(not e[k] for e in P for k in range(13) if k not in done)
  S[j]=compose(P,S)|{zero}
  done.add(j)
 def section(q):
  x=[0]*13
  for i,v in zip(keep,q):x[i]=v
  for j,P,inv in steps:x[j]=-inv*Nvalue(P,x,1)[0]
  return tuple(x)
 groups=[S[0],S[1]|S[2],set.union(*S[3:6]),
         set.union(*S[6:9]),set.union(*S[9:])]
 return section,{j+2:compose(E,groups) for j,E in enumerate(old)}

def dg(P):
 return sha256(repr(sorted(P.items())).encode()).hexdigest()

def potentials(x):
 blocks=[[k_orig[i]]+list(x[8*i:8*i+8]) for i in range(4)]
 _,H=residual(blocks,p**3,twist=1,full=True)
 return [v[16] for v in H[:3]]

def tenth(rec,Q,G):
 _,hs,J,*_,K=rec
 _,solve=frame(J)
 section,S=transport(Q)
 assert support(S,3)==[zero,unit(15,0)]
 for q in support(S,3):
  assert not any(potentials(G(section(q),3)[1]))

 def head(q):
  f,_=G(section(q))
  return quo(tuple(f[i] for i in hs),p**8)
 hn=support(S,9)
 H={e:solve([-v for v in c]) for e,c in packet(head,hn).items()}
 S[7]=lower(set(H)|{zero}|{unit(15,j) for j in range(11,15)})
 nn=support(S,10)
 assert max(map(max,hn+nn))<p
 assert (len(hn),len(nn)) in ((58,106),(70,127))

 def lift(q,L=10,W=Z):
  U=lin(Nvalue(H,q,7),K,q[11:])
  f,x=G(section(q),L,U=U)
  if not any(W):return f,x
  return graph(tuple(x[i]+p**8*a for i,a in zip(free,W)),L)

 ix=[i for i in range(8) if i not in hs]
 def val(q):
  f,_=lift(q)
  return quo(tuple(f[i] for i in ix),p**9)
 return packet(val,nn),lift

def classify(C,lift,rec):
 assert all(not v[4] and (not sum(e) or not v[3]) for e,v in C.items())
 c30=C.get(zero,(0,)*5)[3]
 if c30:
  f,x=lift(zero,L=9)
  assert not any(f) and not any(F(x,p**9))
  cols,c=digit(x,9)
  assert c[30]==c30 and all(col[30]==0 for col in cols)
  assert frame(list(zip(*cols)))[1]([-v for v in c]) is None
  return [],x,x,c30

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
 piv=[j,k,h]
 q=zero
 for i,j in zip((2,1,0),piv):
  e=unit(15,j)
  q=add(q,e,-Nvalue(C,q,5)[i]*pow(C[e][i],-1,p)%p)

 f,_=lift(q)
 _,hs,J,*_=rec
 W,_=affine(J,[-quo(f,p**9)[i] for i in hs])
 f,x=lift(q,W=W)
 assert not any(f) and not any(F(x,p**10))
 _,bad=lift(add(q,unit(15,h),1),L=9,W=W)
 assert tuple(a%p**7 for a in x)==tuple(a%p**7 for a in bad)
 cols,c=digit(bad,9)
 assert c[15]==C[unit(15,h)][0] and all(col[15]==0 for col in cols)
 assert frame(list(zip(*cols)))[1]([-v for v in c]) is None
 return piv,x,bad,c[15]

ninth=([0,1,2,0,2,0,1,2,0,3,0],[0,0,1,2,3,0,1,0,2,0,2])
expected=([0,1,2,0,0,0,1,1,0,2,0],[0,0,1,2,2,0,1,0,0,0,1])
pins=(
 "0bf45a55b36744488ff7cc96d91f4fdece95f53fcdfbc4a88fcee53e067d63f7",
 "dd8f7a3bda4c5e9b8a9b8f71ed289be331a72afdc39bfd32645174835d333146")

for side in (0,1):
 counts,live=[],[]
 hashes=sha256()
 raw_count=0
 printed=set()
 for s in range(p):
  rec,h,ds,d,l,m=gate7(side,(6,9)[side],s)
  P,g=eighth(rec,h,ds,d,l,m)
  parent=fg(rec[0],2)[1]
  hits=good=0
  for z,par in split8(P):
   raw_count+=1
   Q,G=nine(rec,g,par,1,2,3,3)
   assert all(not any(v[3:]) and (not sum(e) or not v[2])
              for e,v in Q.items())
   if Q.get((0,)*13,(0,)*5)[2]:continue
   C,lift=tenth(rec,Q,G)
   piv,x,bad,carry=classify(C,lift,rec)
   assert tuple(v%p**2 for v in x)==parent
   z=tuple(i%p for i in z)
   row=(side,s,parent,z,dg(P),dg(Q),dg(C))
   hashes.update((repr(row)+"\n").encode())
   hits+=1
   good+=bool(piv)
   print("branch",side,s,z,piv,carry)
   if bool(piv) not in printed:
    printed.add(bool(piv))
    print("original control",x,bad)
  counts.append(hits)
  live.append(good)
 assert raw_count==132 and counts==ninth[side] and live==expected[side]
 assert hashes.hexdigest()==pins[side]
 print("component",side,live,hashes.hexdigest())

print("split tenth roots",14*p**23,"extendible ninth roots",14*p**16)
