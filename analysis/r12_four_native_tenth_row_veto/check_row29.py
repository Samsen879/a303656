from pathlib import Path
import sys
import replay as r
import sixth121 as s
import eighth_one_parent as eight
import q1_eighth_family as fam

p, mod = 11, eight.mod
q = p**10
F, parent, rows, cols = fam.setup(Path(sys.argv[1]))
free = [j for j in range(32) if j not in cols]
out = tuple(j for j in range(33) if j not in rows)
assert out == (14,15,26,27,28,29,30,31)
cases = (
    ((1,(10,4,5),(7,8,2,0,0),(4,2,4,5)),
     (9,(6,3,0),(10,8,2,0,0),(7,9,7,6))),
    ((10,(0,5,1),(7,2,2,0,0),(2,1,0,8)),
     (7,(0,0,5),(1,2,2,0,0),(9,10,0,3))),
)

for alpha in (0,1):
    X = parent(alpha)
    _, H, plane, B, L, Q = eight.packet(F,X,rows,cols)
    old, inverse, *_ = fam.extract(B,L,Q)
    J = s.central_jet(F,X,p)
    reg = r.Frame([[J[i][j] for j in cols] for i in rows],25)
    assert reg.rank == 25
    assert r.Frame([r.divide(h,p) for h in H[:6]] +
                   [r.divide(H[6],p*p)],7).rank == 7

    def raw(w, eta):
        x = list(X)
        for j,v in zip(free,r.shift(plane(w),H,eta)):
            x[j] = (X[j]+p*p*v)%q
        for e in range(2,10):
            m = p**e
            f = F(x,p*m)
            delta = reg.solve(r.negative(r.divide(tuple(f[i] for i in rows),m)))
            for j,v in zip(cols,delta):
                x[j] = (x[j]+m*v)%q
        f = F(x,q)
        assert all(f[i] == 0 for i in rows)
        return f,tuple(x)

    def point(z):
        return inverse(1,2,0,0,(0,0,0,0,z))

    w, _, a = point(0)
    head = a[:2]
    assert (w,head) == (((1,2),(7,7)),((2,2),(9,6)))[alpha]
    square = ((1,6,1,1,9,1),(5,5,5,2,5,1))[alpha]
    nodes = [u for u in r.indices(7,3)
             if sum(u)<3 or not (u[0] or u[1] or u[6])]
    assert len(nodes) == 56
    for u in nodes:
        eta = (head[0]+p*u[0],head[1]+p*u[1],*u[2:])
        f,_ = raw(w,eta)
        ell = r.dot(square,(1,*eta[2:]))%p
        assert f[27]%p**9 == p**8*((3+6*ell**2)%p)
        assert f[29] == p**9*((6+8*ell**2)%p)
        assert (f[29]-55*f[27])%q == 2*p**9
    wb, _, ab = point((-2*alpha)%p)
    f,_ = raw(wb,ab)
    assert (f[27]//p**8%p, f[29]//p**9) == (10,8)

    for z,digit,const,slope in cases[alpha]:
        wz, normalized, e = point(z)
        assert wz == w and e[:2] == head and not any(old(w,normalized))

        def value(d):
            f,x = raw(w,r.add(e,d,p))
            return r.divide(tuple(f[i] for i in out),p**8),x

        D = s.poly2(lambda d:value(d)[0],7,p*p)
        zero = (0,)*7
        assert all(v%p == 0 for k,c in D.items() if sum(k)==2 for v in c)
        M = [mod(v,p) for v in zip(*s.derivative(D,zero))]
        frame = r.Frame(M,7)
        assert frame.pivots == [0,1,2]
        assert frame.left == tuple(list(r.unit(8,j)) for j in range(3,8))
        d0 = frame.solve(r.negative(D[zero]))
        assert d0 == digit+(0,)*4

        def carry(u):
            d = r.shift(d0,frame.right,u)
            return r.divide(mod(s.peval(D,d),p*p),p)[3:]

        want = {(0,)*4: const}
        want.update({r.unit(4,j):(v,0,0,0,0)
                     for j,v in enumerate(slope) if v})
        assert {k:v for k,v in s.poly2(carry,4,p).items() if any(v)} == want
        x9 = mod(value(d0)[1],p**9)
        assert not any(F(x9,p**9))
        for v in [(0,)*32] + [r.unit(32,j) for j in range(32)]:
            assert F(r.add(x9,v,p**9),q)[28:30] == (const[1]*p**9,2*p**9)
        print(alpha,z,r.digest(x9),p**31,0)
