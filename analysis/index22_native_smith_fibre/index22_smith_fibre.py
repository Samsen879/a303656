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
# Frozen final_cpp_canonical.json[22][0], omitting block labels.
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
assert out==[14,15,26,27,28,29,30,31] and not any(J0[29])
B = [[J0[i][j] for j in piv] for i in rows]
_,regular = frame(B)

def smith_image(p,matrix,target,levels):
    r = len(levels)
    P = p**max(levels)
    A = [[v%P for v in row]+
         [p**levels[i]%P if j==i else 0 for j in range(r)]
         for i,row in enumerate(matrix)]
    b = [v%P for v in target]

    def valuation(x):
        if not x:
            return max(levels)
        a = 0
        while x%p==0:
            a += 1
            x //= p
        return a

    exponents = []
    for i in range(r):
        _,j,k = min((valuation(A[j][k]),j,k)
                    for j in range(i,r) for k in range(i,len(A[0])))
        A[j],A[i] = A[i],A[j]
        b[j],b[i] = b[i],b[j]
        for row in A:
            row[k],row[i] = row[i],row[k]
        a = valuation(A[i][i])
        exponents.append(a)
        if not A[i][i]:
            continue
        d = p**a
        scale = pow(A[i][i]//d,-1,P)
        A[i] = [v*scale%P for v in A[i]]
        b[i] = b[i]*scale%P
        for j in range(i+1,r):
            assert A[j][i]%d==0
            t = A[j][i]//d
            A[j] = [(x-t*y)%P for x,y in zip(A[j],A[i])]
            b[j] = (b[j]-t*b[i])%P
        for k in range(i+1,len(A[0])):
            assert A[i][k]%d==0
            t = A[i][k]//d
            for row in A:
                row[k] = (row[k]-t*row[i])%P
    return (all(v%p**a==0 for v,a in zip(b,exponents)),
            sum(levels)-sum(exponents),tuple(exponents))

center = (1,579833,1042298,26889,1266873,1164398,663223,986392,
          1081792,395440,969731,908056,1692494,1603024,16830,771859,
          550456,1047124,361770,821957,433756,1591489,366564,640090,
          606714,135750,152014,22335,45,200,286,484)
assert tuple(t%p for t in center)==seed and not any(F(center,p**6))
h0 = tuple(center[i] for i in free)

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

def point(t,level):
    return graph(tuple(a+p**3*b for a,b in zip(h0,t)),level)

def quo(v,q):
    assert all(a%q==0 for a in v)
    return tuple(a//q for a in v)

def unit(n,i):
    return tuple(int(k==i) for k in range(n))

zero = (0,)*7
assert point(zero,6)==((0,)*8,center)
A = list(zip(*(quo(point(unit(7,j),6)[0],p**4) for j in range(7))))
assert A==[(10,64,104,84,46,55,37),(55,0,110,33,55,66,55),
           (97,40,25,31,65,87,108),(66,72,33,53,32,24,107)]+[(0,)*7]*4
ok,logim,sigma = smith_image(p,A,[0]*8,[2]*8)
assert (ok,logim,sigma)==(True,7,(0,0,0,1,2,2,2,2))
full_sixth = p**(21-logim)
ok5,logim5,_ = smith_image(p,A,[0]*8,[1]*8)
assert ok5 and logim5==3
full_fifth = p**(14-logim5)
assert (full_fifth,full_sixth)==(p**11,p**14)
print("full parent smith exponents",sigma)
print("full mod-p^3 parent",tuple(t%p**3 for t in center))

two = [(row[1]%p**2,(row[0]+5*row[1])%p**2) for row in A]
assert two==[(64,88),(0,55),(40,55),(72,63)]+[(0,0)]*4
assert 88*pow(64,-1,p**2)%p**2==7*p

def plane(y1,y2):
    t = (p+y2,y1+5*(p+y2),0,0,0,0,0)
    return point(t,6)

tail_base,bad = plane(0,0)
assert quo(tail_base,p**5)==(0,0,0,8,0,0,0,0)
assert plane(0,-p)[1]==center
assert tuple(t%p**4 for t in center)==tuple(t%p**4 for t in bad)
cols,c = digit(tuple(t%p**5 for t in bad),5)
rnk,solve = frame(list(zip(*cols)))
assert len(rnk)==25 and solve([-a for a in c]) is None

_,solve_dual = frame(list(zip(*B)))
w = solve_dual([J0[27][j] for j in piv])
ell = [0]*33
ell[27] = 1
for i,a in zip(rows,w):
    ell[i] = -a%p
assert all(sum(a*b for a,b in zip(ell,col))%p==0 for col in cols)
assert sum(a*b for a,b in zip(ell,c))%p==8
print("row27 after eliminating the regular lift",8)

for z1,z2 in ((0,0),(1,0),(0,1),(2,10),(4,21)):
    f,_ = plane(p*p*z1,p*z2)
    assert quo(f,p**5)==(0,0,0,8*(1+z2)%p,0,0,0,0)
M = [[0,0],[0,8*p**5]]+[[0,0] for _ in range(4)]
b = list(tail_base[2:])
ok,logim,sigma_tail = smith_image(p,M,b,[6]*6)
assert (ok,logim,sigma_tail)==(True,1,(5,6,6,6,6,6))
print("slice",p**3,p**(3-logim),sigma_tail)
print("matched positive at p^6",center)
print("matched fifth-layer nonlift",bad)

nodes = [zero]+[unit(7,j) for j in range(7)]
for i in range(7):
    for j in range(i,7):
        nodes.append(tuple(a+b for a,b in zip(unit(7,i),unit(7,j))))
assert len(nodes)==36
for t in nodes:
    f,_ = point(t,7)
    assert f[out.index(29)]==4*p**6
cols,c = digit(center,6)
assert c[29]==4 and all(col[29]==0 for col in cols)
print("row29",c[29],"quadratic nodes",len(nodes))
print("full parent counts",full_fifth,full_sixth,0)
