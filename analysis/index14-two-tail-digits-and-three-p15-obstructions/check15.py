import sys, json
from pathlib import Path
from hashlib import sha256
from itertools import combinations

base = Path(sys.argv[1]).resolve()
pins = {
    "replay.py": "bb4e27f261272c3e986d8712aba45461ff90b5120e5bc5b8910dc1839c2d5d0a",
    "frozen/ramified.py": "277f20025fb32d7680c535985fa05588c589bcbc7a845840b0ed08a2f75b0d40",
    "frozen/final_cpp_canonical.json":
        "9c630bd0d81a8ca9bcf25b1dc37384b2e4f58d2fcdf0056aee3e14ca3ed4c463",
}
for f,h in pins.items():
    assert sha256((base/f).read_bytes()).hexdigest()==h
sys.path[:0] = [str(base),str(base/"frozen")]
import replay as r
from ramified import residual,k
p = 11
cat = json.loads((base/"frozen/final_cpp_canonical.json").read_bytes())
seed = tuple(t for row in cat[14][0] for t in row[1:])
assert seed[0]==1 and tuple(row[0] for row in cat[14][0])==tuple(t%p for t in k)

def src(x):
    return [[k[i]]+list(x[8*i:8*i+8]) for i in range(4)]

def F(x,m):
    return tuple(residual(src(x),m,twist=1))+((x[0]-1)%m,)

R,x1 = r.initial_chart(F,seed)
I = R.pivots
K = [j for j in range(32) if j not in I]
assert R.rank==27 and K==[27,28,29,30,31]
cols = [r.divide(tuple((b-a)%p**2 for b,a in
          zip(F(r.add(seed,r.unit(32,j),p),p**2),F(seed,p**2))),p)
        for j in range(32)]
rows = r.Frame(cols,33).pivots
S = r.Frame([[cols[j][i] for j in I] for i in rows],27)
P,m = r.interpolate(lambda t:r.matvec(R.left,r.divide(
    F(r.shift(x1,R.right,t,p),p**3),p**2)),5,2)
D = r.constant_translation(P,5,m)
assert D.pivots==[0,1]

def root14(j,v):
    h=r.shift((1,2,0,0,0),D.right,(2+5*j,j,0))
    u=r.add(tuple(x1[i] for i in K),r.add(h,v,p),p)
    x=list(seed)
    for i,t in zip(K,u):
        x[i]=t%p**14
    for e in range(1,14):
        q=p**e
        f=F(x,p*q)
        z=S.solve(r.negative(r.divide(tuple(f[i] for i in rows),q)))
        for i,t in zip(I,z):
            x[i]=(x[i]+q*t)%p**14
    assert len(F(x,p**14))==33 and not any(F(x,p**14))
    return tuple(x)

def deriv(fun,x,h,L):
    q=p**L
    m=h*q
    inv=pow(2,-1,q)
    return tuple(tuple(((a-b)%m//h)*inv%q for a,b in zip(
        fun(r.add(x,r.unit(32,i),h),m),fun(r.add(x,r.unit(32,i),-h),m)))
        for i in range(32))

def smith(A,q):
    A=[list(row) for row in A]
    U=[list(r.unit(33,i)) for i in range(33)]
    V=[list(r.unit(32,i)) for i in range(32)]
    w=[]
    for i in range(32):
        t,j,k=min((next((v for v in range(8) if A[j][k]%p**(v+1)),8),j,k)
                  for j in range(i,33) for k in range(i,32))
        if t==8:
            break
        A[i],A[j]=A[j],A[i]
        U[i],U[j]=U[j],U[i]
        for row in A:
            row[i],row[k]=row[k],row[i]
        V[i],V[k]=V[k],V[i]
        f=pow(A[i][i]//p**t,-1,q)
        A[i]=[z*f%q for z in A[i]]
        U[i]=[z*f%q for z in U[i]]
        for j in range(i+1,33):
            f=A[j][i]//p**t
            A[j]=[(a-f*b)%q for a,b in zip(A[j],A[i])]
            U[j]=[(a-f*b)%q for a,b in zip(U[j],U[i])]
        for j in range(i+1,32):
            f=A[i][j]//p**t
            V[j]=[(a-f*b)%q for a,b in zip(V[j],V[i])]
            A[i][j]=0
        w.append(t)
    return w,U,V

def pot(x,m):
    return residual(src(x),m,twist=1,full=True)[1]

def cp(x,m):
    C=pot(x,m)[2]
    return C[16],C[15]

fixtures=[
    (1,(3369169105,1373666304,329589272,58823435,4388519),(0,0,0,0,10)),
    (4,(2266816608,1088914933,261933608,45475441,3995959),(0,0,9,0,0)),
    (10,(1302218730,571591954,112371671,23138951,14537647),(0,2,0,0,0)),
]
M,g,q=p**15,p**7,p**8
def matvec(A,b): return tuple(r.dot(row,b) for row in A)
manifest=[]
for j,v,carry in fixtures:
    x=root14(j,v)
    a=tuple(t%g for t in x)
    A=tuple(zip(*deriv(F,a,g,8)))
    w,U,V=smith(A,q)
    for i,z in enumerate(V):
        b=matvec(U,matvec(A,z))
        assert tuple(t%q for t in b)==tuple(
            p**w[i]*int(i==k) if i<len(w) else 0 for k in range(33))
    c=tuple(t%q for t in matvec(U,r.divide(F(a,M),g)))
    h=sum(t<7 for t in w)
    assert w[:h]==[0]*27+[6]
    assert all(c[i]%p**w[i]==0 for i in range(h))
    assert all(t%g==0 for t in c[h:])
    low=tuple((-c[i]//p**w[i])%p for i in range(h))
    def gate(t):
        y=r.add(a,matvec(tuple(zip(*V)),low+t),g)
        b=matvec(U[h:],r.divide(F(y,M),g))
        return r.divide(tuple(t%q for t in b),g)
    e=[r.unit(4,i) for i in range(4)]
    nodes=[(0,)*4]+e+[r.add(t,t,1) for t in e]
    nodes += [r.add(t,u,1) for t,u in combinations(e,2)]
    assert len(nodes)==15 and all(gate(t)==carry for t in nodes)
    manifest.append((j,a,p**34,0,carry))

    J=tuple(zip(*deriv(cp,x,p**3,3)))
    s=-J[0][9]*pow(J[0][8],-1,p*p)%(p*p)
    z=r.add(r.unit(32,9),r.unit(32,8),s)
    assert r.dot(J[0],z)%(p*p)==0 and r.dot(J[1],z)%p
    C=pot(x,M)[2]
    c=tuple(C[16-i]//p**(4-i)%(p*p) for i in range(4))
    out=[]
    for i in range(4):
        d=(F(r.add(x,z,p**(9+i)),M)[31-i]-F(x,M)[31-i])%M
        u=(-2*p*c[i-1]*r.dot(J[1],z))%(p*p) if i else 0
        assert d==p**13*u
        out.append(u)
    assert out=={1:[0,11,88,0],4:[0,0,0,33],10:[0,11,33,0]}[j]
    if j==1:
        z=tuple({8:1248,9:1161,15:1}.get(i,0) for i in range(32))
        assert all(r.dot(row,z)%p**3==0 for row in J)
        y=r.add(x,z,p**8)
        A,B,C,_=pot(x,M)
        a1,b1,c1,_=pot(y,M)
        assert (c1[16]**2-C[16]**2)%M==0
        assert (a1[16]*b1[16]-A[16]*B[16])%M==7*p**14
        assert (F(y,M)[31]-F(x,M)[31])%M==7*p**14
    print(j,r.digest(manifest[-1][1]),carry,c,out)

h=r.digest(manifest)
assert h=="91a088d1354272022692907e54d18d51085699725164d2326dbd4d95dc778f1c"
print("manifest",h)
