from itertools import product
from math import prod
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

def rref(E,n):
 E=[[x%p for x in row] for row in E];piv=[]
 for j in range(n):
  i=len(piv); h=next((h for h in range(i,len(E)) if E[h][j]),None)
  if h is None:continue
  E[h],E[i]=E[i],E[h];iv=pow(E[i][j],-1,p);E[i]=[x*iv%p for x in E[i]]
  for h in range(len(E)):
   if h!=i:
    z=E[h][j];E[h]=[(x-z*y)%p for x,y in zip(E[h],E[i])]
  piv.append(j)
 return E,piv

def solve(E,b):
 n=len(E[0]); R,piv=rref([row+[z] for row,z in zip(E,b)],n)
 if any(row[-1] for row in R[len(piv):]):return None,None
 free=[j for j in range(n) if j not in piv];base=[0]*n
 for i,j in enumerate(piv):base[j]=R[i][-1]
 ker=[]
 for j in free:
  v=[0]*n;v[j]=1
  for i,h in enumerate(piv):v[h]=-R[i][j]%p
  ker.append(v)
 return base,ker

def partial(y,ij,indices,step=1,m=11,divisor=1):
 f=residual(y,m)
 cols=[]
 for i,j in ij:
  z=[row[:] for row in y];z[i][j]+=step
  ff=residual(z,m)
  cols.append([((ff[h]-f[h])//divisor)%p for h in indices])
 return [list(row) for row in zip(*cols)]

if __name__=='__main__':
 import json
 seeds=json.load(open('seed_lifting/quartic_seeds.json'))
 odd=list(product(range(4),range(1,9,2)));even=list(product(range(4),range(2,9,2)))
 evenidx=[j-1 for j in range(2,17,2)]+[16+j-17 for j in range(18,33,2)]
 oddidx=[j-1 for j in range(1,17,2)]+[16+j-17 for j in range(17,33,2)]
 for num,seed in enumerate(seeds):
  y=[[k[i]]+[seed[i][j//2] if j%2==0 else 0 for j in range(1,9)] for i in range(4)]
  assert not any(residual(y,11))
  J=partial(y,odd,oddidx)
  _,ker=solve(J,[0]*len(J))
  print('seed',num,'odd kernel',len(ker),ker,flush=True)
  E=partial(y,even,evenidx,step=11,m=121,divisor=11)
  # Fix the coefficient of t^2 in y0-y1 exactly at the residue value.
  normal=[int((i,j)==(0,2))-int((i,j)==(1,2)) for i,j in even]
  E.append(normal)
  survivors=[]
  for coeff in product(range(11),repeat=len(ker)):
   o=[sum(z*v[h] for z,v in zip(coeff,ker))%11 for h in range(len(odd))]
   z=[row[:] for row in y]
   for (i,j),v in zip(odd,o):z[i][j]=v
   ff=residual(z,121)
   assert not any(ff[h]%11 for h in evenidx+oddidx)
   rhs=[-ff[h]//11 for h in evenidx]+[0]
   eb,ek=solve(E,rhs)
   if eb is not None:
    survivors.append((coeff,eb,ek))
  print('stage pi^3 survivors',len(survivors),[(x[0],len(x[2])) for x in survivors],flush=True)
