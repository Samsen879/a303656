from pathlib import Path
import sys
import replay as r
import sixth121 as s
import eighth_one_parent as eight
import q1_eighth_family as fam

p, mod = 11, eight.mod
q = p**10
F, parent, R, I = fam.setup(Path(sys.argv[1]))
X = parent(7)
_, H, plane, B, L, Q = eight.packet(F, X, R, I)
old, inverse, *_ = fam.extract(B, L, Q)
w, e, a = inverse(1,0,1,0,(0,)*5)
assert w == (1,0) and a == (2,5,0,0,0,8,1) and not any(old(w,e))
free = [j for j in range(32) if j not in I]
out = [j for j in range(33) if j not in R]
assert out == [14,15,26,27,28,29,30,31]
J = s.central_jet(F,X,p)
reg = r.Frame([[J[i][j] for j in I] for i in R],25)
assert reg.rank == 25
assert r.Frame([r.divide(h,p) for h in H[:6]] +
               [r.divide(H[6],p*p)],7).rank == 7

def graph(eta):
    x = list(X)
    for j,v in zip(free,r.shift(plane(w),H,eta)):
        x[j] = (X[j]+p*p*v)%q
    for k in range(2,10):
        m = p**k
        f = F(x,p*m)
        delta = reg.solve(r.negative(r.divide(tuple(f[i] for i in R),m)))
        for j,v in zip(I,delta):
            x[j] = (x[j]+m*v)%q
    f = F(x,q)
    assert all(f[i] == 0 for i in R)
    return f,tuple(x)

def head(y):
    return (2+p*y[0],5+p*y[1],*y[2:])

def combo(f):
    return (f[29]-55*f[27])%q

nodes = [y for y in r.indices(7,3)
         if sum(y)<3 or not(y[0] or y[1] or y[6])]
assert len(nodes) == 56
for y in nodes:
    f,_ = graph(head(y))
    assert f[27]%p**8 == f[29]%p**9 == 0
    assert combo(f) == p**9

def value(d):
    f,x = graph(r.add(a,d,p))
    return r.divide(tuple(f[i] for i in out),p**8),x

D = s.poly2(lambda d:value(d)[0],7,p*p)
zero = (0,)*7
assert all(v%p==0 for k,c in D.items() if sum(k)==2 for v in c)
M = [mod(row,p) for row in zip(*s.derivative(D,zero))]
frame = r.Frame(M,7)
assert frame.pivots == [0,1,2]
assert frame.left == tuple(list(r.unit(8,j)) for j in range(3,8))
d = frame.solve(r.negative(D[zero]))
assert d == (6,6,8,0,0,0,0)
x9 = mod(value(d)[1],p**9)
assert not any(F(x9,p**9)) and F(x9,q)[29] == p**9
assert r.digest(x9) == "d90faa47299e0d589dc3976949ad79e245b903a9541456d394c81ef0307b6bd0"

c0 = graph(head(zero))[0]
c1 = graph(head(r.unit(7,5)))[0]
c2,x2 = graph(r.add(a,(50,17,67,4,0,0,0),p))
assert c0[29] == c1[28] == 0
assert tuple(c2[i]//p**9 for i in out) == (0,0,0,0,4,1,0,0)
assert all(any(f[i]==0 for f in (c0,c1,c2)) for i in range(33))
bad = F(r.add(x2,r.unit(32,8),p*p),q)
assert combo(bad) == 5728218045 and any(bad[i] for i in R)
print(len(nodes), r.digest(x9), p**31, 0)
