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
assert sha256(SRC.encode()).hexdigest() == (
    "277f20025fb32d7680c535985fa05588c589bcbc7a845840b0ed08a2f75b0d40")
env = {}
exec(SRC,env)
p,residual,k = env["p"],env["residual"],env["k"]
assert (p,k)==(11,(1740,1722,1688,1362))
# Frozen final_cpp_canonical.json[22][0], dropping each block's first entry.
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
hX = (76,82,115,23,13,44,0)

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

def nodes(weights,cut):
    return [a for a in product(*(range(1+cut//w) for w in weights))
            if dot(a,weights)<=cut]

def Qnode(z):
    f,_ = graph(add(hX,z,p),3)
    g = quo(f,p**2)
    assert not any(g[4:])
    return g[:4]

n2 = nodes((1,)*7,2)
Z = (0,)*7
vals = {e:Qnode(e) for e in n2}
C = vals[Z]
A = [[[0]*7 for _ in range(7)] for _ in C]
B = [[0]*7 for _ in C]
for i in range(7):
    ei = unit(7,i)
    for j,(a,b,c) in enumerate(zip(vals[add(ei,ei,1)],vals[ei],C)):
        A[j][i][i] = (a-2*b+c)*6%p
        B[j][i] = (b-c-A[j][i][i])%p
    for m in range(i):
        em = unit(7,m)
        for j,(a,b,c,d) in enumerate(zip(vals[add(ei,em,1)],vals[ei],vals[em],C)):
            A[j][i][m] = A[j][m][i] = (a-b-c+d)*6%p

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

for coeff in nodes((1,)*6,2):
    u,v = coeff[2:4],coeff[4:6]
    z = pointZ(coeff)
    assert evaluate(z)[2:]==tuple(2*dot(u,[dot(row,v) for row in D])%p
                                  for D in (M,N))
    assert (3+dot(eta,z))%p==(3+dot((9,7),u)+dot((6,1),v))%p
for u in nodes((1,1),2):
    m0,m1 = [dot(u,col) for col in zip(*M)]
    n0,n1 = [dot(u,col) for col in zip(*N)]
    assert (m0*n1-m1*n0)%p==(5*u[0]**2+3*u[1]**2)%p
assert 6 not in {i*i%p for i in range(p)}

def params(side,t):
    return t[:2]+(t[2:]+(0,0) if side==0 else (0,0)+t[2:])

def lift_graph(z,w,L,v=Z,T=Z):
    return graph(add(add(add(add(hX,z,p),w,p**2),v,p**3),T,p**4),L)

def carry4(side,t):
    return quo(lift_graph(pointZ(params(side,t)),Z,4)[0],p**3)

def b_on_line(side,a):
    return a+8 if side==0 else 2-2*a

def original_veto(x,L,row,value):
    assert not any(F(x,p**L))
    cols,c = digit(x,L)
    assert c[row]==value and all(col[row]==0 for col in cols)
    assert frame(list(zip(*cols)))[1]([-v for v in c]) is None

# Recover the full fourth-layer family.
for side in (0,1):
    a0,kappa = (8,7)[side],(4,3)[side]
    for s,t,a,b in nodes((1,)*4,3):
        c = carry4(side,(s,t,a,b))
        assert c[5]==kappa*(b-b_on_line(side,a))**3%p and c[6:]==(0,0)
    for s,t,a in nodes((1,)*3,3):
        section = (s,t,a,b_on_line(side,a))
        c = carry4(side,section)
        assert c[1]==-kappa*(a-a0)**2*t%p and c[4]==0
        assert (3+dot(eta,pointZ(params(side,section))))%p==(5,4)[side]*(a-a0)%p
    for s,t in nodes((1,)*2,3):
        assert carry4(side,(s,t,a0,b_on_line(side,a0)))[0]==0

def getz(side,rank,s,r):
    t,a = (r,(8,7)[side]) if rank==2 else (0,r)
    return pointZ(params(side,(s,t,a,b_on_line(side,a))))

W = nodes((1,1)+(2,)*7,4)
assert len(W)==85

def pkt(side,rank):
    inds = (0,1,4,5,6,7) if rank==2 else (1,4,5,6,7)
    table = {}
    for s,r,*w in W:
        f,_ = lift_graph(getz(side,rank,s,r),w,5)
        table[s,r,*w] = quo(tuple(f[j] for j in inds),p**4)
    packet = {}
    for e in table:
        acc = [0]*len(inds)
        for d in product(*(range(i+1) for i in e)):
            alpha = (-1)**(sum(e)-sum(d))
            for i,j in zip(e,d):
                alpha *= comb(i,j)
            for j,x in enumerate(table[d]):
                acc[j] += alpha*x
        packet[e] = tuple(a%p for a in acc)
    return inds,packet

def rowcoeff(packet,j,s,t):
    c = 0
    b = [0]*7
    A = [[0]*7 for _ in range(7)]
    for e,v in packet.items():
        f = comb(s,e[0])*comb(t,e[1])*v[j]
        tail = e[2:]
        k = sum(tail)
        if k==0:
            c += f
        elif k==1:
            b[tail.index(1)] += f
        elif 2 in tail:
            i = tail.index(2)
            A[i][i] += 6*f
            b[i] -= 6*f
        else:
            i,m = [i for i in range(7) if tail[i]]
            A[i][m] += 6*f
            A[m][i] += 6*f
    return c%p,[a%p for a in b],[[a%p for a in row] for row in A]

def pull(q,w,K):
    c,b,A = q
    Aw = [dot(a,w) for a in A]
    AK = [[dot(a,k) for a in A] for k in K]
    return ((c+dot(b,w)+dot(w,Aw))%p,
            [(dot(b,k)+2*dot(Aw,k))%p for k in K],
            [[dot(k,v)%p for v in AK] for k in K])

def affine(mat,b,n=7):
    piv,solve = frame(mat)
    x = solve(b)
    if x is None:
        return None,None
    ker = [add(solve([-row[j] for row in mat]),unit(n,j),1)
           for j in range(n) if j not in piv]
    return x,ker

def part(x,K,u):
    return tuple((a+dot(col,u))%p for a,col in zip(x,zip(*K)))

def noquad(q):
    return all(not any(row) for row in q[2])

def squarecut(q):
    c,b,A = q
    j = next(i for i in range(len(b)) if A[i][i])
    d,B = A[j][j],A[j]
    di = pow(d,-1,p)
    assert all(A[i][k]==di*B[i]*B[k]%p
               for i,k in product(range(len(b)),repeat=2))
    sig = b[j]*di%p
    assert all(v==sig*u%p for u,v in zip(B,b)) and c==3*sig**2*d%p
    return B,-6*sig*d

counts = {}
for side,rank in product((0,1),(2,3)):
    inds,packet = pkt(side,rank)
    heads = (2,3) if rank==2 else (0,2,3)
    a0,star = (8,7)[side],(8,6)[side]
    for s,r in product(range(p),repeat=2):
        if rank==3 and r==a0:
            continue
        z = getz(side,rank,s,r)
        c4 = quo(lift_graph(z,Z,4)[0],p**3)
        J = [gradient(z)[j] for j in heads]
        assert len(frame(J)[0])==rank
        right = [c4[j] for j in heads]
        w0,K = affine(J,[-c for c in right])
        assert w0 is not None and len(K)==7-rank
        q = {i:rowcoeff(packet,j,s,r) for j,i in enumerate(inds)}

        _,transport = frame(list(zip(*J)))
        veto28 = (-4*r*(r-star)**3)%p if rank==2 else 0
        for i,c0 in ((4,veto28),(5,0),(6,0),(7,0)):
            assert noquad(q[i])
            const,lin,_ = q[i]
            lam = transport(lin)
            assert lam is not None and (const-dot(lam,right))%p==c0
        if veto28:
            if (s,r)==(0,1):
                _,bad = lift_graph(z,w0,4)
                original_veto(bad,4,28,veto28)
                print("side",side,"rank-two whole-parent veto",veto28,bad)
            continue

        q15 = pull(q[1],w0,K)
        if rank==2:
            pivotrow,target = squarecut(q15)
        else:
            assert noquad(q15) and any(q15[1])
            pivotrow,target = q15[1],-q15[0]
        u0,LK = affine([pivotrow],[target],len(K))
        assert u0 is not None and len(LK)==len(K)-1
        d = len(LK)
        uk = (0,)*d
        if rank==2:
            q14 = pull(pull(q[0],w0,K),u0,LK)
            assert noquad(q14)
            if r==0:
                assert any(q14[1])
                uk,pker = affine([q14[1]],[-q14[0]],d)
                assert uk is not None and len(pker)==d-1
                d -= 1
            else:
                assert r==star and q14[0]==0 and not any(q14[1])
        assert d==(4 if rank==2 and r==star else 3)
        counts[side,rank,d] = counts.get((side,rank,d),0)+1

        if s==0 and r in ((0,star) if rank==2 else (0,)):
            u = part(u0,LK,uk)
            w = part(w0,K,u)
            c5 = quo(lift_graph(z,w,5)[0],p**4)
            v,_ = affine(J,[-c5[j] for j in heads])
            assert v is not None
            f,x5 = lift_graph(z,w,5,v,tuple(range(1,8)))
            assert not any(f) and not any(F(x5,p**5))
            e = next(i for i,v in enumerate(pivotrow) if v)
            ub = add(u,unit(len(K),e),1)
            _,x4bad = lift_graph(z,part(w0,K,ub),4)
            assert tuple(a%p**2 for a in x5)==tuple(a%p**2 for a in x4bad)
            pred = (q15[0]+dot(q15[1],ub)+
                    dot(ub,[dot(row,ub) for row in q15[2]]))%p
            assert pred
            original_veto(x4bad,4,15,pred)
            print("side/rank/parameter",side,rank,r,"positive p5",x5)
            print("same p2 parent, negative p4",x4bad)

assert counts=={(i,2,3):11 for i in (0,1)}|{(i,2,4):11 for i in (0,1)}|{(i,3,3):110 for i in (0,1)}
n4 = sum(n*p**(d+7-r) for (_,r,d),n in counts.items())
n5 = n4*p**7
assert n5==220*p**14+22*p**15+22*p**16
print("live parents, extendible p4 roots, p5 roots",sum(counts.values()),n4,n5)
