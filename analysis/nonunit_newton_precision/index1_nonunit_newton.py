from hashlib import sha256
from math import comb, factorial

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
# Literal final_cpp_canonical.json[1][0], omitting block labels.
seed = (0,0,1,0,2,6,0,0,8,4,1,7,8,2,0,0,
        7,4,5,6,1,3,0,0,4,7,2,4,0,8,0,0)

def F(x,mod):
    blocks = [[k[i]]+list(x[8*i:8*i+8]) for i in range(4)]
    return tuple(residual(blocks,mod,twist=1))+((x[2]-1)%mod,)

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
assert out==[14,15,28,29,30,31] and not any(J0[14])
_,regular = frame([[J0[i][j] for j in piv] for i in rows])

center = (40721934,179125804,1,92464768,187648529,76536873,144102838,41797305,
          60537474,82858571,102859032,47698713,151181379,183526323,165904211,180611750,
          26509226,142300415,192493504,72983191,19288413,31027890,50897715,141640983,
          126055527,151300156,177798645,63034,26257,2340,1001,1254)
assert tuple(t%p for t in center)==seed and not any(F(center,p**8))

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

j = 27
a0 = center[j]

def point(t,level):
    h = [center[i] for i in free]
    h[free.index(j)] += p*t
    return graph(h,level)

E = 12
q = p**E
qh = q*p
i14 = out.index(14)
assert point(0,8)[1]==center

def diff(values,k,mod):
    return sum((-1)**(k-j)*comb(k,j)*v
               for j,v in enumerate(values[:k+1]))%mod

def newton_value(delta,t,mod):
    value,b = 0,1
    for j,c in enumerate(delta):
        value += c*b
        b = b*(t-j)//(j+1)
    return value%mod

def falling(t,k):
    z = 1
    for j in range(k):
        z *= t-j
    return z

def alternate(x,mod):
    g = 1
    for i in range(p):
        g = g*(x[j]-a0-p*i)%mod
    f = list(F(x,mod))
    f[14] = (f[14]-4*g)%mod
    return tuple(f)

cheap = [point(t,E)[0][i14] for t in range(p+1)]
delta = [diff(cheap,k,q) for k in range(p+1)]
assert delta[11]==0

# Only these two endpoints are raised in the reconstruction.
mixed = cheap[:]
mixed[0] = point(0,E+1)[0][i14]
mixed[11] = point(11,E+1)[0][i14]
assert all(comb(11,j)%p==0 for j in range(1,11))
d11 = diff(mixed,11,qh)
assert d11==7*q
c11 = (d11//p)*pow(factorial(11)//p,-1,q)%q
assert c11==4*p**11

low = [delta[j]*pow(factorial(j),-1,q)%q for j in range(11)]
for t in range(-15,30):
    f,x = point(t,E)
    assert alternate(x,q)==F(x,q)
    assert f[i14]==newton_value(delta,t,q)
    assert f[i14]==sum(v*falling(t,j) for j,v in enumerate(low))%q

# Separate full high-precision replay.
high = [point(t,E+1)[0][i14] for t in range(p+1)]
assert diff(high,11,qh)==d11
alt_high = [alternate(point(t,E+1)[1],qh)[14] for t in range(p+1)]
assert diff(alt_high,11,qh)==0
_,x11 = point(11,E+1)
difference = tuple((x-y)%qh for x,y in zip(F(x11,qh),alternate(x11,qh)))
assert difference==tuple(7*q if i==14 else 0 for i in range(33))
assert tuple(t%p for t in x11)==seed

h = [center[i] for i in free]
h[2] += p**4
_,bad = graph(h,8)
assert tuple(t%p**4 for t in center)==tuple(t%p**4 for t in bad)
cols,c = digit(tuple(t%p**7 for t in bad),7)
assert c[14]==10 and all(col[14]==0 for col in cols)
piv_bad,solve_bad = frame(list(zip(*cols)))
assert len(piv_bad)==27 and solve_bad([-a for a in c]) is None
assert not any(F(center,p**8)) and not any(alternate(center,p**8))

print("Delta11 at 12 digits",delta[11])
print("Delta11 at 13 digits, scaled",d11//q)
print("falling coefficient at 12 digits, scaled",c11//p**11)
print("alternate Delta11 at 13 digits",diff(alt_high,11,qh))
print("original row14 difference at X=11, scaled",difference[14]//q)
print("original X=11 graph point",x11)
print("matched seventh-layer only, row14=10",bad)
