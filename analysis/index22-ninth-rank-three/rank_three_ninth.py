from hashlib import sha256
from itertools import product
SRC = """p=11
a=(1,5,25,125); b=(9,81,1,729); r=(705,-571,-189,55); k=(1740,1722,1688,1362)
adj=((100,-120,20),(-728,648,80),(-18100,-6480,2020))

def conv(u,v,twist=1):
 z=[0]*(len(u)+len(v)-1)
 for i,x in enumerate(u):
  for j,y in enumerate(v):z[i+j]+=x*y*(twist if i%2 and j%2 else 1)
 return z

def residual(y,m,twist=11,full=False):
 n=len(y[0])-1
 yy=[conv(v,v,twist) for v in y]
 f=[sum(r[i]*yy[i][j] for i in range(4))%m for j in range(1,2*n+1)]
 for i in (1,2,3):yy[i][0]-=a[i]*b[i]
 iv=pow(-22560,-1,m)
 A,B,K=[[sum(row[i]*yy[i+1][j] for i in range(3))*iv%m for j in range(2*n+1)] for row in adj]
 H=conv(A,B,twist)
 for j,x in enumerate(K):H[j]-=x
 C=[609%m]
 for j in range(1,2*n+1):
  s=sum(C[i]*C[j-i]*(twist if i%2 and (j-i)%2 else 1) for i in range(1,j))
  C.append((H[j]-s)*pow(1218,-1,m)%m)
 cc=conv(C,C,twist)
 f += [(H[j]-cc[j])%m for j in range(2*n+1,4*n+1)]
 return (f,(A,B,C,K)) if full else f

"""
assert sha256(SRC.encode()).hexdigest() == (
 "277f20025fb32d7680c535985fa05588c589bcbc7a845840b0ed08a2f75b0d40")
env = {}
exec(SRC,env)
p,residual,k_orig = env["p"],env["residual"],env["k"]
seed = (1,1,4,5,3,4,0,0,8,1,4,6,1,5,0,0,
    5,1,2,4,4,9,0,0,9,10,5,5,1,2,0,0)
def F(x, mod):
 blocks = [[k_orig[i]] + list(x[8*i:8*i+8]) for i in range(4)]
 return tuple(residual(blocks, mod, twist=1)) + ((x[0]-1) % mod,)
def frame(A):
 n, m = len(A[0]), len(A)
 R = [list(row) + [int(i==j) for j in range(m)] for i,row in enumerate(A)]
 piv = []
 for j in range(n):
  i = len(piv)
  t = next((t for t in range(i,m) if R[t][j] % p), None)
  if t is None:
   continue
  R[i],R[t] = R[t],R[i]
  a = pow(R[i][j], -1, p)
  R[i] = [a*x % p for x in R[i]]
  for t,row in enumerate(R):
   if t != i and row[j] % p:
    R[t] = [(x-row[j]*y) % p for x,y in zip(row,R[i])]
  piv.append(j)
 def solve(b):
  c = [sum(x*y for x,y in zip(row[n:],b)) % p for row in R]
  if any(c[len(piv):]):
   return None
  z = [0]*n
  for j,a in zip(piv,c):
   z[j] = a
  return z
 return piv, solve
def digit(x,L):
 q=p**L
 f=F(x,p*q)
 return [tuple((v-u)%(p*q)//q for u,v in zip(f,F(add(x,unit(32,j),q),p*q)))
     for j in range(32)],quo(f,q)
def graph(h,L):
 x = list(seed)
 for j,t in zip(free,h):
  x[j] = t%p**L
 for d in range(1,L):
  q = p**d
  f = F(x,p*q)
  assert all(f[i]%q==0 for i in rows)
  step = regular([-f[i]//q for i in rows])
  for j,b in zip(piv,step):
   x[j] = (x[j]+q*b)%p**L
 f = F(x,p**L)
 assert all(f[i]==0 for i in rows)
 return tuple(f[i] for i in out),tuple(x)
def quo(v,q):
 assert all(a%q==0 for a in v)
 return tuple(a//q for a in v)
def dot(a,b):
 return sum(x*y for x,y in zip(a,b))
def unit(n,j):
 return tuple(int(i==j) for i in range(n))
def add(a,b,c):
 return tuple(x+c*y for x,y in zip(a,b))
def nodes(n,d):
 return [e for e in product(range(d+1),repeat=n) if sum(e)<=d]
cols, _ = digit(seed, 1)
J0 = list(zip(*cols))
piv, _ = frame(J0)
rows, _ = frame(cols)
free = [j for j in range(32) if j not in piv]
out = [i for i in range(33) if i not in rows]
assert len(piv)==25 and free==list(range(25,32))
assert out==[14,15,26,27,28,29,30,31]
_, regular = frame([[J0[i][j] for j in piv] for i in rows])
hX=(76,82,115,23,13,44,0)
from math import comb
E=(3,4,9,1,0,0)
basis=[(9,4,9,5,1,0),(8,0,3,6,0,1),(9,5,1,0,0,0),
   (10,3,0,1,0,0),(4,4,1,0,0,0),(2,4,0,1,0,0)]
Z=(0,)*7
def lin(x,K,u):
 return tuple(a+dot(col,u) for a,col in zip(x,zip(*K)))
def z_at(side,s,a):
 t=0
 b=a+8 if side==0 else 2-2*a
 y=lin(E,basis,(s,t,a,b,0,0) if side==0 else (s,t,0,0,a,b))
 return (-dot((2,6,4,9,0,7),y),)+y
def fg(z,L,*digits):
 h=add(hX,z,p)
 for j,v in enumerate(digits,2):
  h=add(h,v,p**j)
 return graph(h,L)
def fifth(side,s,r):
 z=z_at(side,s,r)
 f,_=fg(z,4)
 c4=quo(f,p**3)
 hs=(0,2,3)
 ds=[quo(tuple((a-b)%p**4 for a,b in zip(fg(z,4,unit(7,j))[0],f)),p**3)
  for j in range(7)]
 J0=list(zip(*ds))
 ix=[i for i in range(8) if i not in hs]
 assert all(not any(J0[i]) and c4[i]==0 for i in ix)
 J=[J0[i] for i in hs]
 assert len(frame(J)[0])==3
 w0,K=affine(J,[-c4[i] for i in hs])
 l=4
 def eval5(u):
  f,_=fg(z,5,lin(w0,K,u))
  return quo(tuple(f[i] for i in ix),p**4)
 P=packet(eval5,nodes(l,2))
 Q={i:fieldq(P,j,l,0)[0] for j,i in enumerate(ix)}
 assert all(iszero(Q[i]) for i in (4,5,6,7))
 c,b,A=Q[1]
 assert any(b) and not any(map(any,A))
 x,L=affine([b],[-c],l)
 return z,hs,J,lin(w0,K,x),[lin(Z,K,v) for v in L],K
def sixth(rec):
 z,hs,J,w0,W,K=rec
 d,l=len(W),len(K)
 _,solve=frame(J)
 def head5(u):
  f,_=fg(z,5,lin(w0,W,u))
  return quo(tuple(f[i] for i in hs),p**4)
 V={e:solve([-a for a in v]) for e,v in packet(head5,nodes(d,2)).items()}
 def chart(u,y,level,T=Z,S=Z):
  w=lin(w0,W,u)
  v=lin(Nvalue(V,u,7),K,y)
  return fg(z,level,w,v,T,S)
 ix=[i for i in range(8) if i not in hs]
 def val(q):
  f,_=chart(q[:d],q[d:],6)
  return quo(tuple(f[i] for i in ix),p**5)
 ns=[u+(0,)*l for u in nodes(d,3)]
 ns += [u+unit(l,i) for u in nodes(d,1) for i in range(l)]
 P=packet(val,ns)
 Q={i:fieldq(P,j,d,l) for j,i in enumerate(ix)}
 for i in (5,6,7):
  assert iszero(Q[i][0]) and not any(map(any,Q[i][1]))
 return Q,chart
def affine(mat,b,n=7):
 piv,solve=frame(mat)
 x=solve(b)
 if x is None:return None,None
 ker=[add(solve([-row[j] for row in mat]),unit(n,j),1)
   for j in range(n) if j not in piv]
 return x,ker
def packet(fun,N):
 Z0={e:fun(e) for e in N}
 ans={}
 for e in N:
  vals=[0]*len(Z0[e])
  for f in product(*(range(k+1) for k in e)):
   w=(-1)**(sum(e)-sum(f))
   for a,b in zip(e,f):w*=comb(a,b)
   for i,v in enumerate(Z0[f]):vals[i]+=w*v
  v=tuple(a%p for a in vals)
  if any(v):ans[e]=v
 return ans
def Nvalue(P,v,n):
 ans=[0]*n
 for e,co in P.items():
  t=1
  for i,k in zip(v,e):
   t*=comb(i,k) if i>=0 else (-1)**k*comb(k-i-1,k)
  for i,a in enumerate(co):ans[i]+=t*a
 return tuple(ans)
def fieldq(P,j,d,l):
 c=0;b=[0]*d;A=[[0]*d for _ in range(d)];M=[[0]*(d+1) for _ in range(l)]
 for e,v in P.items():
  a=v[j]
  if not a:continue
  u,y=e[:d],e[d:]
  if sum(y):
    assert sum(y)==1 and sum(u)<=1
    M[y.index(1)][0 if not sum(u) else 1+u.index(1)]=a
  elif sum(u)==0:c=a
  elif sum(u)==1:b[u.index(1)]+=a
  elif sum(u)==2:
    if 2 in u:
      i=u.index(2);b[i]-=6*a;A[i][i]+=6*a
    else:
      i,k=[i for i,e0 in enumerate(u) if e0]
      A[i][k]+=6*a;A[k][i]+=6*a
  else:raise ValueError((e,a))
 return (c,[x%p for x in b],[[x%p for x in r] for r in A]),M
def iszero(q):
 c,b,A=q
 return not c and not any(b) and not any(map(any,A))
def raw(q,u):
 c,b,A=q
 return c+dot(b,u)+dot(u,[dot(row,u) for row in A])
def qval(q,u):return raw(q,u)%p
def seventh(rec,chart,ub,W,yfn,l):
 _,hs,J,_,_,K=rec
 d,m=2,4
 _,solve=frame(J)
 def xy(u,y):
  x=lin(ub,W,u)
  return x,yfn(x,y)
 def head(q):
  f,_=chart(*xy(q[:d],q[d:]),6)
  return quo(tuple(f[i] for i in hs),p**5)
 bn=lambda n:[u+(0,)*l for u in nodes(d,n)]
 mn=lambda n:[u+unit(l,i) for u in nodes(d,n) for i in range(l)]
 P={e:solve([-c for c in v]) for e,v in packet(head,bn(3)+mn(1)).items()}
 def lift(u,y,k,L=7,T=Z):
  q=lin(Nvalue(P,u+y,7),K,k)
  return chart(*xy(u,y),L,q,T)
 ix=[i for i in range(8) if i not in hs]
 def carry(q):
  f,_=lift(q[:d],q[d:d+l],q[d+l:])
  return quo(tuple(f[i] for i in ix),p**6)
 N=[b+(0,)*m for b in bn(4)+mn(2)]
 N+=[(0,)*d+y+(0,)*m for y in nodes(l,2) if sum(y)==2]
 N+=[u+(0,)*l+unit(m,i) for u in nodes(d,1) for i in range(m)]
 assert len(N)==51
 return packet(carry,N),lift
def gate7(side,r,s):
 rec=fifth(side,s,r)
 Q,chart=sixth(rec)
 q15,M=Q[1]
 q28=Q[4][0]
 assert not any(map(any,Q[4][1])) and not any(q28[1][:2])
 assert all(not q28[2][i][j] for i,j in product(range(3),repeat=2) if (i,j)!=(2,2))
 assert all(not any(row[1:]) for row in M)
 s6=[row[0] for row in M]
 i6=next(i for i,v in enumerate(s6) if v)
 b6=pow(s6[i6],-1,p)
 _,K6=affine([s6],[0],4)
 def y6(x,y):
  z=[0]*4
  z[i6]=-b6*raw(q15,x)
  return lin(z,K6,y)
 good=[]
 for a in range(p):
  if qval(q28,(0,0,a)):continue
  P,lift=seventh(rec,chart,(0,0,a),[(1,0,0),(0,1,0)],y6,3)
  assert all(v[-2:]==(0,0) and (not sum(e) or not v[2]) for e,v in P.items())
  if not P.get((0,)*9,(0,)*5)[2]:good.append((P,lift))
 assert len(good)==1
 P,lift=good[0]
 C={e[:5]:v[:2] for e,v in P.items() if not sum(e[5:])}
 q,c28=(fieldq(C,j,5,0)[0] for j in (0,1))
 c,b,A=c28
 assert not any(map(any,A)) and all(not v[1] for e,v in P.items() if sum(e[5:]))
 assert not any(map(any,q[2][2:]))
 if any(b):
  j=next(j for j in range(3) if b[2+j])
  inv=pow(b[2+j],-1,p)
  _,K=affine([b[2:]],[0],3)
  def yfun(x,y):
   z=[0]*3
   z[j]=-inv*(c+dot(b[:2],x))
   return lin(z,K,y)
 else:
  assert not c
  K=[unit(3,j) for j in range(3)]
  def yfun(x,y):return y
 s7=[P.get((0,)*5+unit(4,i),(0,)*5)[0] for i in range(4)]
 j7=next(i for i,v in enumerate(s7) if v)
 inv7=pow(s7[j7],-1,p)
 _,K7=affine([s7],[0],4)
 assert all(not v[0] or sum(e)==1 for e,v in P.items() if sum(e[5:]))
 def digits(u,y,k):
  y0=yfun(u,y)
  x=u+y0
  z=[0]*4
  z[j7]=-inv7*raw(q,x)
  return u,y0,lin(z,K7,k)
 assert len(K)==(3 if r==(6,9)[side] else 2)
 return rec,lift,digits,2,len(K),3
def eighth(rec,lift,digits,d,l,m):
 _,hs,J,_,_,K=rec
 _,solve=frame(J)
 n=d+l+m
 def xyz(t):return digits(t[:d],t[d:d+l],t[d+l:n])
 def head(t):
  f,_=lift(*xyz(t))
  return quo(tuple(f[i] for i in hs),p**6)
 def ns(a,b,c):
  return [x+y+z for x in nodes(d,a) for y in nodes(l,b) if sum(y)==b
     for z in nodes(m,c) if sum(z)==c]
 H=ns(4,0,0)+ns(2,1,0)+ns(0,2,0)+ns(1,0,1)
 P={e:solve([-a for a in v]) for e,v in packet(head,H).items()}
 def g(t,L=8,T=Z):
  v=lin(Nvalue(P,t[:n],7),K,t[n:])
  f,x=lift(*xyz(t),L=L,T=v)
  if not any(T):return f,x
  return graph(tuple(x[i]+p**6*a for i,a in zip(free,T)),L)
 ix=[i for i in range(8) if i not in hs]
 def value(t):
  f,_=g(t)
  return quo(tuple(f[i] for i in ix),p**7)
 ns8=[e+(0,)*len(K) for e in ns(5,0,0)+ns(3,1,0)+ns(1,2,0)+ns(2,0,1)+ns(0,1,1)]
 ns8 += [u+(0,)*(l+m)+unit(len(K),i) for u in nodes(d,1) for i in range(len(K))]
 return packet(value,ns8),g
def cut(P,i,d):
 return fieldq({e[:d]:v[i:i+1] for e,v in P.items() if not sum(e[d:])},0,d,0)[0]
def gen8(P):
 c0,b0,A0=cut(P,2,2)
 assert not any(map(any,A0))
 u0,U=affine([b0],[-c0],2)
 assert len(U)==1
 c,b,A=cut(P,1,7)
 assert not any(map(any,A[2:]))
 j=next(j for j in range(3) if b[4+j])
 inv=pow(b[4+j],-1,p)
 _,K=affine([b[4:]],[0],3)
 q=cut(P,0,7)
 assert not any(map(any,q[2][4:]))
 slope=[P.get((0,)*7+unit(4,i),(0,)*5)[0] for i in range(4)]
 j1=next(i for i,v in enumerate(slope) if v)
 inv1=pow(slope[j1],-1,p)
 _,J=affine([slope],[0],4)
 def param(x,y,k,t):
  u=lin(u0,U,x)
  z=[0]*3
  z[j]=-inv*raw((c,b,A),u+y+(0,)*3)
  k0=lin(z,K,k)
  a=u+y+k0
  w=[0]*4
  w[j1]=-inv1*raw(q,a)
  return u+y+k0+lin(w,J,t)
 return param
def nine(rec,g,param,d,l,m,n):
 _,hs,J,*_,K=rec
 h=len(K)
 z=d+l+m+n
 _,solve=frame(J)
 def arg(t):return param(t[:d],t[d:d+l],t[d+l:d+l+m],t[d+l+m:z])
 def head(t):
  f,_=g(arg(t))
  return quo(tuple(f[i] for i in hs),p**7)
 def ns(a,b,c,d0):
  return [x+u+v+w for x in nodes(d,a) for u in nodes(l,b) if sum(u)==b
      for v in nodes(m,c) if sum(v)==c for w in nodes(n,d0) if sum(w)==d0]
 H=ns(5,0,0,0)+ns(3,1,0,0)+ns(1,2,0,0)+ns(2,0,1,0)+ns(0,1,1,0)+ns(1,0,0,1)
 P={e:solve([-v for v in a]) for e,a in packet(head,H).items()}
 def G(t,L=9,U=Z):
  T=lin(Nvalue(P,t[:z],7),K,t[z:])
  f,x=g(arg(t),L,T)
  if not any(U):return f,x
  return graph(tuple(x[i]+p**7*a for i,a in zip(free,U)),L)
 ix=[i for i in range(8) if i not in hs]
 def val(t):
  f,_=G(t)
  return quo(tuple(f[i] for i in ix),p**8)
 N0=ns(6,0,0,0)+ns(4,1,0,0)+ns(2,2,0,0)+ns(0,3,0,0)+ns(3,0,1,0)+ns(1,1,1,0)
 N0+=ns(0,0,2,0)+ns(2,0,0,1)+ns(0,1,0,1)
 N=[e+(0,)*h for e in N0]+[e+unit(h,i) for e in ns(1,0,0,0) for i in range(h)]
 assert len(N)==(72 if m==2 else 83)
 return packet(val,N),G
def split8(P):
 q=cut(P,1,5)
 c,b,A=q
 center,K=affine(A,[-6*v for v in b],5)
 assert center is not None and len(K)==3
 assert len(frame([v[:2] for v in K])[0])==1
 j=next(i for i in range(2) if any(k[i] for k in K))
 v=next(v for v in K if v[j])
 U=tuple(a*pow(v[j],-1,p)%p for a in v)
 V=[tuple((a-u*k[j])%p for a,u in zip(k,U)) for k in K if k is not v]
 assert all(not any(k[:2]) for k in V)
 i,j=next((i,j) for i in range(5) for j in range(i) if (A[i][i]*A[j][j]-A[i][j]**2)%p)
 Z0=[add(add(center,unit(5,i),a),unit(5,j),b) for a,b in product(range(p),repeat=2)
   if not qval(q,add(add(center,unit(5,i),a),unit(5,j),b))]
 h=cut(P,0,8)
 assert not any(map(any,h[2][5:]))
 sl=[P.get((0,)*8+unit(4,i),(0,)*5)[0] for i in range(4)]
 k=next(i for i,v in enumerate(sl) if v)
 inv=pow(sl[k],-1,p)
 _,J=affine([sl],[0],4)
 def make(z0):
  def par(x,y,m,t):
   u=lin(z0,[U]+V,x+y)+m
   j0=[0]*4
   j0[k]=-inv*raw(h,u)
   return u+lin(j0,J,t)
  return par
 return [(z0,make(z0)) for z0 in Z0]
def slopes(P,j,n,I):
 return [P.get(unit(n,i),(0,)*5)[j] for i in I]
def move(P,j,x,I):
 e=next(unit(len(x),i) for i in I if P.get(unit(len(x),i),(0,)*5)[j])
 return add(x,e,-Nvalue(P,x,5)[j]*pow(P[e][j],-1,p)%p)
def bad(G,t,row=None,c0=None):
 _,x=G(t,8)
 cols,c=digit(x,8)
 if row is not None:assert c[row]==c0 and all(col[row]==0 for col in cols)
 assert frame(list(zip(*cols)))[1]([-v for v in c]) is None
 return x
def control(rec,G,P,t,tag):
 _,hs,J,*_=rec
 x=move(P,0,t,range(len(t)-4,len(t)))
 f,_=G(x)
 c=quo(f,p**8)
 U,_=affine(J,[-c[i] for i in hs])
 f,y=G(x,U=U)
 assert not any(f) and not any(F(y,p**9))
 j=next(j for j in range(len(t)-4,len(t)) if P.get(unit(len(t),j),(0,)*5)[0])
 z=bad(G,add(x,unit(len(t),j),1))
 assert tuple(v%p**6 for v in y)==tuple(v%p**6 for v in z)
 print(tag,"p9",y,"rejected p8",z)
live={}
ledger=sha256()
seen=set()
for side,s,split in product((0,1),range(p),(False,True)):
 r=((5,6),(0,9))[side][split]
 rec,lift,digits,d,l,m=gate7(side,r,s)
 P,g=eighth(rec,lift,digits,d,l,m)
 ledger.update((repr((side,r,s,sorted(P.items())))+"\n").encode())
 h=8 if split else 7
 assert all(v[3:]==(0,0) for v in P.values())
 assert all(not sum(e[h:]) or (sum(e)==1 and not any(v[1:])) for e,v in P.items())
 assert all(not v[1] or not sum(e[5 if split else 7:]) for e,v in P.items())
 if split:assert all(not v[2] for v in P.values())
 else:assert all(not v[2] or not sum(e[2:]) for e,v in P.items())
 pars=split8(P) if split else [(None,gen8(P))]
 if split:assert len(pars)==(21 if s in ((5,9),(4,5))[side] else 10)
 live[side,s,split]=0
 n=13 if split else 12
 for z,par in pars:
  Q,G=nine(rec,g,par,1,2,3 if split else 2,3)
  c=Q.get((0,)*n,(0,)*5)
  assert all(not v[4] and (not sum(e) or not v[3]) for e,v in Q.items())
  row=29 if split else 30
  fail=c[row-27]
  if split:assert not c[3] and all(not sum(e) or not v[2] for e,v in Q.items())
  else:assert fail==(10-2*s if side==0 else 7-s)%p
  if fail:
   if (side,split,row) not in seen:
    seen.add((side,split,row))
    print("constant veto",side,s,row,fail,bad(G,(0,)*n,row,fail))
   continue
  live[side,s,split]+=1
  assert any(slopes(Q,0,n,range(n-4,n)))
  assert all(not sum(e[-4:]) or (sum(e)==1 and not any(v[1:])) for e,v in Q.items())
  x=(0,)*n
  if split:
   assert any(slopes(Q,1,n,(1,2)))
   assert all(not v[1] or not sum(e[1:]) or sum(e)==1 for e,v in Q.items())
   x=move(Q,1,x,(1,2))
  else:
   assert any(slopes(Q,2,n,(1,2)))
   assert all(not v[2] or (sum(e)<=1 and not sum(e[3:])) for e,v in Q.items())
   assert any(slopes(Q,1,n,range(3,8)))
   assert all(not v[1] or not sum(e[3:]) or sum(e)==1 for e,v in Q.items())
   x=move(Q,1,move(Q,2,x,(1,2)),range(3,8))
  if (side,split) not in seen:
   seen.add((side,split))
   control(rec,G,Q,x,(side,s,split,z))
counts=[[live[i,s,True] for s in range(p)] for i in (0,1)]
n0=sum(v for (i,s,b),v in live.items() if not b)
n1=sum(map(sum,counts))
assert counts==[[0,1,2,0,2,0,1,2,0,3,0],[0,0,1,2,3,0,1,0,2,0,2]]
assert (n0,n1,sum(bool(v) for v in live.values()))==(2,22,14)
print("split counts by s",counts)
print("parents",sum(bool(v) for v in live.values()),"branches",n0,n1)
print("rank3 p9",n0*p**20+n1*p**22)
assert ledger.hexdigest()=="6418a27bc29ec6820a052abae86e86686fc81bf9eefff9ea020e9fd6e943a0ba"
