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
p,residual,k = env["p"],env["residual"],env["k"]
assert (p,k)==(11,(1740,1722,1688,1362))
# Frozen final_cpp_canonical.json[22][0], dropping each block's first entry.
seed = (1,1,4,5,3,4,0,0,8,1,4,6,1,5,0,0,
        5,1,2,4,4,9,0,0,9,10,5,5,1,2,0,0)

def F(x, mod):
    blocks = [[k[i]] + list(x[8*i:8*i+8]) for i in range(4)]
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

def modify(x,j,shift):
    return tuple(a + (shift if i == j else 0) for i,a in enumerate(x))

def digit(x,L):
    q = p**L
    f = F(x,p*q)
    assert all(a%q==0 for a in f)
    columns = [tuple((b-a)%(p*q)//q for a,b in zip(f,F(modify(x,j,q),p*q)))
               for j in range(32)]
    return columns,[a//q for a in f]

cols,_ = digit(seed,1)
J0 = list(zip(*cols))
piv,_ = frame(J0)
rows,_ = frame(cols)
free = [j for j in range(32) if j not in piv]
out = [i for i in range(33) if i not in rows]
assert len(piv)==25 and free==list(range(25,32))
assert out==[14,15,26,27,28,29,30,31]
_,regular = frame([[J0[i][j] for j in piv] for i in rows])

X = (1,1,4,49,58,26,0,0,74,89,15,83,1,82,110,0,
     16,89,79,81,37,64,44,0,119,76,82,115,23,13,44,0)
assert tuple(t%p for t in X)==seed
hX = tuple(X[i] for i in free)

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

def nodes(n):
    return [a for a in product(range(3),repeat=n) if sum(a)<=2]

def packet(z):
    f,_ = graph(add(hX,z,p),3)
    g = quo(f,p**2)
    assert not any(g[4:])
    return g[:4]

nodes2 = nodes(7)
vals = {e:packet(e) for e in nodes2}
Z = (0,)*7
C = vals[Z]
A = [[[0]*7 for _ in range(7)] for _ in C]
B = [[0]*7 for _ in C]
for i in range(7):
    ei = unit(7,i)
    eii = add(ei,ei,1)
    for idx,(a,b,c) in enumerate(zip(vals[eii],vals[ei],C)):
        A[idx][i][i] = (a-2*b+c)*6%p
        B[idx][i] = (b-c-A[idx][i][i])%p
    for j in range(i):
        ej = unit(7,j)
        for idx,(a,b,c,d) in enumerate(zip(vals[add(ei,ej,1)],vals[ei],vals[ej],C)):
            A[idx][i][j] = A[idx][j][i] = (a-b-c+d)*6%p

def evaluate(z):
    return tuple((dot(z,[dot(row,z) for row in M])+dot(b,z)+c)%p
                 for M,b,c in zip(A,B,C))

def gradient(z):
    return [[(2*dot(row,z)+v)%p for row,v in zip(M,b)] for M,b in zip(A,B)]

assert len(nodes2)==36 and all(evaluate(z)==vals[z] for z in nodes2)

ell = (1,2,6,4,9,0,7)
eta = (2,3,9,8,0,1,9)
for z in nodes2:
    L = dot(ell,z)
    H = 3+dot(eta,z)
    Q = evaluate(z)
    assert Q[0]==L*H%p and Q[1]==8*L*L%p

E = (3,4,9,1,0,0)
R = [(9,4,9,5,1,0),(8,0,3,6,0,1)]
U = [(9,5,1,0,0,0),(10,3,0,1,0,0)]
V = [(4,4,1,0,0,0),(2,4,0,1,0,0)]
M = [(7,8),(7,5)]
Nmat = [(7,4),(6,0)]
cols6 = R+U+V
assert len(frame(list(zip(*cols6)))[0])==6

def embed(y):
    return ((-dot(ell[1:],y))%p,)+tuple(v%p for v in y)

def point(coeff):
    return embed([a+dot(col,coeff) for a,col in zip(E,zip(*cols6))])

def mixed_form(u,M,v):
    return dot(u,[dot(row,v) for row in M])

for coeff in nodes(6):
    u,v = coeff[2:4],coeff[4:6]
    z = point(coeff)
    Q = evaluate(z)
    assert Q[2:]==tuple(2*mixed_form(u,D,v)%p for D in (M,Nmat))
    assert (3+dot(eta,z))%p==(3+dot((9,7),u)+dot((6,1),v))%p

def det_at(u):
    m0,m1 = [dot(u,col) for col in zip(*M)]
    n0,n1 = [dot(u,col) for col in zip(*Nmat)]
    return (m0*n1-m1*n0)%p

for u in nodes(2):
    assert det_at(u)==(5*u[0]**2+3*u[1]**2)%p
assert 6 not in {i*i%p for i in range(p)}

def native(z,w,L):
    return graph(add(add(hX,z,p),w,p**2),L)[1]

w = (1,2,3,4,5,6,7)
for rank,coeff in ((1,(0,)*6),(2,(0,0,7,0,0,0)),
                   (3,(0,0,1,0,0,0))):
    z = point(coeff)
    assert not any(evaluate(z)) and len(frame(gradient(z))[0])==rank
    x = native(z,w,3)
    assert not any(F(x,p**3))
    assert tuple(x[j]%p**2 for j in free)==tuple(a%p**2 for a in add(hX,z,p))
    print("rank",rank,"z",z,"original p^3 root",x)

z = unit(7,0)
bad = native(z,Z,2)
cols,c = digit(bad,2)
assert evaluate(z)[1]==8 and not any(F(bad,p**2))
assert frame(list(zip(*cols)))[1]([-v for v in c]) is None
print("unliftable original p^2 parent",bad)

X27 = (1,1,4,27,3,15,22,0,52,12,37,72,67,16,11,0,
       27,111,101,4,92,97,55,0,20,109,38,71,45,79,44,0)
a49 = Z
a27 = (3,-4,-4,2,6,0,0)
assert native(a49,Z,2)==X and native(a27,Z,2)==X27
for z in (a49,a27):
    assert not any(F(native(z,Z,3),p**3))
    assert len(frame(gradient(z))[0])==3

rank_counts = {1:p**2,2:2*p**3,3:2*(p**4-p**3-p**2)}
total = 2*p**4-p**2
assert sum(rank_counts.values())==total
print("parents mod p^2",p**7,"lifting parents",total)
print("rank strata",rank_counts)
print("original points mod p^3",total*p**7)
