from hashlib import sha256
from itertools import product
from math import comb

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

def nodes(weights,cut):
  return [a for a in product(*(range(1+cut//w) for w in weights))
          if dot(a,weights)<=cut]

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

def Nvalue(P,v,n):
  ans=[0]*n
  for e,co in P.items():
    t=1
    for i,k in zip(v,e):
      t*=comb(i,k) if i>=0 else (-1)**k*comb(k-i-1,k)
    for i,a in enumerate(co):ans[i]+=t*a
  return tuple(ans)

def fieldq(P,j,d,l):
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

def z_at(side,s,t):
  a=(8,7)[side]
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

def fifth(side,s,r):
  z=z_at(side,s,r)
  f,_=fg(z,4)
  c4=quo(f,p**3)
  hs=(2,3)
  ds=[quo(tuple((a-b)%p**4 for a,b in zip(fg(z,4,unit(7,j))[0],f)),p**3)
      for j in range(7)]
  J0=list(zip(*ds))
  ix=[i for i in range(8) if i not in hs]
  assert all(not any(J0[i]) and c4[i]==0 for i in ix)
  J=[J0[i] for i in hs]
  assert len(frame(J)[0])==2
  w0,K=affine(J,[-c4[i] for i in hs])
  def eval5(u):
    f,_=fg(z,5,lin(w0,K,u))
    return quo(tuple(f[i] for i in ix),p**4)
  P=packet(eval5,nodes((1,)*5,2))
  Q={i:fieldq(P,j,5,0)[0] for j,i in enumerate(ix)}
  assert all(iszero(Q[i]) for i in (4,5,6,7))
  b,c=squarecut(Q[1])
  x,L=affine([b],[c],5)
  assert iszero(pull(Q[0],x,L))
  return z,hs,J,lin(w0,K,x),[lin(Z,K,v) for v in L],K

def sixth(rec):
  z,hs,J,w0,W,K=rec
  d,l=len(W),len(K)
  _,solve=frame(J)
  def head5(u):
    f,_=fg(z,5,lin(w0,W,u))
    return quo(tuple(f[i] for i in hs),p**4)
  V={e:solve([-a for a in v]) for e,v in packet(head5,nodes((1,)*d,2)).items()}
  def chart(u,y,level,T=Z,S=Z):
    return fg(z,level,lin(w0,W,u),lin(Nvalue(V,u,7),K,y),T,S)
  ix=[i for i in range(8) if i not in hs]
  def val(q):
    f,_=chart(q[:d],q[d:],6)
    return quo(tuple(f[i] for i in ix),p**5)
  ns=[u+(0,)*l for u in nodes((1,)*d,3)]
  ns += [u+unit(l,i) for u in nodes((1,)*d,1) for i in range(l)]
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
  def bn(n):return [u+(0,)*l for u in nodes((1,)*d,n)]
  def mn(n):return [u+unit(l,i) for u in nodes((1,)*d,n) for i in range(l)]
  P={e:solve([-c for c in v]) for e,v in packet(head,bn(3)+mn(1)).items()}
  def lift(u,y,k,L=7,T=Z):
    q=lin(Nvalue(P,u+y,7),K,k)
    return chart(*xy(u,y),L,q,T)
  ix=[i for i in range(8) if i not in hs]
  def carry(q):
    f,_=lift(q[:d],q[d:d+l],q[d+l:])
    return quo(tuple(f[i] for i in ix),p**6)
  N=[b+(0,)*m for b in bn(4)+mn(2)]
  N+=[(0,)*d+y+(0,)*m for y in nodes((1,)*l,2) if sum(y)==2]
  N+=[u+(0,)*l+unit(m,i) for u in nodes((1,)*d,1) for i in range(m)]
  assert len(N)==75
  return packet(carry,N),lift

def gate7(side,r,s):
  rec=fifth(side,s,r)
  Q,chart=sixth(rec)
  c,L=zero_plane(Q[1][0])
  assert not any(map(any,Q[1][1])) and iszero(Q[4][0])
  assert iszero(pull(Q[0][0],c,L)) and not any(mval(Q[0][1],c))
  assert all(not dot(row[1:],k)%p for row in Q[0][1] for k in L)
  P,lift=seventh(rec,chart,c,L,lambda x,y:y,5)
  assert all(v[2:]==(0,)*4 and not sum(e[7:]) for e,v in P.items())
  J={e[:7]:v[:2] for e,v in P.items()}
  q14,q15=(fieldq(J,i,7,0)[0] for i in (0,1))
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

def eighth(rec,lift,digits,d,l,m):
  _,hs,J,_,_,K=rec
  _,solve=frame(J)
  n=d+l+m
  def xyz(t):return digits(t[:d],t[d:d+l],t[d+l:n])
  def head(t):
    f,_=lift(*xyz(t))
    return quo(tuple(f[i] for i in hs),p**6)
  def ns(a,b,c):
    return [x+y+z for x in nodes((1,)*d,a) for y in nodes((1,)*l,b) if sum(y)==b
            for z in nodes((1,)*m,c) if sum(z)==c]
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
  N=[e+(0,)*len(K) for e in ns(5,0,0)+ns(3,1,0)+ns(1,2,0)+ns(2,0,1)+ns(0,1,1)]
  N += [u+(0,)*(l+m)+unit(len(K),i) for u in nodes((1,)*d,1) for i in range(len(K))]
  return packet(value,N),g

def cut(P,i,d):
  return fieldq({e[:d]:v[i:i+1] for e,v in P.items() if not sum(e[d:])},0,d,0)[0]

def split1(L):
  b=next(v for v in L if v[0])
  B=tuple(a*pow(b[0],-1,p)%p for a in b)
  H=[tuple((a-y*v[0])%p for a,y in zip(v,B)) for v in L if v is not b]
  assert all(not v[0] for v in H)
  return [B]+H

def ninth(rec,g,c,L):
  _,hs,J,*_,K=rec
  B=split1(L)
  _,solve=frame(J)
  def arg(t):return lin(c,B,t[:3])+t[3:13]
  def head(t):
    f,_=g(arg(t))
    return quo(tuple(f[i] for i in hs),p**7)
  def ns(a,b,c,d):
    return [(i,)+u+v+w for i in range(a+1) for u in nodes((1,)*2,b) if sum(u)==b
            for v in nodes((1,)*5,c) if sum(v)==c for w in nodes((1,)*5,d) if sum(w)==d]
  H=ns(5,0,0,0)+ns(3,1,0,0)+ns(1,2,0,0)+ns(2,0,1,0)+ns(0,1,1,0)+ns(1,0,0,1)
  P={e:solve([-v for v in a]) for e,a in packet(head,H).items()}
  def g9(t,L=9,U=Z):
    T=lin(Nvalue(P,t[:13],7),K,t[13:])
    f,x=g(arg(t),L,T)
    if not any(U):return f,x
    return graph(tuple(x[i]+p**7*a for i,a in zip(free,U)),L)
  ix=[i for i in range(8) if i not in hs]
  def val(t):
    f,_=g9(t)
    return quo(tuple(f[i] for i in ix),p**8)
  N0=ns(6,0,0,0)+ns(4,1,0,0)+ns(2,2,0,0)+ns(0,3,0,0)+ns(3,0,1,0)+ns(1,1,1,0)
  N0+=ns(0,0,2,0)+ns(2,0,0,1)+ns(0,1,0,1)
  N=[e+(0,)*5 for e in N0]+[e+unit(5,i) for e in ns(1,0,0,0) for i in range(5)]
  assert len(H)==55 and len(N)==120
  return packet(val,N),g9

def kform(P,i,u):
  D={}
  for e,v in P.items():
    w=v[i]
    for a,b in zip(u,e[:3]):w*=comb(a,b)
    j=e[3:8]
    D[j]=((D.get(j,(0,))[0]+w)%p,)
  return fieldq(D,0,5,0)[0]

def op(P):
  A=kform(P,1,(0,)*3)[2]
  p0,solve=frame(A)
  assert p0==[0] and A[0][0]
  d=A[0][0]
  _,K=affine(A,[0]*5,5)
  B=[unit(5,0)]+K
  def C(u):
    q=kform(P,1,u)
    assert A==q[2]
    x=solve([-6*v for v in q[1]])
    assert x is not None
    r=pull(kform(P,0,u),x,B)
    return (qval(q,x),r[0],*r[1],*(a for row in r[2] for a in row))
  G=packet(C,nodes((1,)*3,4))
  const=G.get((0,)*3,(0,)*32)
  A0=[tuple(const[7+5*i:12+5*i]) for i in range(5)]
  assert all(not sum(e) or not any(v[7:]) for e,v in G.items())
  c,b,H=fieldq({e:(v[0],) for e,v in G.items()},0,3,0)[0]
  j=next(j for j in range(3) if H[j][j])
  a=H[j][j]
  ll=[v*pow(a,-1,p)%p for v in H[j]]
  assert H==[[a*v*w%p for v in ll] for w in ll]
  beta=b[j]
  assert b==[beta*v%p for v in ll]
  assert pow(-a*d%p,5,p)==p-1 and (c-3*beta**2*pow(a,-1,p))%p
  roots=[(e,t) for e,t in product(range(p),repeat=2) if (c+beta*e+a*e*e+d*t*t)%p==0]
  assert len(roots)==p+1
  return roots,ll,G,A0,solve,B

def fibre(e,t,ll,G,A):
  base,L=affine([ll],[e],3)
  def co(y):
    v=Nvalue(G,lin(base,L,y),32)
    return ((v[1]+t*v[2]+t*t*A[0][0])%p,
            *((v[3+j]+2*t*A[0][1+j])%p for j in range(4)))
  P=packet(co,nodes((1,1),4))
  c=P.get((0,0),(0,)*5)
  for j in range(2):
    z=unit(2,j)
    q=P.get(z,(0,)*5)
    if q[0] and all(f[j]==0 or (f==z and not any(v[1:])) for f,v in P.items()):
      return "low",j,q[0],base,L,c[0]
  D=[row[1:] for row in A[1:]]+[v[1:] for f,v in P.items() if sum(f)]
  _,K=affine(D,[0]*len(D),4)
  for v in K:
    if dot(c[1:],v)%p:return "high",v,dot(c[1:],v)%p,base,L,c[0]

def control(Q,g,rec,solve,B,t,choice,tag):
  name,j,coef,base,L,const=choice
  a=-const*pow(coef,-1,p)%p
  def point(a):
    y=add((0,0),unit(2,j),a) if name=="low" else (0,0)
    z=add((0,)*4,j,a) if name=="high" else (0,)*4
    u=lin(base,L,y)
    center=solve([-6*b for b in kform(Q,1,u)[1]])
    return u+lin(center,B,(t,)+z)+(0,)*10
  _,hs,J,*_=rec
  good,bad=point(a),point((a+1)%p)
  f,_=g(good)
  c=quo(f,p**8)
  V,_=affine(J,[-c[i] for i in hs])
  f,x=g(good,U=V)
  assert not any(f) and not any(F(x,p**9))
  _,xb=g(bad,L=8)
  assert tuple(v%p**2 for v in x)==tuple(v%p**2 for v in xb)
  cols,c=digit(xb,8)
  assert frame(list(zip(*cols)))[1]([-v for v in c]) is None
  print(tag,"p9 root",x,"rejected p8 sibling",xb)

ledger=sha256()
seen=set()
hist={"low":0,"high":0}
for side,s in product((0,1),range(p)):
  rec,lift,digits,d,l,m=gate7(side,(8,6)[side],s)
  P,g=eighth(rec,lift,digits,d,l,m)
  ledger.update((repr((side,s,sorted(P.items())))+"\n").encode())
  assert all(not any(v[2:]) and not sum(e[10:]) for e,v in P.items())
  assert all(not v[1] or not sum(e[5:]) for e,v in P.items())
  c,L=zero_plane(cut(P,1,5))
  for e,v in P.items():
    if v[0] and sum(e[5:]):assert sum(e[5:])==1 and sum(e[:5])<=1
    elif v[0]:assert sum(e[:5])<=3
  for j in range(5):
    slope=tuple(P.get(unit(5,i)+unit(5,j)+(0,)*5,(0,)*6)[0] for i in range(5))
    a=P.get((0,)*5+unit(5,j)+(0,)*5,(0,)*6)[0]
    assert (a+dot(slope,c))%p==0 and all(not dot(slope,k)%p for k in L)
  for u in nodes((1,)*3,3):
    assert g(lin(c,L,u)+(0,)*10)[0][0]==0
  Q,g9=ninth(rec,g,c,L)
  assert all(not any(v[2:]) and not sum(e[8:]) for e,v in Q.items())
  assert all(sum(e[3:8])<=2 and sum(e[:3])+2*sum(e[3:8])<=4 for e in Q)
  roots,ell,G,A,solve,B=op(Q)
  for e,t in roots:
    choice=fibre(e,t,ell,G,A)
    assert choice is not None
    name=choice[0]
    hist[name]+=1
    if (side,name) not in seen:
      seen.add((side,name))
      control(Q,g9,rec,solve,B,t,choice,(side,s,name))
assert len(seen)==4 and hist=={"low":242,"high":22}
assert ledger.hexdigest()=="173be064205583428528ba67470d19983dd9ba3dba3b959f8fb3c9ce8153bbc5"
print("conic fibres",hist)
print("parents",22,"p9 roots",264*p**27)
