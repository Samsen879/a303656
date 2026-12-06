from hashlib import sha1, sha256
from json import dumps, loads
from pathlib import Path
import sys
p=11
seed=(0,2,0,8,0,1,0,0,3,7,5,2,2,10,0,0,4,4,3,9,10,1,0,0,0,1,10,2,10,6,0,0)
heads=(1740,1722,1688,1362)
rv=(705,-571,-189,55)
base_offsets=(405,25,91125)
adj=((100,-120,20),(-728,648,80),(-18100,-6480,2020))

def digest(v):return sha256((dumps(v,separators=(',',':'))+'\n').encode('ascii')).hexdigest()
def unit(n,j):return tuple(int(i==j) for i in range(n))
def add(a,b,n=1):return tuple(x+n*y for x,y in zip(a,b))
def mv(A,b):return tuple(sum(x*y for x,y in zip(row,b))%11 for row in A)
def coeff(u,v,j):return sum(u[i]*v[j-i] for i in range(max(0,j-len(v)+1),min(len(u)-1,j)+1))

def F(x,m):
 y=[(a,)+x[8*i:8*(i+1)] for i,a in enumerate(heads)]
 Y=[tuple(coeff(u,u,j) % m for j in range(17)) for u in y]
 f=[sum(a*u[j] for a,u in zip(rv,Y))%m for j in range(1,17)]
 rest=[(v[0]-a,)+v[1:] for a,v in zip(base_offsets,Y[1:])]
 abc=[tuple(sum(c*v[j] for c,v in zip(row,rest))*pow(-22560,-1,m)%m for j in range(17)) for row in adj]
 A,B,K=abc
 H=[(coeff(A,B,j)-(K[j] if j<17 else 0))%m for j in range(33)]
 C=[609]
 assert not ((H[0]-609**2)%m)
 for s in H[1:17]:
  j=len(C)
  C.append((s-coeff(C,C,j))*pow(1218,-1,m)%m)
 return tuple(f+[(H[j]-coeff(C,C,j))%m for j in range(17,33)]+[(x[1]-2)%m])

def decompose(rows):
 A=[list(a)+list(unit(len(rows),i)) for i,a in enumerate(rows)]
 n=len(rows[0]); piv=[]
 for j in range(n):
  k=len(piv)
  i=next((i for i in range(k,len(rows)) if A[i][j]%11),None)
  if i is None:continue
  A[k],A[i]=A[i],A[k]
  scale=pow(A[k][j],-1,p)
  A[k]=[x*scale%p for x in A[k]]
  A=[[(x-r[j]*y)%11 for x,y in zip(r,A[k])] if i!=k else r for i,r in enumerate(A)]
  piv.append(j)
 free=[j for j in range(n) if j not in piv]
 ker=[tuple((-A[piv.index(k)][j] if k in piv else int(j==k))%11 for k in range(n)) for j in free]
 def solve(v):
  if any(mv([a[n:] for a in A[len(piv):]],v)):return None
  w=mv([a[n:] for a in A[:len(piv)]],v)
  return tuple(w[piv.index(j)] if j in piv else 0 for j in range(n))
 return piv,free,ker,[a[n:] for a in A[len(piv):]],solve

def jac(x):
 Q=11**2
 b=F(x,Q)
 return tuple(zip(*[tuple((u-v)%Q//11 for u,v in zip(F(add(x,unit(32,j),11),Q),b))
                    for j in range(32)]))

def carry(x,k):
 q=11**k
 f=F(x,11*q)
 assert not any(t%q for t in f)
 return tuple(t//q for t in f)

J=jac(seed)
pi,free,K,WL,slv=decompose(J)
x1=add(seed,slv(tuple(-y for y in carry(seed,1))),11)
rows=decompose(tuple(zip(*J)))[0]
assert len(pi)==27
assert tuple(j for j in range(33) if j not in rows)==(14,15,28,29,30,31)
assert free==[26,28,29,30,31]
assert J==jac(x1)
pivot_solve=decompose([[J[i][j] for j in pi] for i in rows])[-1]

def shift(a,cols,t,n=1):return tuple(x+n*sum(y*u for y,u in zip(z,t)) for x,z in zip(a,zip(*cols)))

def quad(t):
 y=shift(x1,K,t,11)
 return mv(WL,carry(y,2))
origin=(0,)*5
J0=tuple(zip(*[tuple((u-v)*6%11 for u,v in zip(quad(unit(5,j)),quad(tuple(-a for a in unit(5,j))))) for j in range(5)]))
der=[]
for t in [origin]+[unit(5,i) for i in range(5)]:
 j=tuple(zip(*[tuple((u-v)*6%11 for u,v in zip(quad(add(t,unit(5,i))),quad(add(t,unit(5,i),-1)))) for i in range(5)]))
 der+=list(j if t==origin else tuple(tuple((x-y)%11 for x,y in zip(a,b)) for a,b in zip(j,J0)))
pp,_,D,_,_=decompose(der)
assert pp==[0,1] and D==[(9,5,1,0,0),(1,0,0,1,0),(10,7,0,0,1)]
def raw(a,v,k):
 u,*w=a
 alpha=shift((u,u+6,0,0,0),D,w)
 free_head=add(tuple(x1[j] for j in free),add(alpha,v,11),11)
 y=list(seed)
 for i,x in zip(free,free_head): y[i]=x%11**k
 y=tuple(y)
 for e in range(1,k):
  q=11**e
  f=F(y,11*q)
  assert not any(f[i]%q for i in rows)
  corr=pivot_solve(tuple(-f[i]//q for i in rows))
  if corr is None: raise ValueError("pivot")
  z=dict(zip(pi,corr))
  y=tuple((a+q*z.get(i,0))%11**k for i,a in enumerate(y))
 assert not any(F(y,11**k)[i] for i in rows)
 return y


def replay():
    # Literal positive v from #771's independent raw-control file.
    a=(8,5,0,0)
    v=(136154666670,66889116676,23808,6893,55917)
    x=raw(a,v,14)
    modulus=p**14
    assert all(0<=t<modulus for t in x)
    assert x[1]==2 and not any(F(x,modulus)) and len(F(x,modulus))==33
    assert digest(x)=="4d9ca147c7f4307ab62e5ec190706824d06216db3a33ad761779793c4183eb16"
    # The coefficient of z^15 is row 14 in zero-based numbering.
    # The square of a degree-eight polynomial contributes only 2*x7*x8 here.
    ends=[(x[8*j+6],x[8*j+7]) for j in range(4)]
    assert all(a%p==b%p==0 for a,b in ends)
    n=sum(2*t*a*b for t,(a,b) in zip(rv,ends))
    assert n==27377327927197620476704807043430
    assert n%(p*modulus)==5*modulus
    assert not any(J[14]) and carry(x,14)[14]==5

    # This next pivot lift could be misread as a root if only the unit rows are checked.
    forced=raw(a,v,15)
    assert tuple(t%modulus for t in forced)==x
    assert digest(forced)=="fe5b656f406918cc231b7485d0386005e127b44422d25a3062e553d5ca579bf4"
    assert [(i,v//modulus) for i,v in enumerate(F(forced,p*modulus)) if v]==[
        (14,5),(15,7),(28,9),(29,8),(30,2),(31,7)]
    assert all(F(add(x,unit(32,i),modulus),p*modulus)[14]==5*modulus for i in range(32))
    print("bounded reconstruction: 27 pivot rows, five free columns",free)
    print("published positive is a 33-row root at 11^14",digest(x))
    print("original row 14 exact integer evaluation",n)
    print("next carry 5*p^14; invariant under all 32 basis changes")
    print("pivot-only next point still fails six rows; this root class has no 11^15 child")


if __name__=="__main__":
    if sys.argv[1:]:
        plan=loads(Path(__file__).with_name("ANCHORS.json").read_text())
        for pin,path in zip(plan["source_pins"],sys.argv[1:],strict=True):
            data=Path(path).read_bytes()
            assert sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()==pin["blob"]
            if pin["path"].endswith("final_cpp_canonical.json"):
                seed_rows=loads(data)[12][0]
                assert tuple(row[0] for row in seed_rows)==tuple(t%p for t in heads)
                assert tuple(t for row in seed_rows for t in row[1:])==seed
    replay()
