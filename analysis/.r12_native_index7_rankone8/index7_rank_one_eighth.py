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

assert tuple(k) == (1740, 1722, 1688, 1362)
cat = json.loads((root / "final_cpp_canonical.json").read_bytes())
seed = tuple(t for row in cat[7][0] for t in row[1:])
assert seed == (0,1,4,6,1,5,0,0,5,8,8,9,8,4,0,0,
                3,7,1,10,10,9,0,0,5,2,10,9,6,3,0,0)

def F(x, mod):
    blocks = [[k[i]] + list(x[8*i:8*i+8]) for i in range(4)]
    return tuple(residual(blocks,mod,twist=1)) + ((x[1]-1) % mod,)

def frame(A):
    n, m = len(A[0]), len(A)
    R = [list(row) + [int(i == j) for j in range(m)] for i,row in enumerate(A)]
    piv = []
    for j in range(n):
        i = len(piv)
        t = next((t for t in range(i,m) if R[t][j] % p), None)
        if t is None:
            continue
        R[i], R[t] = R[t], R[i]
        a = pow(R[i][j],-1,p)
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

def modify(x, j, shift):
    return tuple(a + (shift if i == j else 0) for i,a in enumerate(x))

def digit(x, level):
    q = p**level
    f = F(x,p*q)
    assert all(a % q == 0 for a in f)
    cols = [tuple((b-a) % (p*q) // q
                  for a,b in zip(f,F(modify(x,j,q),p*q)))
            for j in range(32)]
    return cols, [a//q for a in f]

cols,c = digit(seed,1)
J0 = list(zip(*cols))
piv,solve = frame(J0)
rows,_ = frame(cols)
free = [j for j in range(32) if j not in piv]
out = [i for i in range(33) if i not in rows]
assert len(piv) == 27 and free == [27,28,29,30,31]
assert out == [14,15,28,29,30,31]
assert not any(J0[i][j] for i in (15,28,29) for j in range(32))
y = [(a+p*b) % p**2 for a,b in zip(seed,solve([-a for a in c]))]
assert not any(F(y,p**2))
_,regular = frame([[J0[i][j] for j in piv] for i in rows])

def graph(s, h, level):
    a = (-95+20*s,-10+2*s,22+9*s,s,0)
    x = y[:]
    for j,b,c in zip(free,a,h):
        x[j] = (y[j]+p*b+p**2*c) % p**level
    for d in range(1,level):
        q = p**d
        f = F(x,p*q)
        assert all(f[i] % q == 0 for i in rows)
        step = regular([-f[i]//q for i in rows])
        for i,b in zip(piv,step):
            x[i] = (x[i]+q*b) % p**level
    f = F(x,p**level)
    assert all(f[i] == 0 for i in rows)
    return tuple(f[i] for i in out), tuple(x)

def B(x,s):
    return 10+3*x+2*x*x+(2+9*x)*s+8*s*s

def kap(x,s):
    return 1+7*x+5*x*x+(8+6*x)*s+2*s*s

def fourth(x,s,t,v,w,z,d):
    return (5*B(x,s)-t+4*v-3*w+5*z+p*d,t,v,w,z)

def fifth(x,s,v,w,z,b,d):
    return fourth(x,s,-v-5*(3*z+kap(x,s))+p*b,v,w,z,d)

def nodes(weights, cut):
    return [a for a in product(*(range(1+cut//w) for w in weights))
            if sum(a*b for a,b in zip(a,weights)) <= cut]

def quo(vals, q):
    assert all(a % q == 0 for a in vals)
    return tuple(a//q for a in vals)

n3 = nodes((1,2,2,2,2,2),3)
assert len(n3) == 14
for s,h0,h1,v,w,z in n3:
    C = quo(graph(s,(h0,h1,v,w,z),4)[0],p**3)
    ell = -3*h0-3*h1+v+2*w+4*z
    assert C == (5*(B(5,s)+3*ell)%p,0,0,0,0,0)

n4 = nodes((1,2,2,2,2,3),4)
assert len(n4) == 29
for s,t,v,w,z,d in n4:
    C = quo(graph(s,fourth(5,s,t,v,w,z,d),5)[0],p**4)
    assert C[1:] == (25*(9*(t+v)+3*z+kap(5,s))%p,0,0,0,0)

def mixed(s,v,w,a,b,d):
    z = s*s+4+p*a
    f,point = graph(s,fifth(5,s,v,w,z,b,d),8)
    return (quo(f[:1],p**4)+quo(f[1:2],p**5)
            +quo(f[2:3],p**6)+quo(f[3:],p**7)),point

def projected(s,v,w):
    return (4+s+5*s*s+5*v-w)%p

n7 = nodes((1,2,2,3,3,3),7)
assert len(n7) == 94
for s,v,w,a,b,d in n7:
    C,_ = mixed(s,v,w,a,b,d)
    D = 5+6*s+6*s*s+7*s**3+(4+4*s)*v+10*d
    H = (9+s+4*s*s+8*s**3+3*s**4+(5+6*s+8*s*s)*v+(3+2*s)*w
         +(2+9*s)*d+5*b)
    J = 5+9*s+s*s+10*s**3+8*s*v+(6+4*s)*w+4*d+9*b+2*a
    K = (2+s)*D+5*H+(10+6*s)*J+projected(s,v,w)
    assert tuple(c%p for c in C) == (D%p,H%p,J%p,K%p,0,0)

def control(s,v,w,bump=0):
    params = [0,0,0]  # a, b, d
    for r in range(4):
        for row,j,pivot,depth in ((0,2,10,4),(1,1,5,3),(2,0,2,2)):
            if r >= depth:
                continue
            scale = p**r
            g = mixed(s,v,w,*params)[0][row]
            delta = -quo((g,),scale)[0]*pow(pivot,-1,p)%p
            params[j] += scale*(delta+(bump if row == 2 and r == 1 else 0))
    C,x8 = mixed(s,v,w,*params)
    assert C == (0,0,p*(2*bump%p),projected(s,v,w),0,0)
    q = p**7
    expected = {28:2*bump%p,29:projected(s,v,w)}
    assert quo(F(x8,p*q),q) == tuple(expected.get(i,0) for i in range(33))
    x7 = tuple(a%q for a in x8)
    cols,c = digit(x7,7)
    assert all(col[28] == col[29] == 0 for col in cols)
    assert (c[28],c[29]) == (expected[28],expected[29])
    piv,solve = frame(list(zip(*cols)))
    step = solve([-a for a in c])
    assert len(piv) == 27 and (step is not None) == (not any(expected.values()))
    if step is not None:
        child = tuple(a+q*b for a,b in zip(x7,step))
        assert not any(F(child,p**8))
    return x8

yes = control(0,0,4)
bad29 = control(0,0,5)
bad28 = control(0,0,4,1)
assert len({tuple(a%p**2 for a in x) for x in (yes,bad29,bad28)}) == 1
assert yes != bad28 and tuple(a%p**4 for a in yes) == tuple(a%p**4 for a in bad28)
print("eighth root",yes)
print("seventh only, row29=10",bad29)
print("seventh only, row28=2",bad28)
parents = {tuple(a%p**2 for a in control(s,0,projected(s,0,0)))
           for s in range(p)}
assert len(parents) == p

prior = (5892953,1,813333,15085769,2098570,1203383,2550680,4923732,
         8606141,7582121,8570020,13423969,16212952,4773047,15277020,5867290,
         4685167,7147268,6849624,11429439,6399678,12539195,158345,4971164,
         7281257,10568351,19404846,39620,19077603,245,0,12463)
assert tuple(a%p**2 for a in prior) == tuple(a%p**2 for a in yes)
cols,c = digit(prior,7)
assert c[29] == 4 and all(col[29] == 0 for col in cols)
print("previous seventh root, raw row29",c[29])
print("nodes",len(n3),len(n4),len(n7))
print("counts",len(parents),p**16,p**12,p**17,p**18)
