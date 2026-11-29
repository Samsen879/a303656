"""A303656 R11 P3: standalone exact native mod121 parent veto at 11^7.
Python standard library only. Run: python3 A303656_R11_P3_minimal.py
The full report proves the precision adapter and all high-digit invariance.
Frozen #202 head: 0dc5998c38910bb4164d6ebc2a61f06e41ea7620.
This checks one complete fixed parent, not every index76 parent or B2328.
"""
from pathlib import Path
from hashlib import sha256
# BEGIN FROZEN EVALUATOR
p=11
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

# END FROZEN EVALUATOR
raw=Path(__file__).read_bytes().split(b'# BEGIN FROZEN EVALUATOR\n',1)[1].split(b'# END FROZEN EVALUATOR',1)[0]
assert sha256(raw).hexdigest()=='277f20025fb32d7680c535985fa05588c589bcbc7a845840b0ed08a2f75b0d40'
p=11;m=p*p
def certify_native_parent():
 w=[1,1328004,865173,515169,411079,743428,1186944,1613964,192757,231404,820869,544098,74021,607405,1372448,1450482,1357220,261212,130935,219466,1045101,792722,1723227,602393,804917,8194,1718407,9004,585,73,66,55]
 R=[0,1,2,3,4,5,6,7,8,9,11,10,12,13,16,17,18,19,20,21,22,23,24,25,32]
 def F(x,q,full=False):
  rows=[[k[i]]+x[8*i:8*i+8] for i in range(4)]
  if full:return residual(rows,q,twist=1,full=True)
  return residual(rows,q,twist=1)+[(x[0]-1)%q]
 def inverse(A,q):
  n=len(A);T=[[a%q for a in row]+[int(i==j) for j in range(n)] for i,row in enumerate(A)]
  for j in range(n):
   i=next(i for i in range(j,n) if T[i][j]%p)
   T[i],T[j]=T[j],T[i];v=pow(T[j][j],-1,q);T[j]=[a*v%q for a in T[j]]
   for i in range(n):
    if i!=j:
     v=T[i][j];T[i]=[(a-v*b)%q for a,b in zip(T[i],T[j])]
  assert all(T[i][j]==int(i==j) for i in range(n) for j in range(n))
  return [row[n:] for row in T]
 assert not any(F(w,p**6))
 cols=[]
 for j in range(32):
  a=w[:];b=w[:];a[j]+=m;b[j]-=m
  cols.append([((a-b)//m)*pow(2,-1,m)%m for a,b in zip(F(a,m*m),F(b,m*m))])
 J=[list(row) for row in zip(*cols)]
 A=inverse([[J[i][j] for j in range(25)] for i in R],m)
 K=[[-sum(A[i][a]*J[R[a]][25+j] for a in range(25))%m for j in range(7)] for i in range(25)]+[[int(i==j) for j in range(7)] for i in range(7)]
 assert all(sum(J[i][a]*K[a][j] for a in range(32))%m==0 for i in range(33) for j in range(7))
 assert all(a%p==0 for i in (15,27) for a in J[i])
 def Y(t):return [w[i]+m*sum(K[i][j]*t[j] for j in range(7)) for i in range(32)]
 zero=[0]*7;es=[[int(i==j) for i in range(7)] for j in range(7)]
 L=[1,3,9,4,8,10,3];G=[0,2,7,2,6,9,8];M=[6,3,7,9,3,9,2]
 dot=lambda a,b:sum(x*y for x,y in zip(a,b))%p
 samples=[zero]+es+[[2*x for x in e] for e in es]+[[int(k==i)+int(k==j) for k in range(7)] for i in range(7) for j in range(i+1,7)]
 for t in samples:
  f=F(Y(t),p**5);assert all(c%p**4==0 for c in f)
  l,g=dot(L,t),dot(G,t)
  assert f[15]//p**4%p==10*l*l%p
  assert f[27]//p**4%p==(g+6*l*l)%p
 # Latent highest coefficients are affine modulo p^4, each divisible by p^3.
 abc=[]
 for t in [zero]+es:
  _,(aa,bb,cc,kk)=F(Y(t),p**4,True)
  top=[aa[16],bb[16],cc[16]];assert all(a%p**3==0 for a in top)
  abc.append([a//p**3%p for a in top])
 base=abc[0];linear=[[(abc[j+1][i]-base[i])%p for j in range(7)] for i in range(3)]
 for t in samples:
  a,b,c=[(base[i]+dot(linear[i],t))%p for i in range(3)]
  assert (a*b-c*c)%p==(10+dot(L,t)*(8+dot(M,t))+4*dot(G,t))%p
 print('K reconstructed and JK=0 mod121 verified (32 by 7).')
 print('latent [constant,linear]:',[(base[i],linear[i]) for i in range(3)])
 print('CERTIFIED entire mod121 parent has N7=0; q15=10L^2, q27=G+6L^2, q31=10+LM+4G')

certify_native_parent()

"""Exact cubic-degree unit certificate for the three authenticated native gates."""
p=11
L=[1,3,9,4,8,10,3]
G=[0,2,7,2,6,9,8]
Mlinear=[6,3,7,9,3,9,2]
assert Mlinear==[(6*l+9*g)%p for l,g in zip(L,G)]
# Thus M=8+6L+9G. Work in the ordinary two-variable coefficient ring F11[L,G].
def multiply(A,B):
 C={}
 for a,x in A.items():
  for b,y in B.items():
   e=tuple(i+j for i,j in zip(a,b));C[e]=(C.get(e,0)+x*y)%p
 return {e:c for e,c in C.items() if c}
def add(A,B):
 C=A.copy()
 for e,c in B.items():C[e]=(C.get(e,0)+c)%p
 return {e:c for e,c in C.items() if c}
P0={(2,0):10}
P1={(0,1):1,(2,0):6}
H={(0,0):10,(1,0):8,(2,0):6,(1,1):9,(0,1):4}
A={(0,0):10,(1,0):3}
B={(0,0):4,(1,0):8}
C={(0,0):9,(0,1):5}
terms=[multiply(A,H),multiply(B,P1),multiply(C,P0)]
assert add(add(terms[0],terms[1]),terms[2])=={(0,0):1}
assert max(sum(e) for term in terms for e in term)==3
# L,G are independent; a constant combination cannot cancel H's nonzero L term.
assert L[0]==1 and G[0]==0 and G[1]==2
assert H[(0,0)]==10 and H[(1,0)]==8
assert P0.get((1,0),0)==P1.get((1,0),0)==0
print('M=8+6L+9G; 1=(10+3L)H+(4+8L)P1+(9+5G)P0 over F11[L,G].')
print('Maximum summand degree 3; the companion proof rules out degree at most 2.')
