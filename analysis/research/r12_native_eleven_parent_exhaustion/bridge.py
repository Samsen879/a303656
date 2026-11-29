from itertools import product
from pathlib import Path
import sys
import replay as r
import sixth121 as s
import seventh_rankzero as old
import q1_eighth_family as fam

p = 11
out = (14,15,26,27,28,29,30,31)
zero = lambda n: (0,)*n
mod = lambda v,q=p: tuple(a%q for a in v)
E = r.unit
mon = ((0,0),(0,1),(0,2),(1,1),(1,2),(2,2))
grid = [a for a in r.indices(11,3) if 2*sum(a[:4])+3*sum(a[4:])<=6]
dirs = [(1,a,b) for a,b in product(range(p),repeat=2)]
dirs += [(0,1,b) for b in range(p)]+[(0,0,1)]
assert len(grid)==98 and len(dirs)==133
F,parent,R,I = fam.setup(Path(sys.argv[1]))
assert I==list(range(25)) and tuple(i for i in range(33) if i not in R)==out
assert len({parent(a) for a in range(p)})==p
bundle = []
for alpha in range(p):
    X = parent(alpha)
    n,P,roots,D,c,free = s.parent_count(F,X,R,I)
    assert X[0]==1 and n==p**25 and free==list(range(25,32))
    assert all(not any(v) for v in s.restrict(P,c,D).values())
    reps,L,_ = old.rankzero_reps(P,roots,D,c)
    e = next(E(7,i) for i in range(7) if r.Frame(L+[E(7,i)],7).rank==7)
    assert all(not any(mod(v)) for v in s.restrict(P,c,L).values())
    for t in [c]+[r.add(c,d) for d in D]:
        assert all(not any(mod(v)) for v in s.derivative(P,t))

    J = s.central_jet(F,X,p)
    U = r.Frame([[J[i][j] for j in I] for i in R],25)
    assert U.rank==25
    def raw(t):
        x = list(X)
        for j,v in zip(free,t):
            x[j] = (X[j]+p*p*v)%p**7
        for k in range(2,7):
            m = p**k
            f = F(x,p*m)
            d = U.solve(r.negative(r.divide(tuple(f[i] for i in R),m)))
            for j,v in zip(I,d):
                x[j] = (x[j]+m*v)%p**7
        f = F(x,p**7)
        assert all(f[i]==0 for i in R)
        return tuple(f[i] for i in out),tuple(x)

    for t in r.indices(7,2):
        assert mod(raw(t)[0],p**6)==tuple(p**4*z for z in mod(s.peval(P,t),p*p))
    H = list(D)+[tuple(p*x for x in l) for l in [e]+L]
    def at(a):
        return r.divide(raw(r.shift(c,H,a))[0],p**6)
    def linear(v):
        Jt = list(zip(*s.derivative(P,r.shift(c,H[:5],v))))
        return r.divide(mod((x for l in L for x in s.mv(Jt,l)),p*p),p)
    b = linear(zero(5))
    Ms = [r.add(linear(E(5,j)),b,-1) for j in range(5)]
    K = r.Frame(list(zip(*Ms)),5)
    v0 = K.solve(r.negative(b))
    assert K.pivots==[0,1,2] and v0 is not None
    assert {v for v,_ in reps}=={mod(r.shift(v0,K.right,w))
                                 for w in product(range(p),repeat=2)}

    def pair(a):
        f = at(a)
        return f[1],f[3]
    def base(d,l,w):
        return tuple(r.shift(v0,[d+(0,0)]+K.right,(l,*w)))+zero(6)
    def Qat(z):
        return pair(base(tuple(z),1,(0,0)))
    Q = [Qat(E(3,i)) if i==j else
         mod(r.add(r.add(Qat(r.add(E(3,i),E(3,j))),Qat(E(3,i)),-1),Qat(E(3,j)),-1))
         for i,j in mon]
    def q(z):
        return mod(r.lin(Q,[z[i]*z[j] for i,j in mon],2))
    for a in grid:
        v = a[:5]
        z = mod(r.add(r.add(v,v0,-1),r.lin(K.right,v[3:],5),-1))
        assert z[3:]==(0,0) and pair(a)==q(z)
    for w in r.indices(2,3):
        assert not any(at(base(zero(3),0,w)))

    survivors = [d for d in dirs if q(d)==(0,0)]
    assert len(survivors)==2 and (1,6,10) in survivors
    proof = []
    for d in survivors:
        mat = mod(r.lin(Ms,d+(0,0),48))
        assert not any(mat[2::8])
        kap = at(base(d,1,(0,0)))[2]
        assert kap and all(at(base(d,l,(w1,w2)))[2]==kap*l**3%p
                           for l,w1,w2 in r.indices(3,3))
        proof.append((d,0,kap))
        if alpha==0 and d==(1,6,10):
            f,x = raw(r.shift(c,H,base(d,1,(0,0))))
            assert r.divide(f,p**6)==(0,0,1,0,0,0,0,0)
            assert not any(F(x,p**6)) and mod(x,p*p)==X
            print("negative",x[25:],r.digest(x))
    if alpha==0:
        f,x = raw(r.shift(c,H,base(zero(3),0,(0,0))))
        assert not any(F(x,p**7)) and mod(x,p*p)==X
        print("positive",x[25:],r.digest(x))
    print(alpha,tuple(zip(*Q)),proof)
    bundle.append((alpha,X,c,v0,K.right,Q,proof))
print(r.digest(bundle))

