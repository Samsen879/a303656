from contextlib import redirect_stdout
from hashlib import sha256
from io import StringIO
from itertools import product
from math import comb, prod
from runpy import run_path
from sys import argv

with redirect_stdout(StringIO()):
 prev=run_path(argv[1])
assert prev["ledger"].hexdigest()=="173be064205583428528ba67470d19983dd9ba3dba3b959f8fb3c9ce8153bbc5"
assert sha256(prev["SRC"].encode()).hexdigest()=="277f20025fb32d7680c535985fa05588c589bcbc7a845840b0ed08a2f75b0d40"
for name in ("p F frame affine unit add dot quo graph free digit Z fg lin nodes "
             "packet Nvalue gate7 eighth zero_plane cut ninth op fibre kform").split():
 globals()[name]=prev[name]

def zsum(v,w):
 return tuple(a+b for a,b in zip(v,w))

def mul(A,B):
 return {zsum(a,b) for a in A for b in B}

def down(A):
 return {u for v in A for u in product(*(range(x+1) for x in v))}

def order(A,k):
 R={zero}
 for _ in range(k):R=mul(R,A)
 return R

def subst(poly,S):
 R=set()
 for powers in poly:
  X={zero}
  for A,k in zip(S,powers):X=mul(X,order(A,k))
  R|=X
 return R

def lowsets(F,A,high):
 # Bounds after solving row 14, in groups X,Y,K,J,L,M.
 low={zero,uX,uY} if high else {zero,uX}
 extra=set()
 for f,v in F.items():
  if high:
   e=(f[1],f[0],0,0,0,0)
  else:
   if f[0]:continue
   e=(f[1],0,0,0,0,0)
  if v[0]:extra.add(e)
  if any(v[1:]):extra.add(zsum(e,uK))
 if any(any(row[1:]) for row in A[1:]):extra.add(zsum(uK,uK))
 if high:
  return [{zero,uX},low,down(extra|order(low,2)|{uK}),{zero,uJ},{zero,uL}]
 Y=down(extra|low)
 return [{zero,uX},Y,down(Y|{uK,zsum(uX,uX)}),{zero,uJ},{zero,uL}]

old=[
 [(1,0,0,0,0)],
 [(2,0,0,0,0),(0,1,0,0,0)],
 [(3,0,0,0,0),(1,1,0,0,0),(0,0,1,0,0)],
 [(4,0,0,0,0),(2,1,0,0,0),(0,2,0,0,0),(1,0,1,0,0),(0,0,0,1,0)],
 [(5,0,0,0,0),(3,1,0,0,0),(1,2,0,0,0),(2,0,1,0,0),
  (0,1,1,0,0),(1,0,0,1,0),(0,0,0,0,1)]]
zero=(0,)*6
uX,uY,uK,uJ,uL,uM=[unit(6,i) for i in range(6)]

def rawsets(S,L):
 out=[{zero} for _ in range(L)]
 for v in range(2,L):
  for i,A in S.items():
   if i<=v:out[v]|=mul(out[v-i],A)
 return down(out[-1])

def info(e,t,ell,G,A):
 base,L=affine([ell],[e],3)
 def co(y):
  v=Nvalue(G,lin(base,L,y),32)
  return ((v[1]+t*v[2]+t*t*A[0][0])%p,
          *((v[3+j]+2*t*A[0][1+j])%p for j in range(4)))
 return packet(co,nodes((1,1),4))

def expn(n,k):
 if not n:return [()] if not k else []
 return [(a,)+v for a in range(k+1) for v in expn(n-1,k-a)]

def lower(B,D):
 return [sum(e,()) for v in sorted(B)
         for e in product(*(expn(d,k) for d,k in zip(D,v)))]

def binom(a,b):
 return comb(a,b) if a>=0 else (-1)**b*comb(b-a-1,b)

def translations(g9,B):
 z=(0,)*18
 def h(q):return tuple(g9(q,L=5)[1][i] for i in free)
 h0=h(z)
 def delta(q):return quo(tuple((a-b)%p**5 for a,b in zip(h(q),h0)),p**4)
 _,solve=frame(list(zip(*(delta(unit(18,i)) for i in range(3,8)))))
 _,coords=frame(list(zip(*B)))
 M=[coords(solve(delta(add(z,unit(18,i),p)))) for i in (1,2)]
 assert M==[[0,9,5,1,0],[0,3,6,0,1]]
 return tuple(M[0][1:])

def chart10(e,t,ell,G,A,Q,g9,rec,M):
 _,hs,J,*_,K=rec
 _,js=frame(J)
 base,L=affine([ell],[e],3)
 assert L==[(0,1,0),(1,0,1)] and base==[e,0,0]
 F=info(e,t,ell,G,A)
 name,j,coef,*_=fibre(e,t,ell,G,A)
 high=name=="high"
 assert j==((1,0,0,0) if high else 0)
 ds=(1,int(high),3 if high else 4,5,5,5)
 Aq=kform(Q,1,(0,)*3)[2]
 _,B=affine(Aq,[0]*5,5)
 B=[unit(5,0)]+B
 inv=pow(coef,-1,p)
 terms=[]
 for a,v in Q.items():
  b=a[3:8]
  if b in (unit(5,0),add(unit(5,0),unit(5,0),1)) and v[1]:
   assert sum(a[:3])<=2 and (not any(a[1:3]) or sum(a[:3])==1)
   terms.append((a[:3],v[1]*(1 if sum(b)==1 else -6)))
 def section(q):
  x=q[0]
  y=(q[1],x) if high else (0,x)
  z=(0,)+q[2:5] if high else (q[1],q[2],0,q[3])
  c,*b=Nvalue(F,y,5)
  val=c+dot(b,z)+dot(z,[dot(row[1:],z) for row in A[1:]])
  a=-inv*val
  if high:z=add(z,unit(4,0),a)
  else:
   y=(a,x)
   z=add(z,M,q[4])
  u=lin(base,L,y)
  kc=-6*pow(Aq[0][0],-1,p)*sum(
      c*prod(binom(w,d) for w,d in zip(u,ee)) for ee,c in terms)
  return u+lin((kc,0,0,0,0),B,(t,)+z)+q[5:15]
 if not high:
  assert all(not dot(row[1:],M)%p for row in A[1:])
  assert all(not dot(v[1:],M)%p for v in F.values())
 S={i+2:subst(poly,lowsets(F,A,high)) for i,poly in enumerate(old)}
 hn=lower(rawsets(S,9),ds)
 def head(q):
  f,_=g9(section(q))
  return quo(tuple(f[i] for i in hs),p**8)
 H={e:js([-v for v in c]) for e,c in packet(head,hn).items()}
 def group(e):
  j=0
  g=[]
  for d in ds:
   g.append(sum(e[j:j+d]))
   j+=d
  return tuple(g)
 S[7]=down({group(e) for e in H}|{zero,uM})
 nn=lower(rawsets(S,10),ds)
 assert max(max(e) for e in hn+nn)<p
 def lift(q,L=10,W=Z):
  v=lin(Nvalue(H,q,7),K,q[15:])
  f,x=g9(section(q),L,U=v)
  if not any(W):return f,x
  return graph(tuple(x[i]+p**8*a for i,a in zip(free,W)),L)
 ix=[i for i in range(8) if i not in hs]
 def val(q):
  f,_=lift(q)
  return quo(tuple(f[i] for i in ix),p**9)
 return ds,len(hn),len(nn),packet(val,nn),lift

def ev(C,q):
 return tuple(v%p for v in Nvalue(C,q,6))

def slope(C,q,offset):
 a=ev(C,q)
 cols=[add(ev(C,add(q,unit(len(q),offset+i),1)),a,-1) for i in range(5)]
 return [list(row) for row in list(zip(*cols))[:2]]

def verify(C,ds,e0):
 m=sum(ds[:3])
 n=sum(ds)
 b=[C.get(unit(n,m+i),(0,)*6)[1] for i in range(5)]
 assert any(b)
 _,ker=affine([b],[0],5)
 for e,v in C.items():
  assert not any(v[2:]) and not sum(e[m+5:])
  if sum(e[m:m+5]):
   assert sum(e[m:m+5])==1 and (not v[1] or sum(e)==1)
   assert sum(e[ds[0]+ds[1]:m])<=1
 for u in product(range(-e0,p-e0),*[range(p)]*ds[1]):
  q=u+(0,)*(n-len(u))
  a=slope(C,q,m)[0]
  B=[add(slope(C,add(q,unit(n,len(u)+i),1),m)[0],a,-1)
     for i in range(ds[2])]
  M=[[dot(v,w)%p for v in B] for w in ker]
  assert affine(M,[-dot(a,w) for w in ker],ds[2])[0] is None
 return b

def control(C,ds,b,lift,rec,tag):
 m=sum(ds[:3])
 n=sum(ds)
 zero0=(-tag[0],)+(0,)*(n-1)
 a,_=affine(slope(C,zero0,m),[-v for v in ev(C,zero0)[:2]],5)
 q=zero0[:m]+tuple(a)+(0,)*10
 f,_=lift(q)
 r=quo(f,p**9)
 _,hs,J,*_=rec
 W,_=affine(J,[-r[i] for i in hs])
 f,x=lift(q,W=W)
 assert not any(f) and not any(F(x,p**10))
 i=next(i for i,v in enumerate(b) if v)
 _,bad=lift(add(q,unit(n,m+i),1),L=9)
 assert tuple(v%p**5 for v in x)==tuple(v%p**5 for v in bad)
 cols,c=digit(bad,9)
 assert c[15]==b[i] and all(col[15]==0 for col in cols)
 assert frame(list(zip(*cols)))[1]([-v for v in c]) is None
 print(tag,"p10 root",x,"rejected p9 sibling",bad)

rec,lift,digits,d,l,m=gate7(0,8,0)
P,g=eighth(rec,lift,digits,d,l,m)
assert sha256(repr(sorted(P.items())).encode()).hexdigest()=="f1c4968417310affdac0c4633db9185609efb935c31f15767a458a6defcda003"
c,L=zero_plane(cut(P,1,5))
Q,g9=ninth(rec,g,c,L)
assert sha256(repr(sorted(Q.items())).encode()).hexdigest()=="964c1781212cdc736f52c7ff1cdb6b0e89daa117ebc3dfd793121230b655d62f"
roots,ell,G,A,_,B=op(Q)
M=translations(g9,B)
assert len(roots)==12
assert fg(rec[0],2)[1]==(1,34,26,93,14,70,11,55,8,34,37,28,45,60,44,99,
                       49,1,46,37,103,108,55,33,119,109,104,38,111,2,44,88)
for e,t in roots:
 ds,h,n,C,lift=chart10(e,t,ell,G,A,Q,g9,rec,M)
 assert (h,n)==((76,146) if ds[1] else (122,217))
 b=verify(C,ds,e)
 if (e,t) in ((1,5),(4,2)):
  control(C,ds,b,lift,rec,(e,t))
print("branches",len(roots),"p10 roots",12*p**30,"extendible p9",12*p**23)
