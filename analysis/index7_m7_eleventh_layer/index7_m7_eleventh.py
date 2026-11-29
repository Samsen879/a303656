from hashlib import sha256
from itertools import product
import json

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
# Frozen final_cpp_canonical.json[7][0], omitting each block's first entry.
seed = (0,1,4,6,1,5,0,0,5,8,8,9,8,4,0,0,
        3,7,1,10,10,9,0,0,5,2,10,9,6,3,0,0)

def F(x,mod):
    blocks = [[k[i]] + list(x[8*i:8*i+8]) for i in range(4)]
    return tuple(residual(blocks,mod,twist=1)) + ((x[1]-1)%mod,)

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

def digit(x,level):
    q = p**level
    f = F(x,p*q)
    assert all(a%q==0 for a in f)
    cols = [tuple((b-a)%(p*q)//q for a,b in zip(f,F(modify(x,j,q),p*q)))
            for j in range(32)]
    return cols,[a//q for a in f]

cols,c = digit(seed,1)
J0 = list(zip(*cols))
piv,solve = frame(J0)
rows,_ = frame(cols)
free = [j for j in range(32) if j not in piv]
out = [i for i in range(33) if i not in rows]
assert len(piv)==27 and free==[27,28,29,30,31]
assert out==[14,15,28,29,30,31] and not any(J0[14]+J0[15]+J0[28])
y = [(a+p*b)%p**2 for a,b in zip(seed,solve([-a for a in c]))]
assert not any(F(y,p**2))
_,regular = frame([[J0[i][j] for j in piv] for i in rows])

def graph(s,h,level):
    a = (162+20*s,12+2*s,77+9*s,s,14)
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

def normal(s,U,Z,W,T,d):
    u = U-4*(5+3*s+10*s*s)
    v = Z-6*(5+10*s+8*s*s+6*u)-9*W-5*T
    return (u-v+3*T,v,6+7*s+s*s+3*u-2*W+5*T+p*d,W,T)

def quo(f,q):
    assert all(a%q==0 for a in f)
    return tuple(a//q for a in f)

def nodes(weights,cut):
    return [a for a in product(*(range(1+cut//w) for w in weights))
            if sum(i*w for i,w in zip(a,weights))<=cut]

n5 = nodes((1,2,2,2,2,2),4)
assert len(n5)==35
for s,u,v,w,t,e in n5:
    h = (u-v+3*t,v,6+7*s+s*s+3*u-2*w+5*t+e,w,t)
    C = quo(graph(s,h,5)[0],p**4)
    assert C==(e*(3*e+3*u+5+3*s+10*s*s)%p,8*e*e%p,0,0,0,0)

n6 = nodes((1,2,2,2,2,3),5)
assert len(n6)==49
for s,U,Z,W,T,d in n6:
    C = quo(graph(s,normal(s,U,Z,W,T,d),6)[0],p**5)
    h = (2*Z*Z+(10+10*s+3*s*s+(5+2*s)*U+5*T)*Z
         +(10+9*s)*U*U+(10+7*s)*U*T+(5+5*s)*U*W+3*U*d)
    assert C==(h%p,(Z*Z+9*U*U)%p,0,0,0,0)

n7 = nodes((1,2,2,3),6)
assert len(n7)==39
for s,W,T,d in n7:
    L = (5+5*s)*W+(10+7*s)*T+3*d
    M = 10+10*s+3*s*s+5*T
    f = 4*L+(10-s)*M+(10+3*s)*W+4+10*s+9*s*s+8*s**3
    g = (5-4*s)*M+(9-3*s)*W+7+3*s+s*s+3*s**3
    C = quo(graph(s,normal(s,0,0,W,T,d),7)[0],p**6)
    assert C==((L*f+M*g)%p,(7*L*L+8*M*M)%p,0,0,0,0)
assert pow(2,(p-1)//2,p)==p-1

def eighth_section(s,A,B,W,R,V):
    T = 9*(p*V-10-10*s-3*s*s)
    d = 4*(p*R-(5+5*s)*W-(10+7*s)*T)
    return normal(s,p*A,p*B,W,T,d)

def shifts(s,W):
    a = 6+4*s+8*s*s+s**3+(4+10*s)*W
    b = 3+6*s+2*s*s+6*s**3+(7+5*s)*W
    return 8*a,6*b

def fg(s,W):
    f = -3*W*W-2*W*s*s+2*W*s+2*W+3*s**4+5*s**3-2*s*s+4*s+4
    g = -5*W*s-W-3*s**3-4*s*s+4*s+4
    return f,g

def ab(s,W):
    a = -4*W*W+2*W*s*s-4*W*s-3*W+s**4+2*s**3-5*s*s+5*s+4
    b = 4*W*W-2*W*s*s-3*W*s-2*W+2*s**4+2*s**3+5*s*s+2*s+4
    return a,b

n8 = nodes((1,3,3,2,4,3),8)
assert len(n8)==101
for s,A,B,W,R,V in n8:
    a,b = shifts(s,W)
    X,Y = A+a,B+b
    f,g = fg(s,W)
    h = -(1+2*s)*X*X+(5+2*s)*X*Y+2*Y*Y+X*(R+f)+Y*(V+g)
    C = quo(graph(s,eighth_section(s,A,B,W,R,V),8)[0],p**7)
    assert C==(h%p,(Y*Y-2*X*X)%p,0,0,0,0)

def ninth_section(s,W,I,J,R,V):
    a,b = shifts(s,W)
    return eighth_section(s,p*I-a,p*J-b,W,R,V)

n9 = nodes((1,2,4,4,4,3),8)
assert len(n9)==80
for s,W,I,J,R,V in n9:
    f,g = fg(s,W)
    a,b = ab(s,W)
    r,z = R+f,V+g
    h = r*(I+a)+z*(J+b)+4*r*r-(s+1)*r*z+(5-4*s)*z*z+s+5
    C = quo(graph(s,ninth_section(s,W,I,J,R,V),9)[0],p**8)
    assert C==(h%p,(7*r*r+8*z*z-1)%p,0,0,0,0)

pairs = [(r,z) for r in range(p) for z in range(p) if (7*r*r+8*z*z)%p==1]
assert pairs==[(2,3),(2,8),(4,2),(4,9),(5,5),(5,6),
               (6,5),(6,6),(7,2),(7,9),(9,3),(9,8)]

def tenth_section(r,z,s,W,J,M,K,N):
    f,g = fg(s,W)
    a,b = ab(s,W)
    I0 = -pow(r,-1,p)*(r*a+z*(J+b)+4*r*r-(s+1)*r*z+(5-4*s)*z*z+s+5)
    h = ninth_section(s,W,I0+p*M,J,r-f+p*K,z-g+p*N)
    return h,I0+a+8*r-(s+1)*z,J+b-(s+1)*r+2*(5-4*s)*z

n10 = nodes((1,2,4),9)
assert len(n10)==44
packet = []
for r,z in pairs:
    for s,W,J in n10:
        h,*_ = tenth_section(r,z,s,W,J,0,0,0)
        C = quo(graph(s,h,10)[0],p**9)
        assert C[2:]==(0,0,0,0)
        packet.append((r,z,s,W,J,*C[:2]))
digest = sha256(json.dumps(packet,separators=(",",":")).encode()).hexdigest()
assert digest=="70587df03d810eefd4edd66b8210af60b14579e596ba609c7d44f701167e6b7f"

n11 = nodes((1,2,4,5,5,4),10)
assert len(n11)==115
for r,z in pairs:
    want = (8*z**3%p,0,0,0)
    for s,W,J,M,K,N in n11:
        h,*_ = tenth_section(r,z,s,W,J,M,K,N)
        f,_ = graph(s,h,11)
        assert quo(f[2:],p**10)==want

def control(r,z,s,W,J,N,bump=0):
    h,kappa,nu = tenth_section(r,z,s,W,J,0,0,0)
    base = quo(graph(s,h,10)[0],p**9)
    K = -pow(14*r,-1,p)*(base[1]+16*z*N)%p
    M = -pow(r,-1,p)*(base[0]+kappa*K+nu*N)%p
    h,*_ = tenth_section(r,z,s,W,J,M,K,N)
    f,_ = graph(s,h,11)
    q = p**10
    k1 = -pow(14*r,-1,p)*quo(f[:2],q)[1]%p
    m1 = (-pow(r,-1,p)*(f[0]//q+kappa*k1)+bump)%p
    h,*_ = tenth_section(r,z,s,W,J,M+p*m1,K+p*k1,N)
    f,x11 = graph(s,h,11)
    C = (r*bump%p,0,8*z**3%p,0,0,0)
    assert quo(f,q)==C
    assert quo(F(x11,p*q),q)==tuple(
        C[out.index(i)] if i in out else 0 for i in range(33))
    x10 = tuple(t%q for t in x11)
    cols,c = digit(x10,10)
    assert all(col[14]==col[15]==col[28]==0 for col in cols)
    assert (c[14],c[15],c[28])==C[:3]
    jac = list(zip(*cols))
    piv,solve = frame(jac)
    assert len(piv)==27 and solve([-t for t in c]) is None
    piv,solve = frame(jac[:28]+jac[29:])
    step = solve([-t for t in c[:28]+c[29:]])
    assert len(piv)==27 and (step is not None)==(bump%p==0)
    if step is not None:
        child = tuple(a+q*b for a,b in zip(x10,step))
        assert quo(F(child,p*q),q)==tuple(C[2] if i==28 else 0 for i in range(33))
    return x11

yes = control(2,3,0,0,0,0)
no = control(2,3,0,0,0,0,1)
assert yes!=no and tuple(t%p**6 for t in yes)==tuple(t%p**6 for t in no)
print("row28 only",yes)
print("matched row14 plus row28",no)

parents = set()
for s in range(p):
    for r,z in pairs:
        x = control(r,z,s,2,s,1)
        parents.add(tuple(t%p**2 for t in x))
assert len(parents)==p

prior = (16062582030,1,20437901279,23321848842,1721985695,13422736970,5666737604,2679183023,
         7137980184,13756244598,23862100149,10948140487,8374446550,25182358139,14439196079,25800117475,
         19412155370,2237880135,25171256078,2700671896,4697009525,23456736906,15357599301,6680979283,
         15537243573,25694937974,5539839392,25680752359,249672627,25928390865,0,25937401886)
assert tuple(t%p**2 for t in prior)==tuple(t%p**2 for t in yes)
cols,c = digit(prior,10)
assert c[28]==7 and all(col[28]==0 for col in cols)
print("previous tenth root, raw row28",c[28])
print("nodes per pair",len(n10),len(n11))
print("counts",len(parents),len(pairs)*len(parents),12*p**28,0,12*p**31,12*p**32)
