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
# Frozen final_cpp_canonical.json[7][0], dropping each block's first entry.
seed = (0,1,4,6,1,5,0,0,5,8,8,9,8,4,0,0,
        3,7,1,10,10,9,0,0,5,2,10,9,6,3,0,0)

def blocks(x):
    return [[k[i]]+list(x[8*i:8*i+8]) for i in range(4)]

def F(x,mod):
    return tuple(residual(blocks(x),mod,twist=1))+((x[1]-1)%mod,)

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
        z = list(x)
        z[j] += q
        cols.append(tuple((b-a)%(p*q)//q for a,b in zip(f,F(z,p*q))))
    return cols,[a//q for a in f]

cols,c = digit(seed,1)
J0 = list(zip(*cols))
piv,solve = frame(J0)
rows,_ = frame(cols)
free = [j for j in range(32) if j not in piv]
out = [i for i in range(33) if i not in rows]
assert len(piv)==27 and free==[27,28,29,30,31]
assert out==[14,15,28,29,30,31] and not any(J0[28])
y = [(a+p*b)%p**2 for a,b in zip(seed,solve([-a for a in c]))]
assert not any(F(y,p**2))
_,regular = frame([[J0[i][j] for j in piv] for i in rows])

def graph0(a,h,level):
    x = y[:]
    for j,b,c in zip(free,a,h):
        x[j] = (y[j]+p*b+p**2*c)%p**level
    for d in range(1,level):
        q = p**d
        f = F(x,p*q)
        assert all(f[i]%q==0 for i in rows)
        step = regular([-f[i]//q for i in rows])
        for i,b in zip(piv,step):
            x[i] = (x[i]+q*b)%p**level
    f = F(x,p**level)
    assert all(f[i]==0 for i in rows)
    return tuple(f[i] for i in out),tuple(x)

def graph(s,h,level):
    return graph0((162+20*s,12+2*s,77+9*s,s,14),h,level)

def quo(f,q):
    assert all(a%q==0 for a in f)
    return tuple(a//q for a in f)

def nodes(weights,cut):
    return [a for a in product(*(range(1+cut//w) for w in weights))
            if sum(i*w for i,w in zip(a,weights))<=cut]

zero = (0,)*5
for a in nodes((1,)*5,2):
    u = a[0]+a[1]-3*a[4]
    L = a[2]+2*a[3]-5*a[4]-3*u-7
    C = quo(graph0(a,zero,3)[0],p**2)
    assert C==((3*L*L+3*u*L)%p,8*L*L%p,0,0,0,0)

def old_parent(x,m,e,s):
    t = m-3*x+5+2*s
    d = e+2*m
    return (x+10*t+3*d,t,3*x+7+9*s+5*d,s,d)

for x,m,e,s in nodes((1,)*4,3):
    C = quo(graph0(old_parent(x,m,e,s),zero,4)[0],p**3)
    assert C[1:]==((3*e*e+4*x*x*e+6*x*x*m)%p,
                    e*e*(8+3*e+2*m+x)%p,8*e**3%p,0,0)
for m,e,s in nodes((1,)*3,3):
    C = quo(graph0(old_parent(0,m,e,s),zero,4)[0],p**3)
    assert C[0]==e*(2+9*e+6*m)%p
assert len({tuple(t%p for t in old_parent(x,m,0,s))
            for x,m,s in product(range(p),repeat=3) if not x*m%p})==231

def h9(s,W,I,J,r,z):
    f = -3*W*W-2*W*s*s+2*W*s+2*W+3*s**4+5*s**3-2*s*s+4*s+4
    g = -5*W*s-W-3*s**3-4*s*s+4*s+4
    R,V = r-f,z-g
    T = 9*(p*V-10-10*s-3*s*s)
    d = 4*(p*R-(5+5*s)*W-(10+7*s)*T)
    a = 8*(6+4*s+8*s*s+s**3+(4+10*s)*W)
    b = 6*(3+6*s+2*s*s+6*s**3+(7+5*s)*W)
    U,Z = p*(p*I-a),p*(p*J-b)
    u = U-4*(5+3*s+10*s*s)
    v = Z-6*(5+10*s+8*s*s+6*u)-9*W-5*T
    return (u-v+3*T,v,6+7*s+s*s+3*u-2*W+5*T+p*d,W,T)

mod = p*p
class Jet:
    def __init__(self,a):
        self.c = tuple(t%mod for t in ((a,0,0,0) if isinstance(a,int) else a))
    def __add__(self,other):
        if not isinstance(other,Jet):
            other = Jet(other)
        return Jet(a+b for a,b in zip(self.c,other.c))
    __radd__ = __add__
    def __neg__(self):
        return Jet(-a for a in self.c)
    def __sub__(self,other):
        return self+(-other)
    def __rsub__(self,other):
        return -self+other
    def __mul__(self,other):
        if not isinstance(other,Jet):
            other = Jet(other)
        a,b = self.c,other.c
        return Jet(sum(a[i]*b[j-i] for i in range(j+1)) for j in range(4))
    __rmul__ = __mul__
    def __mod__(self,m):
        assert m==mod
        return self

def cubic(s):
    direction = (72,-45,9*(5-4*p*(10+7*s)),0,9)
    _,x = graph(s,h9(s,0,0,0,0,0),2)
    x = list(map(Jet,x))
    for j,t in zip(free,direction):
        x[j] += Jet((0,t,0,0))
    for e in range(1,4):
        for q in (1,p):
            f = F(x,mod)
            assert all(f[i].c[e]%q==0 for i in rows)
            step = regular([-f[i].c[e]//q for i in rows])
            for i,t in zip(piv,step):
                c = [0]*4
                c[e] = q*t
                x[i] += Jet(c)
    f = F(x,mod)
    assert all(not any(f[i].c) for i in rows)
    f,(A,B,C,_) = residual(blocks(x),mod,twist=1,full=True)
    ans = []
    for d in range(29,33):
        terms = [(A[i]*B[d-i]-C[i]*C[d-i]).c[3] for i in range(d-16,17)]
        ans.append(sum(terms)%mod)
        if d==29:
            print("literal cubic terms",s,terms,ans[-1])
        assert ans[-1]==f[d-1].c[3]
    assert ans==[8*p,0,0,0]

cubic(0)
cubic(1)

lower = [a for a in nodes((1,2,4,4,4,3),10) if a[-1]<=2]
assert len(lower)==158
for a in lower:
    f,_ = graph(a[0],h9(*a),11)
    assert quo(f[2:],p**10)==(8*a[-1]**3%p,0,0,0)
print("lower",len(lower))

base = (185009268356,1,62312288636,39660955945,213444783927,192626761486,104293081596,105690140490,
        166916838335,153860146283,133378229608,31252001108,43224594542,257552699826,8135982041,78482798493,
        40275829267,170307643766,212673272318,3067385023,88692031218,253043956262,777652271,104198326089,
        15554959183,97409498815,58070166164,285251641640,58344039,77772753,0,285311647896)
bad = (216293264055,1,97764767368,247149723387,276907413630,283027747755,21787942704,208562916199,
       264524534752,108814664736,119551196003,30222724167,229690247597,144610371393,39896527649,47946401536,
       121992623514,238188546603,152980524423,198929397622,84605039991,276736813076,99508518362,253996209566,
       117414402000,226733451815,43665603673,5518786,285306238454,83087436,0,285311647896)
assert base!=bad and tuple(t%p**6 for t in base)==tuple(t%p**6 for t in bad)
for x,a in ((base,0),(bad,2)):
    want = tuple(a if i==14 else 7 if i==28 else 0 for i in range(33))
    assert quo(F(x,p**11),p**10)==want
    cols,c = digit(tuple(t%p**10 for t in x),10)
    assert all(col[14]==col[28]==0 for col in cols)
    assert (c[14],c[28])==(a,7)
    mat = list(zip(*cols))
    piv,sol = frame(mat)
    assert len(piv)==27 and sol([-t for t in c]) is None
    piv,sol = frame(mat[:28]+mat[29:])
    assert len(piv)==27 and (sol([-t for t in c[:28]+c[29:]]) is not None)==(not a)

f,x = graph(0,h9(0,0,0,0,2,0),11)
assert f[2:]==(0,0,0,0) and F(x,p**9)[15]==5*p**8
assert tuple(t%p**3 for t in x)==tuple(t%p**3 for t in base)
print("original controls: row28-only=7, row14+28=(2,7), off-norm row28=0")
survivors = [p**5,p**4,2*p*p-p,12*p,8*p,2*p,2*p,p+1,p,0]
print("parent ledger",survivors)
print("first failures",[a-b for a,b in zip(survivors,survivors[1:])])
