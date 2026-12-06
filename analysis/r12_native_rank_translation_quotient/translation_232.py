from itertools import product
from pathlib import Path
import sys
import replay as r
import sixth121 as s
import ninth_nonmerge_branch as b

p = b.p
F, X, g, H, t, C, M = b.compile_branch(Path(sys.argv[1]))
assert max(map(sum, C)) == 3 and max(map(sum, M)) <= 2

def carry(a):
    return b.mod(s.peval(C, a), p)

def columns(a):
    flat = b.mod(s.peval(M, a), p)
    return [flat[j:j+8] for j in range(0, 56, 8)]

def section(u, D, z0, v=0, z2=0, z3=0):
    z4 = (D-6-9*u-v-8*z0-10*z2-7*z3)*pow(5, -1, p)%p
    return u,v,z0,z2,z3,z4

for a in r.indices(6, 2):
    u, _, z0, *_ = a
    D, E = b.forms(a)
    assert E == 3*D%p
    rows = ((10*u,2*z0,5*u,5*u,u,9*u,8*u),
            (0,2*u,0,0,0,0,0),
            (D,3*D,0,0,0,0,0))+((0,)*7,)*5
    assert columns(a) == [b.mod(col,p) for col in zip(*rows)]

for a in r.indices(6, 3):
    D, _ = b.forms(a)
    c = carry(a)
    assert c[3] == 2*(D*D-a[0]**3-2)%p and c[4:] == (0,)*4

for u,z0,v,z2,z3 in r.indices(5, 3):
    a = section(u,0,z0,v,z2,z3)
    assert carry(a)[2] == (1-u*u*z0+6*u**3)*pow(2,-1,p)%p

def measure(a):
    J = r.Frame(list(zip(*columns(a))),7)
    return J, not any(r.matvec(J.left,carry(a)))

live3 = sum(measure(section(u,D,0))[1]
            for u,D in product(range(1,p),repeat=2))
live2 = sum(measure(section(u,0,z0))[1]
            for u,z0 in product(range(1,p),range(p)))
assert (live3,live2) == (10,1)
assert live3*p**4*p**31+live2*p**3*p**32 == p**36

good = section(4,0,0,2,1,3)
same = section(4,0,0,3,1,3)
bad  = section(4,0,1,2,1,3)
assert carry(good) != carry(same)
assert [carry(a)[2] for a in (good,same,bad)] == [0,0,3]

for a,live in ((good,True),(same,True),(bad,False)):
    J,ok = measure(a)
    assert J.rank == 2 and ok == live
    residual,x0 = g(t(a))
    assert r.divide(residual,b.p4) == carry(a)
    for j,h in enumerate(H):
        value,_ = g(r.add(t(a),h,p))
        col = r.divide(b.mod(r.add(value,residual,-1),b.p5),b.p4)
        assert col == columns(a)[j]
    if live:
        digit = J.solve(r.negative(carry(a)))
        value,x9 = g(r.shift(t(a),H,digit,p))
        assert not any(value) and not any(F(x9,b.p9))
        print("positive",a,r.digest(x9))
    else:
        x8 = b.mod(x0,b.p8)
        assert not any(F(x8,b.p8))
        f = F(x8,b.p9)
        assert f[14] == 2*b.p8
        assert all(F(r.add(x8,r.unit(32,j),b.p8),b.p9)[14] == f[14]
                   for j in range(32))
        print("negative",a,r.digest(x8))

print("representatives",100,110,"live",live3,live2,"N9",p**36)
