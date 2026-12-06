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
    return tuple(a + (shift if i==j else 0) for i,a in enumerate(x))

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

X49 = (1,1,4,49,58,26,0,0,74,89,15,83,1,82,110,0,
       16,89,79,81,37,64,44,0,119,76,82,115,23,13,44,0)
X27 = (1,1,4,27,3,15,22,0,52,12,37,72,67,16,11,0,
       27,111,101,4,92,97,55,0,20,109,38,71,45,79,44,0)
anchor = tuple(X49[i] for i in free)
Vline = (3,-4,-4,2,6,0,0)
Wline = add(unit(7,5),Vline,7)

def plane(t,u,L):
    return graph(add(add(anchor,Vline,p*t),Wline,p*u),L)

assert plane(0,0,2)[1]==X49 and plane(1,0,2)[1]==X27
for t,u in nodes((1,1),2):
    f,x = plane(t,u,3)
    A = 10*t*(t-1)+u*(4*t+6*u-1)
    B = 10*t*(t-1)+u*(6*t+4*u)
    assert quo(f,p**2)==(0,0,A%p,B%p,0,0,0,0)
    assert x[3]%p**2==(49-22*t)%p**2
    assert not any(F(tuple(v%p**2 for v in x),p**2))
assert all((6-z*z)%p for z in range(p))
bad = plane(0,1,2)[1]
assert bad!=X49 and bad[3]==49 and not any(F(bad,p**2))
cols,c = digit(bad,2)
assert frame(list(zip(*cols)))[1]([-v for v in c]) is None
print("same x3=49, p^2 root blocked at p^3",bad)

def chart_factory(X,h0,K,D):
    hX = tuple(X[i] for i in free)
    assert graph(hX,2)[1]==X and not any(graph(hX,3)[0])
    b0 = quo(graph(hX,4)[0],p**3)
    B = list(zip(*(tuple((a-b)%p for a,b in zip(
        quo(graph(add(hX,unit(7,j),p*p),4)[0],p**3),b0))
        for j in range(7))))
    assert B==[D[0],(0,)*7,D[1],D[2]]+[(0,)*7]*4
    assert len(frame(B)[0])==3
    assert tuple(t%p**2 for t in h0)==hX and not any(graph(h0,4)[0])
    assert all(not any(dot(row,k)%p for row in B) for k in K)
    assert [k[3:] for k in K]==[unit(4,j) for j in range(4)]
    def chart(a,b,c,d,T,L):
        h = tuple(x+p*p*dot(col,(a,b,c,d))+p**3*t
                  for x,col,t in zip(h0,zip(*K),T))
        return graph(h,L)
    return chart

def head(f,q):
    return quo((f[0],f[2],f[3]),p**q)

def h15(f,q):
    return quo(f[1:2],p**q)[0]

def mixed(f,L,row,mul):
    return (f[row]+mul*f[3])%p**L

def veto(x,L,row,value):
    assert not any(F(x,p**L))
    cols,c = digit(x,L)
    assert c[row]==value and all(col[row]==0 for col in cols)
    assert frame(list(zip(*cols)))[1]([-v for v in c]) is None

n5 = nodes((2,)*4+(3,)*7,4)
n6 = nodes((2,)*3+(3,)*7,5)
n7 = nodes((2,2)+(3,)*7,6)
n8 = nodes((2,2)+(3,)*7,7)
assert tuple(map(len,(n5,n6,n7,n8)))==(22,38,59,80)

def check49():
    D = [(3,6,7,1,5,0,10),(4,1,1,7,10,3,3),(0,6,9,0,1,4,1)]
    K = [(3,9,5,1,0,0,0),(8,10,3,0,1,0,0),
         (8,10,10,0,0,1,0),(8,9,0,0,0,0,1)]
    chart = chart_factory(X49,(1286,324,1204,23,13,44,0),K,D)
    S = (6,10,10,3,2,10,3)
    D4 = D+[S]
    p3,solve3 = frame(D)
    p4,solve4 = frame(D4)
    assert (len(p3),len(p4))==(3,4)

    def sec(a,b,c,T,L):
        return chart(a,b,c,7+9*a+2*b+8*c,T,L)

    def live(a,b,T,L):
        return sec(a,b,3+3*a+8*b,T,L)

    def g(a,b,c):
        return (8+8*a+6*b+7*c,2+9*a+8*b+3*c,3+7*b+2*c)

    def h(a,b,c):
        return 10*c+c*c+6*b*c+9*b*b+a+5*a*c+4*a*b+9*a*a

    W0 = (7,0,0,5,6,5,10)
    W1 = (0,1,7,0,2,8,2)
    V = (1,10,3,5,0,0,1)
    assert all(dot(row,V)%p==0 for row in D4)
    assert (dot(W0,V)%p,dot(W1,V)%p)==(9,0)

    def w(a,b):
        return add(add(W0,W1,a),D[2],b)

    def carry(a,b):
        return 9+5*a+b+a*a+8*a*b+b*b

    for a,b,c,d,*T in n5:
        f,_ = chart(a,b,c,d,T,5)
        assert h15(f,4)==(3+7*a+4*b+5*c+9*d)%p and not any(f[4:])
    for a,b,c,*T in n6:
        f,_ = sec(a,b,c,T,6)
        assert tuple(x%p for x in head(f,4))==tuple(
            (x+dot(row,T))%p for x,row in zip(g(a,b,c),D))
        assert h15(f,5)==(h(a,b,c)+dot(S,T))%p
        assert mixed(f,6,4,5*p)==p**5*((4+4*a+7*b+6*c)%p)
        assert not any(f[5:])
    for a,b,*T in n7:
        f,_ = live(a,b,T,7)
        assert mixed(f,7,4,5*p)==p**6*((carry(a,b)+dot(w(a,b),T))%p)
        assert mixed(f,7,5,-3*p*p)==0 and f[6:]==(0,0)
    for a,b,*T in n8:
        f,_ = live(a,b,T,8)
        assert mixed(f,8,6,-10*p**3)==4*p**7

    for a,b in ((0,0),(10,10)):
        c = 3+3*a+8*b
        piv5,solve5 = frame(D4+[w(a,b)])
        assert len(piv5)==5
        T = solve5([-v for v in g(a,b,c)+(h(a,b,c),carry(a,b))])
        f,_ = live(a,b,T,7)
        step = solve4([-v for v in head(f,5)+(h15(f,6),)])
        T = add(T,step,p)
        f,_ = live(a,b,T,7)
        step = solve3([-v for v in head(f,6)])
        _,x = live(a,b,add(T,step,p*p),7)
        assert tuple(v%p**2 for v in x)==X49
        veto(x,7,30,4)
        print("x3=49: p^7 root blocked at p^8",x)

def check27():
    D = [(10,9,5,7,2,0,4),(9,7,3,9,10,10,9),(0,6,0,9,10,2,8)]
    K = [(8,4,4,1,0,0,0),(7,2,4,0,1,0,0),
         (1,7,3,0,0,1,0),(10,6,8,0,0,0,1)]
    chart = chart_factory(X27,(714,764,1281,45,79,44,0),K,D)
    S = (5,0,10,3,5,6,5)
    p3,solve3 = frame(D)
    p4,solve4 = frame(D+[S])
    assert (len(p3),len(p4))==(3,4)

    def sheet(a,b,l,T,L):
        return chart(a,b,b+2*a+l,3+l,T,L)

    for a,b,c,d,*T in n5:
        f,_ = chart(a,b,c,d,T,5)
        assert h15(f,4)==(2+6*a+3*b+8*c+3*d)%p and not any(f[4:])
    for a,b,l,*T in n6:
        f,_ = sheet(a,b,l,T,6)
        assert quo(f[4:],p**5)==((7*(l-1)*(l-8))%p,0,0,0)
    for l in (1,8):
        for a,b,*T in n7:
            f,_ = sheet(a,b,l,T,7)
            G = (1+6*a+3*b,3+8*a+b,(10 if l==1 else 7)+8*a+b)
            assert tuple(x%p for x in head(f,4))==tuple(
                (x+dot(row,T))%p for x,row in zip(G,D))
            assert h15(f,5)%p==((2 if l==1 else 1)+9*a+9*b+dot(S,T))%p
            assert all(x%p**6==0 for x in f[4:])
            assert mixed(f,7,5,4*(l-1)*p*p)==4*p**6
        f,_ = sheet(0,0,l,(0,)*7,6)
        T = solve4([-v for v in head(f,4)+(h15(f,5),)])
        f,_ = sheet(0,0,l,T,6)
        step = solve3([-v for v in head(f,5)])
        _,x = sheet(0,0,l,add(T,step,p),6)
        assert tuple(v%p**2 for v in x)==X27
        veto(x,6,29,4)
        print("x3=27: p^6 root blocked at p^7",l,x)

check49()
check27()
print("terminal histogram",119,1,1)
print("aggregate roots p^2 through p^8",p**2,2*p**7,2*p**11,
      2*p**14,3*p**16,p**18,0)
