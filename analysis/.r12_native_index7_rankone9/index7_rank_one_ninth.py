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
    return cols,[a//q for a in f]

cols,c = digit(seed,1)
J0 = list(zip(*cols))
piv,solve = frame(J0)
rows,_ = frame(cols)
free = [j for j in range(32) if j not in piv]
out = [i for i in range(33) if i not in rows]
assert len(piv) == 27 and free == [27,28,29,30,31]
assert out == [14,15,28,29,30,31]
assert not any(J0[i][j] for i in (15,28,29,30) for j in range(32))
y = [(a+p*b) % p**2 for a,b in zip(seed,solve([-a for a in c]))]
assert not any(F(y,p**2))
_,regular = frame([[J0[i][j] for j in piv] for i in rows])

def graph(s,h,level):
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
    return tuple(f[i] for i in out),tuple(x)

def B(s):
    return 75+47*s+8*s*s

def kap(s):
    return 161+38*s+2*s*s

def fourth(s,t,v,w,z,d):
    return (5*B(s)-t+4*v-3*w+5*z+p*d,t,v,w,z)

def fifth(s,v,w,z,b,d):
    return fourth(s,-v-5*(3*z+kap(s))+p*b,v,w,z,d)

def nodes(weights,cut):
    return [a for a in product(*(range(1+cut//w) for w in weights))
            if sum(a*b for a,b in zip(a,weights)) <= cut]

def quo(vals,q):
    assert all(a % q == 0 for a in vals)
    return tuple(a//q for a in vals)

n3 = nodes((1,2,2,2,2,2),3)
assert len(n3) == 14
for s,h0,h1,v,w,z in n3:
    C = quo(graph(s,(h0,h1,v,w,z),4)[0],p**3)
    ell = -3*h0-3*h1+v+2*w+4*z
    assert C == (5*(B(s)+3*ell)%p,0,0,0,0,0)

n4 = nodes((1,2,2,2,2,3),4)
assert len(n4) == 29
for s,t,v,w,z,d in n4:
    C = quo(graph(s,fourth(s,t,v,w,z,d),5)[0],p**4)
    assert C[1:] == (25*(9*(t+v)+3*z+kap(s))%p,0,0,0,0)

n7 = nodes((1,2,2,3,3,3),7)
assert len(n7) == 94
for s,v,w,a,b,d in n7:
    z = s*s+4+p*a
    f,_ = graph(s,fifth(s,v,w,z,b,d),8)
    C = quo(f[:1],p**4)+quo(f[1:2],p**5)+quo(f[2:3],p**6)+quo(f[3:],p**7)
    D = 5+6*s+6*s*s+7*s**3+(4+4*s)*v+10*d
    H = (9+s+4*s*s+8*s**3+3*s**4+(5+6*s+8*s*s)*v+(3+2*s)*w
         +(2+9*s)*d+5*b)
    J = 5+9*s+s*s+10*s**3+8*s*v+(6+4*s)*w+4*d+9*b+2*a
    K = (2+s)*D+5*H+(10+6*s)*J+4+s+5*s*s+5*v-w
    assert tuple(t%p for t in C) == (D%p,H%p,J%p,K%p,0,0)

def mix9(s,v,c,a,b,d):
    w = 4+s+5*s*s+5*v+p*c
    z = s*s+4+p*a
    f,x = graph(s,fifth(s,v,w,z,b,d),9)
    E = (f[3]-p**3*(2+s)*f[0]-5*p**2*f[1]-p*(10+6*s)*f[2]) % p**9
    return (quo(f[:1],p**4)+quo(f[1:2],p**5)+quo(f[2:3],p**6)
            +quo((E,)+f[4:],p**8)),x

def low(s,v):
    return (-4*s*s-s*v-5*s-1,
            -4*s**3-2*s*s-s*v-5*s+v-4,
            5+6*s+6*s*s+7*s**3+(4+4*s)*v)

def new_c(s,v):
    return -3*s**3-5*s*v+s-4*v+2

n8 = nodes((1,2,3),8)
assert len(n8) == 41
for s,v,c in n8:
    C,_ = mix9(s,v,c,*low(s,v))
    assert tuple(t%p for t in C[:3]) == (0,0,0)
    assert C[3:] == ((new_c(s,v)-c)%p,(s+4)%p,0)

def control(s,v,bump=0):
    c = (new_c(s,v)+bump)%p
    normal = [0,0,0]  # a, b, d
    for r in range(5):
        for row,j,pivot,depth in ((0,2,10,5),(1,1,5,4),(2,0,2,3)):
            if r >= depth:
                continue
            scale = p**r
            g = mix9(s,v,c,*normal)[0][row]
            delta = -quo((g,),scale)[0]*pow(pivot,-1,p)%p
            normal[j] += scale*delta
    C,x9 = mix9(s,v,c,*normal)
    assert C == (0,0,0,-bump%p,(s+4)%p,0)
    q = p**8
    expected = {29:-bump%p,30:(s+4)%p}
    assert quo(F(x9,p*q),q) == tuple(expected.get(i,0) for i in range(33))
    x8 = tuple(t%q for t in x9)
    cols,carry = digit(x8,8)
    assert all(col[29] == col[30] == 0 for col in cols)
    assert (carry[29],carry[30]) == (expected[29],expected[30])
    piv,solve = frame(list(zip(*cols)))
    step = solve([-a for a in carry])
    assert len(piv) == 27 and (step is not None) == (not any(expected.values()))
    if step is not None:
        assert not any(F(tuple(a+q*b for a,b in zip(x8,step)),p**9))
    return x9

live = control(7,0)
dead = control(7,0,1)
assert live != dead and tuple(t%p**3 for t in live) == tuple(t%p**3 for t in dead)
print("matched ninth root",live)
print("matched eighth root only, row29=10",dead)
parents = {tuple(t%p**2 for t in control(s,0)) for s in range(p)}
assert len(parents) == p

prior = (104081670,1,82420331,126586906,50922554,172374702,58394237,172696282,
         186885847,48398688,63425975,84616013,141916706,43220434,73777132,39971503,
         123504384,65842190,43973755,129459736,35776300,97645513,128687207,
         135129654,4668504,150507271,13018466,3458838,214283394,245,484,43076)
cols,c = digit(prior,8)
assert c[30] == 4 and all(col[30] == 0 for col in cols)
print("previous eighth root, raw row30",c[30])
print("nodes",len(n3),len(n4),len(n7),len(n8))
print("counts",len(parents),p**17,1,p**13,p**18)
