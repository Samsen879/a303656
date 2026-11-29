from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import sys

p = 11
root = Path(sys.argv[1]).resolve()
for name,digest in (
    ("ramified.py", "277f20025fb32d7680c535985fa05588c589bcbc7a845840b0ed08a2f75b0d40"),
    ("final_cpp_canonical.json", "9c630bd0d81a8ca9bcf25b1dc37384b2e4f58d2fcdf0056aee3e14ca3ed4c463"),
):
    assert sha256((root/name).read_bytes()).hexdigest() == digest
sys.path.insert(0,str(root))
from ramified import residual, k

assert tuple(k) == (1740,1722,1688,1362)
cat = json.loads((root/"final_cpp_canonical.json").read_bytes())
seed = tuple(t for row in cat[7][0] for t in row[1:])
assert seed == (0,1,4,6,1,5,0,0,5,8,8,9,8,4,0,0,
                3,7,1,10,10,9,0,0,5,2,10,9,6,3,0,0)

def F(x,mod):
    blocks = [[k[i]] + list(x[8*i:8*i+8]) for i in range(4)]
    return tuple(residual(blocks,mod,twist=1)) + ((x[1]-1)%mod,)

def frame(A):
    n,m = len(A[0]),len(A)
    R = [list(row) + [int(i==j) for j in range(m)] for i,row in enumerate(A)]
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
assert out==[14,15,28,29,30,31] and not any(J0[14]+J0[15])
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
    r = (2*Z*Z+(10+10*s+3*s*s+(5+2*s)*U+5*T)*Z
         +(10+9*s)*U*U+(10+7*s)*U*T+(5+5*s)*U*W+3*U*d)
    assert C==(r%p,(Z*Z+9*U*U)%p,0,0,0,0)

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

def ninth_carry(s,W,I,J,R,V):
    f,g = fg(s,W)
    r,z = R+f,V+g
    a = -4*W*W+2*W*s*s-4*W*s-3*W+s**4+2*s**3-5*s*s+5*s+4
    b = 4*W*W-2*W*s*s-3*W*s-2*W+2*s**4+2*s**3+5*s*s+2*s+4
    h = r*(I+a)+z*(J+b)+4*r*r-(s+1)*r*z+(5-4*s)*z*z+s+5
    return (h%p,(7*r*r+8*z*z-1)%p,0,0,0,0)

n9 = nodes((1,2,4,4,4,3),8)
assert len(n9)==80
for q in n9:
    f,_ = graph(q[0],ninth_section(*q),9)
    assert quo(f,p**8)==ninth_carry(*q)

pairs = [(r,z) for r in range(p) for z in range(p) if (7*r*r+8*z*z)%p==1]
assert pairs==[(2,3),(2,8),(4,2),(4,9),(5,5),(5,6),
               (6,5),(6,6),(7,2),(7,9),(9,3),(9,8)]

def control(s,W,I,J,R,V):
    f,x9 = graph(s,ninth_section(s,W,I,J,R,V),9)
    C = ninth_carry(s,W,I,J,R,V)
    assert quo(f,p**8)==C
    assert quo(F(x9,p**9),p**8)==tuple(
        C[out.index(i)] if i in out else 0 for i in range(33))
    q = p**8
    x8 = tuple(t%q for t in x9)
    cols,c = digit(x8,8)
    assert all(col[14]==col[15]==0 for col in cols)
    assert (c[14],c[15])==C[:2]
    piv,solve = frame(list(zip(*cols)))
    step = solve([-t for t in c])
    assert len(piv)==27 and (step is not None)==(not any(C))
    if step is not None:
        assert not any(F(tuple(a+q*b for a,b in zip(x8,step)),p**9))
    return x9,C

yes,c0 = control(0,0,4,0,9,10)
no,c1 = control(0,0,3,0,10,10)
no2,c2 = control(0,0,5,0,9,10)
assert c0==(0,)*6 and c1==(0,2,0,0,0,0) and c2==(2,0,0,0,0,0)
assert len({yes,no,no2})==3
assert len({tuple(a%p**4 for a in x) for x in (yes,no,no2)})==1
print("matched ninth root",yes)
print("matched eighth only, row15=2",no)
print("matched eighth only, row14=2",no2)

parents = set()
for s in range(p):
    f,g = fg(s,0)
    R,V = (2-f)%p,(3-g)%p
    I = -6*ninth_carry(s,0,0,0,R,V)[0]%p
    x,C = control(s,0,I,0,R,V)
    assert not any(C)
    parents.add(tuple(t%p**2 for t in x))
assert len(parents)==p

prior = (210268212,1,12562950,72624976,28652889,50782913,121243232,188329658,
         84988557,164447940,183807137,155450139,139538902,149776620,107226328,114563328,
         40906484,46238232,105792204,24108094,127363092,106487478,20196143,210044604,
         178819932,69441209,198586970,168166,214166871,5227929,0,214348145)
assert tuple(a%p**2 for a in prior)==tuple(a%p**2 for a in yes)
cols,c = digit(prior,8)
assert c[15]==2 and all(col[15]==0 for col in cols)
print("previous eighth root, raw row15",c[15])
print("nodes",len(n5),len(n6),len(n7),len(n8),len(n9))
print("counts",len(parents),p**23,12*p**20,12*p**25,12*p**26)
