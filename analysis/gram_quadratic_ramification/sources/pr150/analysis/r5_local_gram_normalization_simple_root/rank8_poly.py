"""Small exact F_11 polynomial kernel for the standalone degree-twelve replay.
Factorization is deterministic Berlekamp plus recursive repeated-factor handling.
Every returned factorization is checked by product and Rabin irreducibility tests.
"""
from collections import Counter
p=11

def trim(a):
 a=[x%p for x in a]
 while a and not a[-1]:a.pop()
 return a

def add(a,b,c=1):return trim([(a[i] if i<len(a) else 0)+c*(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))])
def scale(a,c):return trim([x*c for x in a])
def mul(a,b):
 if not a or not b:return []
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]+=x*y
 return trim(c)
def division(a,b):
 a=trim(a);b=trim(b);assert b
 c=[0]*max(0,len(a)-len(b)+1);iv=pow(b[-1],-1,p)
 while len(a)>=len(b):
  j=len(a)-len(b);z=a[-1]*iv%p;c[j]=z
  for k,x in enumerate(b):a[j+k]=(a[j+k]-z*x)%p
  a=trim(a)
 return trim(c),a
def div(a,b):
 c,r=division(a,b);assert not r
 return c
def rem(a,b):return division(a,b)[1]
def monic(a):return scale(a,pow(a[-1],-1,p))
def gcd(a,b):
 while b:a,b=b,rem(a,b)
 return monic(a) if a else []
def power(a,n,f):
 b=[1]
 while n:
  if n&1:b=rem(mul(b,a),f)
  a=rem(mul(a,a),f);n//=2
 return b
def kernel(A):
 A=[[x%p for x in row] for row in A];n=len(A[0]);piv=[]
 for j in range(n):
  i=len(piv);h=next((h for h in range(i,len(A)) if A[h][j]),None)
  if h is None:continue
  A[i],A[h]=A[h],A[i];z=pow(A[i][j],-1,p);A[i]=[x*z%p for x in A[i]]
  for h in range(len(A)):
   if h!=i:
    z=A[h][j];A[h]=[(x-z*y)%p for x,y in zip(A[h],A[i])]
  piv.append(j)
 out=[]
 for j in range(n):
  if j in piv:continue
  v=[0]*n;v[j]=1
  for i,k in enumerate(piv):v[k]=-A[i][j]%p
  out.append(v)
 return out

def _factor(f):
 f=monic(f);n=len(f)-1
 if n==0:return []
 if n==1:return [f]
 df=trim([j*f[j] for j in range(1,len(f))])
 if not df:
  assert all(j%p==0 or z==0 for j,z in enumerate(f))
  h=[f[j] for j in range(0,len(f),p)]
  return [g for g in _factor(h) for _ in range(p)]
 g=gcd(f,df)
 if len(g)>1:return _factor(div(f,g))+_factor(g)
 xp=power([0,1],p,f);fj=[1];cols=[]
 for j in range(n):
  col=fj+[0]*(n-len(fj));col[j]=(col[j]-1)%p;cols.append(col)
  fj=rem(mul(fj,xp),f)
 basis=kernel(list(map(list,zip(*cols))))
 if len(basis)==1:return [f]
 out=[f]
 for h in basis:
  for c in range(p):
   newer=[]
   for u in out:
    g=gcd(u,add(rem(h,u),[c],-1))
    if 1<len(g)<len(u):newer.extend((g,div(u,g)))
    else:newer.append(u)
   out=newer
  if len(out)==len(basis):break
 assert len(out)==len(basis)
 return out

def irreducible(f):
 n=len(f)-1
 if n<1:return False
 x=rem([0,1],f);h=x;seq={0:x}
 for j in range(1,n+1):h=power(h,p,f);seq[j]=h
 if seq[n]!=x:return False
 primes=[];m=n;q=2
 while q*q<=m:
  if m%q==0:
   primes.append(q)
   while m%q==0:m//=q
  q+=1
 if m>1:primes.append(m)
 return all(gcd(f,add(seq[n//q],x,-1))==[1] for q in primes)

def factor(f):
 f=trim(f);assert f
 out=Counter(tuple(g) for g in _factor(f))
 product=[1]
 for g,e in out.items():
  assert irreducible(list(g))
  for j in range(e):product=mul(product,list(g))
 assert product==monic(f)
 return [(list(g),e) for g,e in sorted(out.items())]

def root(a,c0):
 a=trim(a)
 if not a:return [] if c0==0 else None
 if len(a)>9 or a[0]!=c0*c0%p:return None
 m=(len(a)-1)//2
 if 2*m!=len(a)-1:return None
 out=[c0]
 for j in range(1,m+1):out.append((a[j]-sum(out[k]*out[j-k] for k in range(1,j)))*pow(2*c0,-1,p)%p)
 return trim(out) if mul(out,out)==a else None

