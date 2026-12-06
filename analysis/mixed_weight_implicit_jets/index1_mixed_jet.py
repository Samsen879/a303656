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
# Frozen final_cpp_canonical.json[1][0], dropping each block's first entry.
seed = (0,0,1,0,2,6,0,0,8,4,1,7,8,2,0,0,
        7,4,5,6,1,3,0,0,4,7,2,4,0,8,0,0)

def F(x,mod):
    blocks = [[k[i]] + list(x[8*i:8*i+8]) for i in range(4)]
    return tuple(residual(blocks,mod,twist=1)) + ((x[2]-1)%mod,)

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
assert len(piv)==27 and free==[27,28,29,30,31]
assert out==[14,15,28,29,30,31]
_,regular = frame([[J0[i][j] for j in piv] for i in rows])

center = (40721934,179125804,1,92464768,187648529,76536873,144102838,41797305,
          60537474,82858571,102859032,47698713,151181379,183526323,165904211,180611750,
          26509226,142300415,192493504,72983191,19288413,31027890,50897715,141640983,
          126055527,151300156,177798645,63034,26257,2340,1001,1254)
assert tuple(a%p for a in center)==seed and not any(F(center,p**8))

def graph(h,level):
    x = list(seed)
    for j,a in zip(free,h):
        x[j] = a%p**level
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

def point(x,u,v,level):
    a = [center[i] for i in free]
    for j,w,t in ((1,2,x),(0,3,u),(2,4,v)):
        a[j] += p**w*t
    return graph(a,level)

def nodes(weights,cut):
    return [a for a in product(*(range(1+cut//w) for w in weights))
            if sum(i*w for i,w in zip(a,weights))<=cut]

E = (9,8,8,8,8,8)
P = max(E)
w = (3,4)
alpha = nodes(w,P-1)
slot = {a:i for i,a in enumerate(alpha)}
cost = [sum(j*k for j,k in zip(a,w)) for a in alpha]
height = [P-t for t in cost]
moduli = [p**h for h in height]
origin = slot[(0,0)]
active = set(range(len(alpha)))
products = []
for i,a in enumerate(alpha):
    for j,b in enumerate(alpha):
        t = slot.get(tuple(x+y for x,y in zip(a,b)))
        if t is not None:
            products.append((i,j,t))

class Jet:
    def __init__(self,c):
        if isinstance(c,int):
            c = [c if i==origin else 0 for i in range(len(alpha))]
        self.c = tuple(a%m if j in active else 0
                       for j,(a,m) in enumerate(zip(c,moduli)))
    def __add__(self,other):
        other = other if isinstance(other,Jet) else Jet(other)
        return Jet(x+y for x,y in zip(self.c,other.c))
    __radd__ = __add__
    def __neg__(self):
        return Jet(-x for x in self.c)
    def __sub__(self,other):
        return self+(-other)
    def __rsub__(self,other):
        return -self+other
    def __mul__(self,other):
        other = other if isinstance(other,Jet) else Jet(other)
        c = [0]*len(alpha)
        for i,j,t in products:
            if t in active:
                c[t] += self.c[i]*other.c[j]
        return Jet(c)
    __rmul__ = __mul__
    def __mod__(self,m):
        assert m==p**P
        return self

def monomial(i,a):
    return Jet(a if j==i else 0 for j in range(len(alpha)))

def implicit_jet(x):
    global active
    active = {i for i,t in enumerate(cost) if t+2*x<P}
    state = list(map(Jet,point(x,0,0,P)[1]))
    state[free[0]] += monomial(slot[(1,0)],1)
    state[free[2]] += monomial(slot[(0,1)],1)
    for deg in range(1,1+max(map(sum,alpha))):
        group = [i for i,a in enumerate(alpha) if i in active and sum(a)==deg]
        if not group:
            continue
        for d in range(max(height[i] for i in group)):
            q = p**d
            f = F(state,p**P)
            for i in group:
                if d>=height[i]:
                    continue
                c = [f[j].c[i] for j in rows]
                assert all(a%q==0 for a in c)
                for j,a in zip(piv,regular([-t//q for t in c])):
                    state[j] += monomial(i,q*a)
    f = F(state,p**P)
    assert all(not any(f[j].c) for j in rows)
    return [f[j].c for j in out]

def newton(vals,mod):
    out = []
    while vals:
        out.append(vals[0]%mod)
        vals = [y-x for x,y in zip(vals,vals[1:])]
    return out

def eval_newton(coeff,x,mod):
    val,b = 0,1
    for k,a in enumerate(coeff):
        val += a*b
        b = b*(x-k)//(k+1)
    return val%mod

samples = [implicit_jet(x) for x in range((P-1)//2+1)]
packet = {}
for j,e in enumerate(E):
    for i,t in enumerate(cost):
        if t>=e:
            continue
        count = (e-1-t)//2+1
        modulus = p**(e-t)
        packet[j,i] = newton([samples[x][j][i] for x in range(count)],modulus)

def predict(x,u,v):
    out = [0]*len(E)
    for (j,i),coeff in packet.items():
        t = cost[i]
        a,b = alpha[i]
        out[j] += p**t*eval_newton(coeff,x,p**(E[j]-t))*u**a*v**b
    return tuple(a%p**e for a,e in zip(out,E))

lower = nodes((2,3,4),P-1)
for x,u,v in lower+[(-3,14,2),(12,-1,19),(11,11,11)]:
    f,_ = point(x,u,v,P)
    assert predict(x,u,v)==tuple(a%p**e for a,e in zip(f,E))

i = slot[(1,1)]
assert (packet[0,i][0],packet[1,i][0])==(13,2)
f11 = point(0,1,1,9)[0][0]
f10 = point(0,1,0,9)[0][0]
f01 = point(0,0,1,9)[0][0]
f00 = point(0,0,0,9)[0][0]
assert (f11-f10-f01+f00)%p**9==13*p**7
assert (13-13%p)*p**7==p**8

assert point(0,0,0,8)[1]==center
bad = point(0,0,1,8)[1]
assert tuple(a%p**4 for a in center)==tuple(a%p**4 for a in bad)
cols,c = digit(tuple(a%p**7 for a in bad),7)
assert [c[i] for i in out]==[10,0,0,0,0,0]
piv_bad,solve_bad = frame(list(zip(*cols)))
assert len(piv_bad)==27 and solve_bad([-a for a in c]) is None
assert all(col[14]==0 for col in cols)

roots7,roots8 = [],[]
for u,v in product(range(p),repeat=2):
    f = predict(0,u,v)
    if all(a%p**7==0 for a in f):
        roots7.append((u,v))
    if all(a%p**8==0 for a in f):
        roots8.append((u,v))
assert roots7==[(0,v) for v in range(p)] and roots8==[(0,0)]

print("jet slots and heights",list(zip(alpha,height)))
print("outer base solves",len(samples),"direct mixed nodes",len(lower))
print("active slots per node",[sum(t+2*x<P for t in cost)
                               for x in range(len(samples))])
print("mixed coefficients",packet[0,i][0],packet[1,i][0])
print("fixed x=0 field-digit roots",len(roots7),len(roots8))
print("matched eighth-layer positive",center)
print("matched seventh-layer only",bad)
