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
assert sha256(SRC.encode()).hexdigest()==(
  "277f20025fb32d7680c535985fa05588c589bcbc7a845840b0ed08a2f75b0d40")
env={}
exec(SRC,env)
p,residual,k_orig=env["p"],env["residual"],env["k"]
seed=(1,1,4,5,3,4,0,0,8,1,4,6,1,5,0,0,
      5,1,2,4,4,9,0,0,9,10,5,5,1,2,0,0)

def F(x,mod):
  y=[[k_orig[i]]+list(x[8*i:8*i+8]) for i in range(4)]
  return tuple(residual(y,mod,twist=1))+((x[0]-1)%mod,)

def frame(A):
  n,m=len(A[0]),len(A)
  R=[list(row)+[int(i==j) for j in range(m)] for i,row in enumerate(A)]
  piv=[]
  for j in range(n):
    i=len(piv)
    t=next((t for t in range(i,m) if R[t][j]%p),None)
    if t is None:continue
    R[i],R[t]=R[t],R[i]
    a=pow(R[i][j],-1,p)
    R[i]=[a*x%p for x in R[i]]
    for t,row in enumerate(R):
      if t!=i and row[j]%p:
        R[t]=[(x-row[j]*y)%p for x,y in zip(row,R[i])]
    piv.append(j)
  def solve(b):
    c=[sum(x*y for x,y in zip(row[n:],b))%p for row in R]
    if any(c[len(piv):]):return None
    z=[0]*n
    for j,a in zip(piv,c):z[j]=a
    return z
  return piv,solve

def dot(a,b):
  return sum(x*y for x,y in zip(a,b))

def unit(n,j):
  return tuple(int(i==j) for i in range(n))

def add(a,b,c):
  return tuple(x+c*y for x,y in zip(a,b))

def quo(v,q):
  assert all(a%q==0 for a in v)
  return tuple(a//q for a in v)

def digit(x,L):
  q=p**L
  f=F(x,p*q)
  return [tuple((v-u)%(p*q)//q for u,v in zip(f,F(add(x,unit(32,j),q),p*q)))
          for j in range(32)],quo(f,q)

cols,_=digit(seed,1)
J0=list(zip(*cols))
piv,_=frame(J0)
rows,_=frame(cols)
free=[j for j in range(32) if j not in piv]
out=[i for i in range(33) if i not in rows]
assert len(piv)==25 and free==list(range(25,32))
assert out==[14,15,26,27,28,29,30,31]
_,regular=frame([[J0[i][j] for j in piv] for i in rows])
hX=(76,82,115,23,13,44,0)

def graph(h,L):
  x=list(seed)
  for j,t in zip(free,h):x[j]=t%p**L
  for d in range(1,L):
    q=p**d
    f=F(x,p*q)
    assert all(f[i]%q==0 for i in rows)
    step=regular([-f[i]//q for i in rows])
    for j,b in zip(piv,step):x[j]=(x[j]+q*b)%p**L
  f=F(x,p**L)
  assert all(f[i]==0 for i in rows)
  return tuple(f[i] for i in out),tuple(x)

from math import comb

def nodes(n,d):
  return [a for a in product(range(d+1),repeat=n) if sum(a)<=d]

def lin(x,K,u):
  return tuple(a+dot(col,u) for a,col in zip(x,zip(*K)))

def packet(fun,N):
  table={e:fun(e) for e in N}
  ans={}
  for e in N:
    vals=[0]*len(table[e])
    for f in product(*(range(k+1) for k in e)):
      w=(-1)**(sum(e)-sum(f))
      for a,b in zip(e,f):w*=comb(a,b)
      for i,v in enumerate(table[f]):vals[i]+=w*v
    v=tuple(a%p for a in vals)
    if any(v):ans[e]=v
  return ans

def nvalue(P,v,n):
  ans=[0]*n
  for e,co in P.items():
    t=1
    for i,k in zip(v,e):
      t*=comb(i,k) if i>=0 else (-1)**k*comb(k-i-1,k)
    for i,a in enumerate(co):ans[i]+=t*a
  return tuple(ans)

def fieldq(P,j,d,l=0):
  c=0
  b=[0]*d
  A=[[0]*d for _ in range(d)]
  M=[[0]*(d+1) for _ in range(l)]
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
        i=u.index(2)
        b[i]-=6*a
        A[i][i]+=6*a
      else:
        i,k=[i for i,t in enumerate(u) if t]
        A[i][k]+=6*a
        A[k][i]+=6*a
    else:raise AssertionError(e)
  return (c,[x%p for x in b],[[x%p for x in r] for r in A]),M

def iszero(q):
  c,b,A=q
  return not c and not any(b) and not any(map(any,A))

def qval(q,u):
  c,b,A=q
  return (c+dot(b,u)+dot(u,[dot(row,u) for row in A]))%p

def mval(M,u):
  return tuple((m[0]+dot(m[1:],u))%p for m in M)

def pull(q,w,K):
  c,b,A=q
  Aw=[dot(a,w) for a in A]
  AK=[[dot(a,k) for a in A] for k in K]
  return ((c+dot(b,w)+dot(w,Aw))%p,
          [(dot(b,k)+2*dot(Aw,k))%p for k in K],
          [[dot(k,v)%p for v in AK] for k in K])

def affine(mat,b,n=7):
  piv,solve=frame(mat)
  x=solve(b)
  if x is None:return None,None
  K=[add(solve([-row[j] for row in mat]),unit(n,j),1)
     for j in range(n) if j not in piv]
  return x,K

E=(3,4,9,1,0,0)
basis=[(9,4,9,5,1,0),(8,0,3,6,0,1),(9,5,1,0,0,0),
       (10,3,0,1,0,0),(4,4,1,0,0,0),(2,4,0,1,0,0)]
Z=(0,)*7

def z_at(side,rank,s,r):
  t,a=(r,(8,7)[side]) if rank==2 else (0,r)
  b=a+8 if side==0 else 2-2*a
  y=lin(E,basis,(s,t,a,b,0,0) if side==0 else (s,t,0,0,a,b))
  return (-dot((2,6,4,9,0,7),y),)+y

def fg(z,L,*digits):
  h=add(hX,z,p)
  for j,v in enumerate(digits,2):h=add(h,v,p**j)
  return graph(h,L)

def squarecut(q):
  c,b,A=q
  j=next(i for i in range(len(b)) if A[i][i])
  d,B=A[j][j],A[j]
  di=pow(d,-1,p)
  assert all(A[i][k]==di*B[i]*B[k]%p
             for i,k in product(range(len(b)),repeat=2))
  t=b[j]*di%p
  assert all(v==t*u%p for u,v in zip(B,b)) and c==3*t*t*d%p
  return B,-6*t*d

def fifth(side,rank,s,r):
  z=z_at(side,rank,s,r)
  f,_=fg(z,4)
  c4=quo(f,p**3)
  hs=(2,3) if rank==2 else (0,2,3)
  ds=[quo(tuple((a-b)%p**4 for a,b in zip(fg(z,4,unit(7,j))[0],f)),p**3)
      for j in range(7)]
  J0=list(zip(*ds))
  ix=[i for i in range(8) if i not in hs]
  assert all(not any(J0[i]) and c4[i]==0 for i in ix)
  J=[J0[i] for i in hs]
  assert len(frame(J)[0])==rank
  w0,K=affine(J,[-c4[i] for i in hs])
  l=len(K)
  def eval5(u):
    f,_=fg(z,5,lin(w0,K,u))
    return quo(tuple(f[i] for i in ix),p**4)
  P=packet(eval5,nodes(l,2))
  Q={i:fieldq(P,j,l)[0] for j,i in enumerate(ix)}
  assert all(iszero(Q[i]) for i in (4,5,6,7))
  if rank==2:b,c=squarecut(Q[1])
  else:
    c,b,A=Q[1]
    assert any(b) and not any(map(any,A))
    c=-c
  x,L=affine([b],[c],l)
  if rank==2:assert iszero(pull(Q[0],x,L))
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
    v=lin(nvalue(V,u,7),K,y)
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

def zero_plane(q):
  c,b,A=q
  n=len(b)
  x,L=affine(A,[-6*v for v in b],n)
  assert x is not None and len(L)==n-2 and qval(q,x)==0
  D=next(d for i in range(n) for j in range(i)
         if (d:=(A[i][i]*A[j][j]-A[i][j]**2)%p))
  assert (-D)%p not in {a*a%p for a in range(p)}
  return x,L

def seventh(rec,chart,ub,W,yfn,l):
  _,hs,J,_,_,K=rec
  d,m=len(W),len(K)
  assert d==2
  _,solve=frame(J)
  def xy(u,y):
    x=lin(ub,W,u)
    return x,yfn(x,y)
  def head(q):
    f,_=chart(*xy(q[:d],q[d:]),6)
    return quo(tuple(f[i] for i in hs),p**5)
  def bn(n):return [u+(0,)*l for u in nodes(d,n)]
  def mn(n):return [u+unit(l,i) for u in nodes(d,n) for i in range(l)]
  P={e:solve([-c for c in v]) for e,v in packet(head,bn(3)+mn(1)).items()}
  def lift(u,y,k,L=7,T=Z):
    q=lin(nvalue(P,u+y,7),K,k)
    return chart(*xy(u,y),L,q,T)
  ix=[i for i in range(8) if i not in hs]
  def carry(q):
    f,_=lift(q[:d],q[d:d+l],q[d+l:])
    return quo(tuple(f[i] for i in ix),p**6)
  N=[b+(0,)*m for b in bn(4)+mn(2)]
  N+=[(0,)*d+y+(0,)*m for y in nodes(l,2) if sum(y)==2]
  N+=[u+(0,)*l+unit(m,i) for u in nodes(d,1) for i in range(m)]
  assert len(N)==(75 if m==5 else 51)
  return packet(carry,N),lift

def gate7(side,r,s,rank):
  rec=fifth(side,rank,s,r)
  Q,chart=sixth(rec)
  if rank==2:
    c,L=zero_plane(Q[1][0])
    assert not any(map(any,Q[1][1])) and iszero(Q[4][0])
    assert iszero(pull(Q[0][0],c,L)) and not any(mval(Q[0][1],c))
    assert all(not dot(row[1:],k)%p for row in Q[0][1] for k in L)
    P,lift=seventh(rec,chart,c,L,lambda x,y:y,5)
    assert all(v[2:]==(0,)*4 and not sum(e[7:]) for e,v in P.items())
    J={e[:7]:v[:2] for e,v in P.items()}
    q14,q15=(fieldq(J,i,7)[0] for i in (0,1))
    c,L=zero_plane(q15)
    assert iszero(pull(q14,c,L))
    assert len(frame([k[:2] for k in L])[0])==1
    j=next(j for j in range(2) if any(k[j] for k in L))
    b=next(k for k in L if k[j])
    B=tuple(v*pow(b[j],-1,p)%p for v in b)
    D=[tuple((v-u*k[j])%p for v,u in zip(k,B)) for k in L if k is not b]
    assert len(D)==4 and all(k[:2]==(0,0) for k in D)
    def digits(u,y,k):
      x=lin(c,[B]+D,u+y)
      return x[:2],x[2:],k
    return rec,lift,digits,1,4,5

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
    c,b,A=q15
    z=[0]*4
    z[i6]=-b6*(c+dot(b,x)+dot(x,[dot(a,x) for a in A]))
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
  q,c28=(fieldq(C,j,5)[0] for j in (0,1))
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
    c,b,A=q
    z=[0]*4
    z[j7]=-inv7*(c+dot(b,x)+dot(x,[dot(a,x) for a in A]))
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
    v=lin(nvalue(P,t[:n],7),K,t[n:])
    f,x=lift(*xyz(t),L=L,T=v)
    if not any(T):return f,x
    return graph(tuple(x[i]+p**6*a for i,a in zip(free,T)),L)
  ix=[i for i in range(8) if i not in hs]
  def value(t):
    f,_=g(t)
    return quo(tuple(f[i] for i in ix),p**7)
  N=[e+(0,)*len(K) for e in ns(5,0,0)+ns(3,1,0)+ns(1,2,0)+ns(2,0,1)+ns(0,1,1)]
  N += [u+(0,)*(l+m)+unit(len(K),i) for u in nodes(d,1) for i in range(len(K))]
  return packet(value,N),g

def veto(g,t,row=None,c0=None):
  _,x=g(t,7)
  cols,c=digit(x,7)
  if row is not None:assert c[row]==c0 and all(col[row]==0 for col in cols)
  assert frame(list(zip(*cols)))[1]([-a for a in c]) is None
  return x

def witness(rec,g,t,bad,tag):
  _,hs,J,*_=rec
  f,_=g(t)
  c=quo(f,p**7)
  T,_=affine(J,[-c[i] for i in hs])
  f,x=g(t,T=T)
  assert not any(f) and not any(F(x,p**8))
  xb=veto(g,bad)
  assert tuple(a%p**2 for a in x)==tuple(a%p**2 for a in xb)
  print(tag,"original p8",x,"rejected original p7",xb)

def cut(P,i,d):
  return fieldq({e[:d]:v[i:i+1] for e,v in P.items() if not sum(e[d:])},0,d)[0]

hist=[0]*5
total=0
for side,rank in product((0,1),(2,3)):
  rs=((8,6)[side],) if rank==2 else ((2,5,6),(0,9))[side]
  for r,s in product(rs,range(p)):
    rec,lift,digits,d,l,m=gate7(side,r,s,rank)
    P,g=eighth(rec,lift,digits,d,l,m)
    n=d+l+m+(7-rank)
    if rank==2:
      assert all(not any(v[2:]) and not sum(e[10:]) for e,v in P.items())
      assert all(not v[1] or not sum(e[5:]) for e,v in P.items())
      q=cut(P,1,5)
      c,L=zero_plane(q)
      for e,v in P.items():
        if v[0] and sum(e[5:]):
          assert sum(e[5:])==1 and sum(e[:5])<=1
        elif v[0]:assert sum(e[:5])<=3
      for j in range(5):
        slope=tuple(P.get(unit(5,i)+unit(5,j)+(0,)*5,(0,)*6)[0] for i in range(5))
        a=P.get((0,)*5+unit(5,j)+(0,)*5,(0,)*6)[0]
        assert (a+dot(slope,c))%p==0 and all(not dot(slope,k)%p for k in L)
      for u in nodes(3,3):
        assert g(lin(c,L,u)+(0,)*10)[0][0]==0
      hist[0]+=1
      total+=p**25
      if s==0:
        b=next(add(c,unit(5,j),1) for j in range(5) if qval(q,add(c,unit(5,j),1)))
        witness(rec,g,tuple(c)+(0,)*10,tuple(b)+(0,)*10,("rank2",side))
      continue

    assert all(v[4]==0 and (not sum(e) or not v[3]) for e,v in P.items())
    ob=P.get((0,)*n,(0,)*5)[3]
    assert ob==(4 if side==0 and r==2 else 0)
    if ob:
      hist[4]+=1
      if s==0:print("row30 veto",veto(g,(0,)*n,30,4))
      continue
    h=n-4
    slope=[P.get((0,)*h+unit(4,j),(0,)*5)[0] for j in range(4)]
    assert any(slope)
    assert all(not sum(e[h:]) or (not any(v[1:]) and sum(e)==1) for e,v in P.items())
    assert all(not v[2] or not sum(e[2:]) for e,v in P.items())
    co,bo,Ao=cut(P,2,2)
    assert not any(map(any,Ao))
    c,b,A=cut(P,1,h)
    if l==2:
      assert any(bo) and any(b[2:]) and not any(map(any,A[2:]))
      hist[1]+=1
      total+=p**19
      u=tuple(affine([bo],[-co],2)[0])
      w=u+tuple(affine([b[2:]],[-qval((c,b,A),u+(0,)*(h-2))],h-2)[0])
    else:
      assert not co and not any(bo)
      assert not any(b[5:]) and not any(map(any,A[5:]))
      q=cut(P,1,5)
      c,b,A=q
      w,L=affine(A,[-6*v for v in b],5)
      assert w is not None and len(L)==3
      i,j=next((i,j) for i in range(5) for j in range(i) if (A[i][i]*A[j][j]-A[i][j]**2)%p)
      assert pow((A[i][j]**2-A[i][i]*A[j][j])%p,5,p)==1
      zero=qval(q,w)==0
      if zero:print("central",side,s)
      hist[2+zero]+=1
      total+=(21 if zero else 10)*p**20
    if s==0 and l==2:
      b=nvalue(P,w+(0,)*4,5)[0]
      t=tuple(affine([slope],[-b],4)[0])
      j=next(i for i,v in enumerate(slope) if v)
      witness(rec,g,w+t,w+add(t,unit(4,j),1),("rank3",side,r))

assert hist==[22,22,18,4,11]
assert total==22*p**25+22*p**19+264*p**20
print("strata",hist,"live parents",sum(hist[:4]))
print("extendible p7, p8 roots",total//p**7,total)
