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
env = {}
exec(SRC,env)
p,residual,k = env["p"],env["residual"],env["k"]
assert (p,k)==(11,(1740,1722,1688,1362))
seed = (1,1,4,5,3,4,0,0,8,1,4,6,1,5,0,0,
        5,1,2,4,4,9,0,0,9,10,5,5,1,2,0,0)

def F(x,mod):
    blocks = [[k[i]]+list(x[8*i:8*i+8]) for i in range(4)]
    return tuple(residual(blocks,mod,twist=1))+((x[0]-1)%mod,)

def frame(A):
    n,m = len(A[0]),len(A)
    R = [list(row)+[int(i==j) for j in range(m)] for i,row in enumerate(A)]
    piv = []
    for j in range(n):
        i = len(piv)
        t = next((t for t in range(i,m) if R[t][j]%p),None)
        if t is None:
            continue
        R[i],R[t] = R[t],R[i]
        a = pow(R[i][j],-1,p)
        R[i] = [a*x%p for x in R[i]]
        for t,row in enumerate(R):
            if t!=i and row[j]%p:
                R[t] = [(x-row[j]*y)%p for x,y in zip(row,R[i])]
        piv.append(j)
    def solve(b):
        c = [sum(x*y for x,y in zip(row[n:],b))%p for row in R]
        if any(c[len(piv):]):
            return None
        z = [0]*n
        for j,a in zip(piv,c):
            z[j] = a
        return z
    return piv,solve

def digit(x,level):
    q = p**level
    f = F(x,p*q)
    assert all(a%q==0 for a in f)
    cols = []
    for j in range(32):
        y = list(x)
        y[j] += q
        cols.append(tuple((b-a)%(p*q)//q for a,b in zip(f,F(y,p*q))))
    return cols,[a//q for a in f]

cols,_ = digit(seed,1)
J0 = list(zip(*cols))
piv,_ = frame(J0)
rows,_ = frame(cols)
free = [j for j in range(32) if j not in piv]
out = [i for i in range(33) if i not in rows]
assert len(piv)==25 and free==list(range(25,32))
assert out==[14,15,26,27,28,29,30,31]
assert not any(J0[28]+J0[29])
_,regular = frame([[J0[i][j] for j in piv] for i in rows])

X = (1,1,4,27,3,15,22,0,52,12,37,72,67,16,11,0,
     27,111,101,4,92,97,55,0,20,109,38,71,45,79,44,0)
assert tuple(t%p for t in X)==seed
hX = tuple(X[i] for i in free)
h0 = (714,764,1281,45,79,44,0)
K = [(8,4,4,1,0,0,0),(7,2,4,0,1,0,0),
     (1,7,3,0,0,1,0),(10,6,8,0,0,0,1)]

def graph(h,level):
    x = list(seed)
    for j,t in zip(free,h):
        x[j] = t%p**level
    for d in range(1,level):
        q = p**d
        f = F(x,p*q)
        assert all(f[i]%q==0 for i in rows)
        step = regular([-f[i]//q for i in rows])
        for j,b in zip(piv,step):
            x[j] = (x[j]+q*b)%p**level
    f = F(x,p**level)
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

def nodes(weights,cut):
    return [a for a in product(*(range(1+cut//w) for w in weights))
            if dot(a,weights)<=cut]

assert graph(hX,2)[1]==X and not any(graph(hX,3)[0])
b0 = quo(graph(hX,4)[0],p**3)
B = list(zip(*(tuple((a-b)%p for a,b in zip(
    quo(graph(add(hX,unit(7,j),p*p),4)[0],p**3),b0))
    for j in range(7))))
D = [(10,9,5,7,2,0,4),(9,7,3,9,10,10,9),(0,6,0,9,10,2,8)]
assert B==[D[0],(0,)*7,D[1],D[2]]+[(0,)*7]*4
assert len(frame(B)[0])==3
assert tuple(t%p**2 for t in h0)==hX and not any(graph(h0,4)[0])
assert all(not any(dot(row,v)%p for row in B) for v in K)
assert [v[3:] for v in K]==[unit(4,j) for j in range(4)]

def chart(a,b,c,d,T,level):
    h = tuple(x+p*p*dot(col,(a,b,c,d))+p**3*t
              for x,col,t in zip(h0,zip(*K),T))
    return graph(h,level)

def sheet(a,b,l,T,level):
    return chart(a,b,b+2*a+l,3+l,T,level)

n5 = nodes((2,)*4+(3,)*7,4)
assert len(n5)==22
for a,b,c,d,*T in n5:
    f,_ = chart(a,b,c,d,T,5)
    assert quo(f[1:2],p**4)==((2+6*a+3*b+8*c+3*d)%p,)
    assert f[4:]==(0,0,0,0)

n6 = nodes((2,)*3+(3,)*7,5)
assert len(n6)==38
for a,b,l,*T in n6:
    f,_ = sheet(a,b,l,T,6)
    assert quo(f[4:],p**5)==((7*(l-1)*(l-8))%p,0,0,0)

slope15 = (5,0,10,3,5,6,5)
piv4,solve4 = frame(D+[slope15])
piv3,solve3 = frame(D)
assert len(piv4)==4 and len(piv3)==3
strong = (0,2,3)

def heads(a,b,l):
    return (1+6*a+3*b,3+8*a+b,(10 if l==1 else 7)+8*a+b)

n7 = nodes((2,2)+(3,)*7,6)
assert len(n7)==59
for l in (1,8):
    for a,b,*T in n7:
        f,_ = sheet(a,b,l,T,7)
        G = quo(tuple(f[i] for i in strong),p**4)
        H = quo(f[1:2],p**5)[0]
        assert tuple(t%p for t in G)==tuple(
            (x+dot(row,T))%p for x,row in zip(heads(a,b,l),D))
        assert H%p==((2 if l==1 else 1)+9*a+9*b+dot(slope15,T))%p
        assert all(x%p**6==0 for x in f[4:])
        assert (f[5]+4*(l-1)*p*p*f[3])%p**7==4*p**6

zero = (0,)*7

def five(a,b,l):
    f,_ = sheet(a,b,l,zero,5)
    T = solve3([-x for x in quo(tuple(f[i] for i in strong),p**4)])
    f,x = sheet(a,b,l,T,5)
    assert not any(f) and not any(F(x,p**5))
    return x

def six(a,b,l):
    f,_ = sheet(a,b,l,zero,6)
    low = quo(tuple(f[i] for i in strong),p**4)+quo(f[1:2],p**5)
    T = solve4([-x for x in low])
    f,_ = sheet(a,b,l,T,6)
    step = solve3([-x for x in quo(tuple(f[i] for i in strong),p**5)])
    f,x = sheet(a,b,l,add(T,step,p),6)
    assert not any(f) and not any(F(x,p**6))
    cols,c = digit(x,6)
    assert all(col[29]==0 for col in cols) and c[29]==4
    piv_bad,solve_bad = frame(list(zip(*cols)))
    assert len(piv_bad)==25 and solve_bad([-v for v in c]) is None
    return x

x1,x8 = six(0,0,1),six(0,0,8)
x5 = five(0,0,0)
prefixes = {tuple(t%p**3 for t in x) for x in (x1,x8,x5)}
assert len(prefixes)==3
assert sheet(0,1,1,zero,3)[1] not in prefixes
assert all(tuple(t%p**2 for t in x)==X for x in (x1,x8,x5))
cols,c = digit(x5,5)
assert c[28]==1 and all(col[28]==0 for col in cols)
assert frame(list(zip(*cols)))[1]([-v for v in c]) is None

print("sheet 1 sixth root; seventh row29=4",x1)
print("sheet 8 sixth root; seventh row29=4",x8)
print("ell 0 fifth root; sixth row28=1",x5)
print("nodes",len(n5),len(n6),len(n7))
print("children mod p^3 reaching p^4,...,p^7",p**4,p**3,2*p**2,0)
print("roots mod p^5,p^6,p^7 over X",p**14,2*p**16,0)
