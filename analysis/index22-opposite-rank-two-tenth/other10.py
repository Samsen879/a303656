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

def info(e,t,ell,G,A):
 base,L=affine([ell],[e],3)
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
 def delta(j,n,v):
  return quo(tuple((a-b)%p**5 for a,b in
     zip(h(add(z,unit(18,j),n)),h(z))),p**v)
 assert any(a%p for a in delta(0,1,2))
 assert len(frame(list(zip(*(delta(i,1,3) for i in (1,2)))))[0])==2
 piv,solve=frame(list(zip(*(delta(i,1,4) for i in range(3,8)))))
 assert len(piv)==5
 _,coords=frame(list(zip(*B)))
 M=[coords(solve(delta(i,p,4))) for i in (1,2)]
 assert M==[[0,9,5,1,0],[0,3,6,0,1]]
 return tuple(M[0][1:])

def chart(e,t,ell,G,A,Q,g9,rec,M):
 _,hs,J,*_,K=rec
 _,js=frame(J)
 R=info(e,t,ell,G,A)
 name,j,coef,base,L,_=fibre(e,t,ell,G,A)
 assert (name,j,base,L)==("low",0,[e,0,0],[(0,1,0),(10,0,1)])
 L=[(0,1,0),(-1,0,1)]
 ds=(1,0,4,5,5,5)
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
  z=(q[1],q[2],0,q[3])
  c,*b=Nvalue(R,(0,x),5)
  y=-inv*(c+dot(b,z)+dot(z,[dot(row[1:],z) for row in A[1:]]))
  u=lin(base,L,(y,x))
  kc=-6*pow(Aq[0][0],-1,p)*sum(
      c*prod(binom(w,d) for w,d in zip(u,ee)) for ee,c in terms)
  return u+lin((kc,0,0,0,0),B,(t,)+add(z,M,q[4]))+q[5:15]

 assert all(not dot(row[1:],M)%p for row in A[1:])
 assert all(not dot(v[1:],M)%p for v in R.values())
 extra=set()
 for f,v in R.items():
  if f[0]:continue
  a=(f[1],0,0,0,0,0)
  if v[0]:extra.add(a)
  if any(v[1:]):extra.add(zsum(a,uK))
 if any(any(row[1:]) for row in A[1:]):extra.add(zsum(uK,uK))
 Y=down(extra|{zero,uX})
 S0=[{zero,uX},Y,down(Y|{uK,zsum(uX,uX)}),{zero,uJ},{zero,uL}]
 S={i+2:subst(poly,S0) for i,poly in enumerate(old)}
 hn=lower(rawsets(S,9),ds)
 assert len(hn)==122 and max(map(max,hn))<p

 def head(q):
  f,_=g9(section(q))
  return quo(tuple(f[i] for i in hs),p**8)

 H={e:js([-v for v in c]) for e,c in packet(head,hn).items()}
 def group(e):
  j=0;g=[]
  for d in ds:g.append(sum(e[j:j+d]));j+=d
  return tuple(g)
 S[7]=down({group(e) for e in H}|{zero,uM})
 nn=lower(rawsets(S,10),ds)
 assert len(nn)==217 and max(map(max,nn))<p

 def lift(q,L=10,W=Z):
  v=lin(Nvalue(H,q,7),K,q[15:])
  f,x=g9(section(q),L,U=v)
  if not any(W):return f,x
  return graph(tuple(x[i]+p**8*a for i,a in zip(free,W)),L)

 ix=[i for i in range(8) if i not in hs]
 def val(q):
  f,_=lift(q)
  return quo(tuple(f[i] for i in ix),p**9)
 return ds,packet(val,nn),lift

def ev(C,q):
 return tuple(v%p for v in Nvalue(C,q,6))

def slope(C,q,offset):
 a=ev(C,q)
 cols=[add(ev(C,add(q,unit(len(q),offset+i),1)),a,-1) for i in range(5)]
 return [list(row) for row in list(zip(*cols))[:2]]

def verify(C,ds,t):
 m=sum(ds[:3])
 n=sum(ds)
 b=tuple(C.get(unit(n,m+i),(0,)*6)[1] for i in range(5))
 assert b==tuple(t*v%p for v in (9,8,8,6,5)) and b[0]
 D={}
 for e,c in C.items():
  assert not any(c[2:]) and not sum(e[m+5:])
  if sum(e[m:m+5]):
   assert sum(e[m:m+5])==1 and (not c[1] or sum(e)==1)
   if e[m] or e[m+1]:
    r=e[:m]
    D[r]=(D.get(r,0)+c[0]*(b[1] if e[m] else -b[0]))%p
 d=D.pop((0,)*m)
 assert d and not any(D.values())
 return b,d

def control(C,ds,b,lift,rec,tag):
 m=sum(ds[:3])
 n=sum(ds)
 zero0=(tag[0],)+(0,)*(n-1)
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
 print(tag,"p10 root",x,"rejected p9 sibling",bad,"carry",c[15])

rec,lift,digits,d,l,m=gate7(1,6,0)
P,g=eighth(rec,lift,digits,d,l,m)
assert sha256(repr(sorted(P.items())).encode()).hexdigest()=="ab071b66ee3a37205eb77cb3457665efe8fee1151b30fc3d82fe23b9096afa18"
c,L=zero_plane(cut(P,1,5))
Q,g9=ninth(rec,g,c,L)
assert sha256(repr(sorted(Q.items())).encode()).hexdigest()=="4c841dfcdd14e6492952cc9af03bdc118899e39a73ef4d5572827fbc2b994fd2"
roots,ell,G,A,solve,B=op(Q)
assert ell==[1,0,1] and len(roots)==12
parent=(1,45,81,16,3,81,0,11,85,56,15,61,100,60,0,44,
        71,56,35,103,15,97,0,55,20,87,82,60,34,46,44,66)
assert fg(rec[0],2)[1]==parent
M=translations(g9,B)

u=(2,0,2)
center=solve([-6*v for v in kform(Q,1,u)[1]])
_,x=g9(u+lin(center,B,(4,0,0,0,0))+(0,)*10)
assert tuple(a%p**2 for a in x)==parent and not any(F(x,p**8))
r=F(x,p**9)[15]//p**8
assert r==3
print("wrong-sign p8 root row-15 ninth carry",r)

ledger10=sha256()
for e,t in roots:
 ds,C,lift=chart(e,t,ell,G,A,Q,g9,rec,M)
 b,det=verify(C,ds,t)
 print((e,t),det)
 ledger10.update((repr((e,t,sorted(C.items())))+"\n").encode())
 if (e,t) in ((0,4),(8,10)):
  control(C,ds,b,lift,rec,(e,t))
assert ledger10.hexdigest()=="f0fdba1e69aefbf47aa2953a12bf5f3acf5e4c854d76d63cb43bd48dbfc82305"
print("tenth ledger",ledger10.hexdigest())
print("tenth roots",len(roots)*p**30,"extendible ninth roots",len(roots)*p**23)
