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
# Frozen final_cpp_canonical.json[22][0], omitting each block's first entry.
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

def modify(x,j,shift):
    return tuple(a+(shift if i==j else 0) for i,a in enumerate(x))

def digit(x,L):
    q = p**L
    f = F(x,p*q)
    assert all(a%q==0 for a in f)
    cols = [tuple((b-a)%(p*q)//q for a,b in zip(f,F(modify(x,j,q),p*q)))
            for j in range(32)]
    return cols,[a//q for a in f]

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

def nodes(n,d):
    return [v for v in product(range(d+1),repeat=n) if sum(v)<=d]

def quadratic_node(z):
    f,_ = graph(add(hX,z,p),3)
    g = quo(f,p**2)
    assert not any(g[4:])
    return g[:4]

Z = (0,)*7
n2 = nodes(7,2)
vals = {z:quadratic_node(z) for z in n2}
C = vals[Z]
A = [[[0]*7 for _ in range(7)] for _ in C]
B = [[0]*7 for _ in C]
for i in range(7):
    ei = unit(7,i)
    for idx,(a,b,c) in enumerate(zip(vals[add(ei,ei,1)],vals[ei],C)):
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

assert len(n2)==36 and all(evaluate(z)==vals[z] for z in n2)
ell = (1,2,6,4,9,0,7)
eta = (2,3,9,8,0,1,9)
for z in n2:
    L = dot(ell,z)
    Q = evaluate(z)
    assert Q[0]==L*(3+dot(eta,z))%p and Q[1]==8*L*L%p

E = (3,4,9,1,0,0)
R = [(9,4,9,5,1,0),(8,0,3,6,0,1)]
U = [(9,5,1,0,0,0),(10,3,0,1,0,0)]
V = [(4,4,1,0,0,0),(2,4,0,1,0,0)]
M = [(7,8),(7,5)]
N = [(7,4),(6,0)]
basis = R+U+V
assert len(frame(list(zip(*basis)))[0])==6

def pointZ(coeff):
    y = tuple(a+dot(col,coeff) for a,col in zip(E,zip(*basis)))
    return (-dot(ell[1:],y),)+y

def mixed_form(u,M,v):
    return dot(u,[dot(row,v) for row in M])

for coeff in nodes(6,2):
    u,v = coeff[2:4],coeff[4:6]
    z = pointZ(coeff)
    assert evaluate(z)[2:]==tuple(2*mixed_form(u,D,v)%p for D in (M,N))
    assert (3+dot(eta,z))%p==(3+dot((9,7),u)+dot((6,1),v))%p

for u in nodes(2,2):
    m0,m1 = [dot(u,col) for col in zip(*M)]
    n0,n1 = [dot(u,col) for col in zip(*N)]
    assert (m0*n1-m1*n0)%p==(5*u[0]**2+3*u[1]**2)%p
assert 6 not in {i*i%p for i in range(p)}

# side 0 means v=0 with (a,b)=u. Side 1 means u=0 with (a,b)=v.
def params(side,t):
    return t[:2]+(t[2:]+(0,0) if side==0 else (0,0)+t[2:])

def lift_graph(z,w,L,top=(0,)*7):
    return graph(add(add(add(hX,z,p),w,p**2),top,p**3),L)

def carry4(side,t):
    return quo(lift_graph(pointZ(params(side,t)),Z,4)[0],p**3)

def b_on_line(side,a):
    return a+8 if side==0 else 2-2*a

def original_veto(x,L,row=None,value=None):
    assert not any(F(x,p**L))
    cols,c = digit(x,L)
    if row is not None:
        assert c[row]==value and all(col[row]==0 for col in cols)
    assert frame(list(zip(*cols)))[1]([-v for v in c]) is None

assert [len(nodes(n,3)) for n in (4,3,2)]==[35,20,10]
for side in (0,1):
    a0,kappa = (8,7)[side],(4,3)[side]
    for s,t,a,b in nodes(4,3):
        c = carry4(side,(s,t,a,b))
        assert c[5]==kappa*(b-b_on_line(side,a))**3%p
        assert c[6:]==(0,0)
    for s,t,a in nodes(3,3):
        section = (s,t,a,b_on_line(side,a))
        c = carry4(side,section)
        assert c[1]==-kappa*(a-a0)**2*t%p and c[4]==0
        z = pointZ(params(side,section))
        assert (3+dot(eta,z))%p==(5,4)[side]*(a-a0)%p
    for s,t in nodes(2,3):
        assert carry4(side,(s,t,a0,b_on_line(side,a0)))[0]==0

    for rank,s,t,a in ((2,1,2,a0),(3,0,0,0)):
        section = (s,t,a,b_on_line(side,a))
        z = pointZ(params(side,section))
        J = gradient(z)+[[0]*7 for _ in range(4)]
        piv4,solve4 = frame(J)
        assert len(piv4)==rank
        w = solve4([-c for c in carry4(side,section)])
        assert w is not None
        f,x4 = lift_graph(z,w,4,tuple(range(1,8)))
        assert not any(f) and not any(F(x4,p**4))

        j = next(j for j in range(7) if J[2][j])
        wbad = add(w,unit(7,j),1)
        assert quo(lift_graph(z,wbad,4)[0],p**3)[2]==J[2][j]
        _,x3bad = lift_graph(z,wbad,3)
        assert tuple(a%p**2 for a in x4)==tuple(a%p**2 for a in x3bad)
        original_veto(x3bad,3)
        cpos,bpos = digit(tuple(v%p**3 for v in x4),3)
        assert frame(list(zip(*cpos)))[1]([-v for v in bpos]) is not None
        print("side/rank",side,rank,"positive p4",x4)
        print("same p2 parent, negative p3",x3bad)

    section = (0,1,0,b_on_line(side,0))
    z = pointZ(params(side,section))
    _,x3 = lift_graph(z,Z,3)
    c = carry4(side,section)
    assert c[5]==0 and c[1]!=0
    original_veto(x3,3,15,c[1])
    print("side",side,"row15 whole-parent veto",c[1],x3)

assert carry4(0,(0,0,0,0))[5]==carry4(1,(0,0,0,0))[5]==9
_,x3 = lift_graph(pointZ((0,)*6),Z,3)
original_veto(x3,3,29,9)
print("rank-one intersection veto",x3)
parents = {1:0,2:2*p**2,3:2*p*(p-1)}
n3ext = sum(n*p**(7-r) for r,n in parents.items())
n4total = n3ext*p**7
assert n4total==262*p**12
print("fourth-capable parents by rank",parents,"total",sum(parents.values()))
print("extendible p3 roots",n3ext,"p4 roots",n4total)
