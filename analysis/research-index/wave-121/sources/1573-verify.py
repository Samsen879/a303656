from math import gcd
A=3**540-3**113+7986363
B=27**27*A**7-7**7*20**20
t=5**10
C,r=divmod(t**27-t**20+A,441*39929)
assert r==0 and C.bit_length()==832
assert (A%9,A%8,B%3,B%8)==(6,1,2,3)
assert gcd(C,2*A*B*5)==1
def jac(a,n):
 a%=n;r=1
 while a:
  while a%2==0:
   a//=2
   if n%8 in (3,5): r=-r
  if a%4==n%4==3:r=-r
  a,n=n%a,a
 return r if n==1 else 0
Gdisc=-A**19*B
Fdisc=-4**27*A*Gdisc**2
assert (jac(Gdisc,C),jac(Fdisc,C),jac(B,C))==(-1,1,-1)
def degrees(N,K,p):
 def trim(a):
  while a and not a[-1]:a.pop()
  return a
 def divrem(a,b):
  a=trim([x%p for x in a])
  ib=pow(b[-1],-1,p)
  while len(a)>=len(b):
   j=len(a)-len(b);v=a[-1]*ib%p
   for k,x in enumerate(b): a[j+k]=(a[j+k]-v*x)%p
   trim(a)
  return a
 def pgcd(a,b):
  while b:a,b=b,divrem(a,b)
  return a
 G=[0]*(N+1);G[0]=A%p;G[K]=-1%p;G[N]=1
 assert len(pgcd(G,trim([j*G[j]%p for j in range(1,N+1)])))==1
 def mul(a,b):
  c=[0]*(len(a)+len(b)-1)
  for i,x in enumerate(a):
   for j,y in enumerate(b): c[i+j]+=x*y
  for j in range(len(c)-1,N-1,-1):
   x=c[j]%p;c[j-N+K]+=x;c[j-N]-=A*x
  return [x%p for x in c[:N]]+[0]*max(0,N-len(c))
 def powmod(a,j):
  b=[1]
  while j:
   if j&1:b=mul(a,b)
   a=mul(a,a);j//=2
  return b
 y=[0,1]+[0]*(N-2);v=y
 ds=[]
 for i in range(1,N+1):
  v=powmod(v,p)
  d=len(pgcd(G,trim([(x-y0)%p for x,y0 in zip(v,y)])))-1
  d-=sum(j for j in ds if i%j==0)
  assert d>=0 and d%i==0
  ds += [i]*(d//i)
 return ds
assert degrees(27,20,2)==[8,19]
assert degrees(27,20,5)==[10,17]
assert degrees(27,20,19)==[1,3,5,18]
assert degrees(54,40,19)==[1,1,5,5,6,36]
assert (6**54-6**40+A)%19==0 and C%19==18
print("native degree profiles and Jacobi signs (-1,+1,-1) verified")
