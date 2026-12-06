from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import sys

p = 11
root = Path(sys.argv[1]).resolve()
for name, digest in (
    ("ramified.py", "277f20025fb32d7680c535985fa05588c589bcbc7a845840b0ed08a2f75b0d40"),
    ("final_cpp_canonical.json", "9c630bd0d81a8ca9bcf25b1dc37384b2e4f58d2fcdf0056aee3e14ca3ed4c463"),
):
    assert sha256((root / name).read_bytes()).hexdigest() == digest
sys.path.insert(0, str(root))
from ramified import residual, k

assert tuple(k) == (1740,1722,1688,1362)
cat = json.loads((root / "final_cpp_canonical.json").read_bytes())
seed = tuple(t for row in cat[7][0] for t in row[1:])
assert seed == (0,1,4,6,1,5,0,0,5,8,8,9,8,4,0,0,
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
            if t != i and row[j]%p:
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
    cols = [tuple((b-a)%(p*q)//q
                  for a,b in zip(f,F(modify(x,j,q),p*q)))
            for j in range(32)]
    return cols,[a//q for a in f]

cols,c = digit(seed,1)
J0 = list(zip(*cols))
piv,solve = frame(J0)
rows,_ = frame(cols)
free = [j for j in range(32) if j not in piv]
out = [i for i in range(33) if i not in rows]
assert len(piv)==27 and free==[27,28,29,30,31]
assert out==[14,15,28,29,30,31]
assert not any(J0[i][j] for i in (15,28,29,30,31) for j in range(32))
y = [(a+p*b)%p**2 for a,b in zip(seed,solve([-a for a in c]))]
assert not any(F(y,p**2))
_,regular = frame([[J0[i][j] for j in piv] for i in rows])

s = 7
B = 75+47*s+8*s*s
kap = 161+38*s+2*s*s
assert (B,kap)==(796,525)

def graph(h,level):
    a = (45,4,85,7,0)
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

def fourth(t,v,w,z,d):
    return (5*B-t+4*v-3*w+5*z+p*d,t,v,w,z)

def fifth(v,w,z,b,d):
    return fourth(-v-5*(3*z+kap)+p*b,v,w,z,d)

def nodes(weights,cut):
    return [a for a in product(*(range(1+cut//w) for w in weights))
            if sum(i*w for i,w in zip(a,weights))<=cut]

def quo(vals,q):
    assert all(a%q==0 for a in vals)
    return tuple(a//q for a in vals)

n3 = nodes((2,2,2,2,2),3)
for h in n3:
    h0,h1,v,w,z = h
    C = quo(graph(h,4)[0],p**3)
    assert C==(5*(B+3*(-3*h0-3*h1+v+2*w+4*z))%p,0,0,0,0,0)

n4 = nodes((2,2,2,2,3),4)
for t,v,w,z,d in n4:
    C = quo(graph(fourth(t,v,w,z,d),5)[0],p**4)
    assert C[1:]==(25*(9*(t+v)+3*z+kap)%p,0,0,0,0)

n7 = nodes((2,2,3,3,3),7)
for v,w,a,b,d in n7:
    f,_ = graph(fifth(v,w,53+p*a,b,d),8)
    C = quo(f[:1],p**4)+quo(f[1:2],p**5)+quo(f[2:3],p**6)+quo(f[3:],p**7)
    G = (3+10*v+10*d,6+10*v+6*w+10*d+5*b,5+v+w+4*d+9*b+2*a)
    assert tuple(t%p for t in C)==tuple(t%p for t in
        (*G,9*G[0]+5*G[1]+52*G[2]+256+5*v-w,0,0))

def old(v,c,a,b,d,level):
    f,x = graph(fifth(v,256+5*v+p*c,53+p*a,b,d),level)
    E = (f[3]-9*p**3*f[0]-5*p**2*f[1]-52*p*f[2])%p**level
    return f,E,x

def low(v):
    return (-232-7*v,-1509-6*v,2742+32*v)

def c0(v):
    return -1020-39*v

n8 = nodes((2,3),8)
for v,c in n8:
    f,E,_ = old(v,c,*low(v),9)
    G = quo(f[:1],p**4)+quo(f[1:2],p**5)+quo(f[2:3],p**6)
    assert tuple(t%p for t in G)==(0,0,0)
    assert quo((E,)+f[4:],p**8)==((c0(v)-c)%p,0,0)

def G10(v,e,A,H,D):
    a,b,d = (x+p*y for x,y in zip(low(v),(A,H,D)))
    f,E,x = old(v,c0(v)+p*e,a,b,d,10)
    return (quo(f[:1],p**5)+quo(f[1:2],p**6)+quo(f[2:3],p**7)
            +quo((E,)+f[4:],p**9)),x

n9 = nodes((2,4,4,4,4),9)
assert len(n9)==27
for v,e,A,H,D in n9:
    C,_ = G10(v,e,A,H,D)
    expected = (
        7+6*v+10*v*v+10*D,
        1+8*v+6*v*v+10*D+5*H,
        5+7*v+4*v*v+4*D+9*H+2*A,
        6+10*v+8*v*v+5*v**3+(1+5*v)*D+(3+6*v)*H+(10+5*v)*A-e,
        7+10*v+2*v*v+9*D+H+5*A,
        10,
    )
    assert tuple(t%p for t in C)==tuple(t%p for t in expected)

def control(v,bump=0):
    e = (4*v*v+3*v+bump)%p
    normal = [0,0,0]  # A, H, D
    for r in range(5):
        for row,j,pivot,depth in ((0,2,10,5),(1,1,5,4),(2,0,2,3)):
            if r>=depth:
                continue
            scale = p**r
            g = G10(v,e,*normal)[0][row]
            normal[j] += scale*(-quo((g,),scale)[0]*pow(pivot,-1,p)%p)
    C,x10 = G10(v,e,*normal)
    assert C==(0,0,0,-bump%p,(5*v-2)%p,10)
    q = p**9
    expected = {29:-bump%p,30:(5*v-2)%p,31:10}
    assert quo(F(x10,p*q),q)==tuple(expected.get(i,0) for i in range(33))
    x9 = tuple(t%q for t in x10)
    cols,c = digit(x9,9)
    assert all(col[29]==col[30]==col[31]==0 for col in cols)
    jac = list(zip(*cols))
    piv,solve = frame(jac)
    assert len(piv)==27 and c[31]==10 and solve([-t for t in c]) is None
    piv,solve = frame(jac[:31]+jac[32:])
    step = solve([-t for t in c[:31]+c[32:]])
    assert len(piv)==27 and (step is not None)==(not (expected[29] or expected[30]))
    if step is not None:
        f = F(tuple(a+q*b for a,b in zip(x9,step)),p*q)
        assert quo(f,q)==tuple(10 if i==31 else 0 for i in range(33))
    return x10

yes,no = control(7),control(7,1)
assert yes!=no and tuple(t%p**4 for t in yes)==tuple(t%p**4 for t in no)
print("row31 only",yes)
print("matched row29 plus row31",no)

prior = (461571330,1,364550729,1838473137,1750452276,1008092959,2218568363,2213819509,
         1947804292,50955715,2274324478,867638495,37274124,60473296,241552850,1881071082,
         222832800,632038370,1778217904,1685338995,53385144,706930310,1238571433,2235046055,
         2277048383,879603353,1989343575,16717864,9500849,938,35046,488235)
assert tuple(t%p**2 for t in prior)==tuple(t%p**2 for t in yes)
cols,c = digit(prior,9)
assert c[31]==10 and all(col[31]==0 for col in cols)
print("previous ninth root, raw row31",c[31])
print("nodes",len(n3),len(n4),len(n7),len(n8),len(n9))
print("counts",p**18,0,p**18,p**13)
