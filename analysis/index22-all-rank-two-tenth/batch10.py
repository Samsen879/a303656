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
             "packet Nvalue gate7 eighth zero_plane cut ninth op kform").split():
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

old=[[(1,0,0,0,0)],[(2,0,0,0,0),(0,1,0,0,0)],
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

def info(t,base,L,G,A):
 def co(y):
  u=lin(base,L,y)
  v=Nvalue(G,u,32)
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
 def inc(j,n,w):
  return quo(tuple((a-b)%p**5 for a,b in
    zip(h(add(z,unit(18,j),n)),h0)),p**w)
 assert any(a%p for a in inc(0,1,2))
 assert len(frame(list(zip(*(inc(i,1,3) for i in (1,2)))))[0])==2
 piv,solve=frame(list(zip(*(inc(i,1,4) for i in range(3,8)))))
 assert len(piv)==5
 _,coords=frame(list(zip(*B)))
 M=[coords(solve(inc(i,p,4))) for i in (1,2)]
 assert M==[[0,9,5,1,0],[0,3,6,0,1]]
 return tuple(M[0][1:])

def chart10(e,t,ell,G,A,Q,g9,rec,M):
 _,hs,J,*_,K=rec
 _,js=frame(J)
 if ell==[0,0,1]:
  base,L=(0,0,e),[(0,1,0),(1,0,0)]
  def ytwo(x):return e
 else:
  assert ell[:2]==[1,0] and ell[2]
  base,L=affine([ell],[e],3)
  li=pow(ell[2],-1,p)
  if li>p//2:li-=p
  def ytwo(x):return li*(e-x)
 R=info(t,base,L,G,A)
 a=R.get((1,0),(0,)*5)
 high=not(a[0] and all(f[0]==0 or (f==(1,0) and not any(v[1:]))
                     for f,v in R.items()))
 if high:
  A1=[row[1:] for row in A[1:]]+[v[1:] for f,v in R.items() if sum(f)]
  _,rad=affine(A1,[0]*len(A1),4)
  c=R.get((0,0),(0,)*5)[1:]
  w=next(v for v in rad if dot(c,v)%p)
  j=next(i for i in range(4) if w[i])
  coef=dot(c,w)%p
 else:coef=a[0]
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
  y2=ytwo(x)
  y=(q[1],y2) if high else (0,y2)
  z=q[2:2+j]+(0,)+q[2+j:5] if high else (q[1],q[2],0,q[3])
  c,*b=Nvalue(R,(y[0],x if ell[0]==0 else y[1]),5)
  a=-inv*(c+dot(b,z)+dot(z,[dot(row[1:],z) for row in A[1:]]))
  if high:z=add(z,w,a)
  else:
   y=(a,y2)
   z=add(z,M,q[4])
  u=(x,)+y
  kc=-6*pow(Aq[0][0],-1,p)*sum(
     c*prod(binom(v,d) for v,d in zip(u,ee)) for ee,c in terms)
  return u+lin((kc,0,0,0,0),B,(t,)+z)+q[5:15]

 if not high:
  assert all(not dot(row[1:],M)%p for row in A[1:])
  assert all(not dot(v[1:],M)%p for v in R.values())
 S={i+2:subst(poly,lowsets(R,A,high)) for i,poly in enumerate(old)}
 hn=lower(rawsets(S,9),ds)
 def head(q):
  f,_=g9(section(q))
  return quo(tuple(f[i] for i in hs),p**8)

 H={e:js([-v for v in c]) for e,c in packet(head,hn).items()}
 def group(e):
  j=0; g=[]
  for d in ds:g.append(sum(e[j:j+d]));j+=d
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
def slope(C,q,m):
 a=ev(C,q)
 cols=[add(ev(C,add(q,unit(len(q),m+i),1)),a,-1) for i in range(5)]
 return [list(row) for row in list(zip(*cols))[:2]]

def verify(C,ds,t,side):
 n=sum(ds)
 m=5
 d=sum(ds[:2])
 assert sum(ds[:3])==m
 b=tuple(C.get(unit(n,m+i),(0,)*6)[1] for i in range(5))
 assert b[0] and t
 ratio=tuple(v*pow(t,-1,p)%p for v in b)
 assert ratio==((5,8,7,5,0),(9,8,8,6,5))[side]
 A={}
 for e,c in C.items():
  assert not any(c[2:]) and not sum(e[m+5:])
  if sum(e[m:m+5]):
   assert sum(e[m:m+5])==1 and (not c[1] or sum(e)==1)
   assert sum(e[d:m])<=1
   A.setdefault(e[:m],[0]*5)[e[m:m+5].index(1)]=c[0]
 a0=A.pop((0,)*m,[0]*5)
 def minors(a):
  return tuple((a[0]*b[j]-a[j]*b[0])%p for j in range(1,5))
 det=minors(a0)
 assert any(det) and all(not any(minors(a)) for a in A.values())
 return b,det

def control(C,ds,b,lift,rec,tag):
 m=sum(ds[:3])
 n=sum(ds)
 zero0=(0,)*n
 a,_=affine(slope(C,zero0,m),[-v for v in ev(C,zero0)[:2]],5)
 q=zero0[:m]+tuple(a)+(0,)*10
 f,_=lift(q)
 r=quo(f,p**9)
 _,hs,J,*_=rec
 W,_=affine(J,[-r[i] for i in hs])
 f,x=lift(q,W=W)
 assert not any(f) and not any(F(x,p**10))
 assert tuple(v%p**2 for v in x)==fg(rec[0],2)[1]
 i=next(i for i,v in enumerate(b) if v)
 _,bad=lift(add(q,unit(n,m+i),1),L=9)
 assert tuple(v%p**5 for v in x)==tuple(v%p**5 for v in bad)
 cols,c=digit(bad,9)
 assert c[15]==b[i] and all(col[15]==0 for col in cols)
 assert frame(list(zip(*cols)))[1]([-v for v in c]) is None
 print(tag,"p10 root",x,"rejected p9 sibling",bad,"carry",c[15])

def digest(P):
 return sha256(repr(sorted(P.items())).encode()).hexdigest()

P0=((1,34,26,93,14,70,11,55,8,34,37,28,45,60,44,99,
     49,1,46,37,103,108,55,33,119,109,104,38,111,2,44,88),
    (1,45,81,16,3,81,0,11,85,56,15,61,100,60,0,44,
     71,56,35,103,15,97,0,55,20,87,82,60,34,46,44,66))
V=(0,1,2,1,9,4,2,0,0,8,2,1,2,5,8,0,0,5,2,6,5,9,10,0,0,9,9,4,9,5,1,0)
expected=("e4d859625b4b03a3bdefe7b0a7489cbf3b2f8964cc8ffa4e2dff807c38b1adb8",
          "a8f71ecf79ee17910f5182e163c4395c947a0fb7e9868657f22ccf19bac42afc")
seen=set()
for side in (0,1):
 ledger=sha256()
 high=skip_first=0
 for s in range(p):
  rec,f,y,d,l,m=gate7(side,(8,6)[side],s)
  parent=fg(rec[0],2)[1]
  assert parent==tuple(a%p**2 for a in add(P0[side],V,p*s))
  assert parent not in seen
  seen.add(parent)
  P,g=eighth(rec,f,y,d,l,m)
  Q,g9=ninth(rec,g,*zero_plane(cut(P,1,5)))
  roots,ell,G,A,_,B=op(Q)
  M=translations(g9,B)
  D=sha256()
  for e,t in roots:
   ds,h,n,C,lift=chart10(e,t,ell,G,A,Q,g9,rec,M)
   assert (h,n)==((76,146) if ds[1] else (122,217))
   b,minor=verify(C,ds,t,side)
   high+=ds[1]
   skip_first+=int(not minor[0])
   D.update((repr((e,t,sorted(C.items())))+"\n").encode())
   if (e,t)==roots[0] or (side,s,e,t) in ((0,9,3,6),(1,8,1,7)):
    control(C,ds,b,lift,rec,(side,s,e,t))
  assert len(roots)==12
  row=(s,parent,digest(P),digest(Q),D.hexdigest())
  ledger.update((repr(row)+"\n").encode())
  print("packets",side,s,*row[2:],flush=True)
 assert (high,skip_first)==((12,22),(10,0))[side]
 assert ledger.hexdigest()==expected[side]
 print("component",side,ledger.hexdigest(),high,skip_first,132*p**30)
assert len(seen)==22
print("rank-two total",264*p**30,"extendible ninth",264*p**23)
