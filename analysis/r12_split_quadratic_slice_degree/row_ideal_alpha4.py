from pathlib import Path
import sys
import replay as r
import sixth121 as s
import eighth_one_parent as eight
import q1_eighth_family as fam

p, mod = 11, eight.mod
q = p**10
F, parent, R, I = fam.setup(Path(sys.argv[1]))
X = parent(4)
_, H, plane, B, L, Q = eight.packet(F, X, R, I)
old, inverse, *_ = fam.extract(B, L, Q)
w, e, a = inverse(1,0,0,0,(0,)*5)
assert w == (3,0) and a == (4,10,0,0,0,5,5) and not any(old(w,e))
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

p, q = 11, 11**10
assert (w,a) == ((3,0),(4,10,0,0,0,5,5))
nodes = [y for y in r.indices(7,3)
         if sum(y)<3 or not (y[0] or y[1] or y[6])]
assert len(nodes) == 56
for y in nodes:
    f,_ = graph((4+p*y[0],10+p*y[1],*y[2:]))
    ell = 4+r.dot((2,6,5,4,1),y[2:])
    assert f[27]%p**9 == p**8*((5+6*ell**2)%p)
    assert (f[29]-55*f[27])%q == p**9

wb, eb, b = inverse(1,0,0,0,(0,1,0,0,1))
assert wb == w and not any(old(w,eb))
f,x = graph(b)
assert not any(F(x,p**8))
assert f[27]%p**9 == f[28] == 0 and f[29] == p**9
d = (3,1,8,0,0,0,0)
x9 = eight.mod(graph(r.add(b,d,p))[1],p**9)
assert not any(F(x9,p**9))
assert F(x9,q)[29] == p**9
def value(d):
    f,x=graph(r.add(b,d,p))
    return r.divide(tuple(f[i] for i in out),p**8),x
D=s.poly2(lambda d:value(d)[0],7,p*p)
zero=(0,)*7
assert all(v%p==0 for k,c in D.items() if sum(k)==2 for v in c)
M=[mod(row,p) for row in zip(*s.derivative(D,zero))]
frame=r.Frame(M,7)
assert frame.pivots==[0,1,2] and frame.solve(r.negative(D[zero]))==d
assert r.digest(x9)=="f094735daede44b97f2c74b7e5c6e1f705958c2073ff528f80f3fddaae1d0bc6"
print(r.digest(x9),p**31,0)
