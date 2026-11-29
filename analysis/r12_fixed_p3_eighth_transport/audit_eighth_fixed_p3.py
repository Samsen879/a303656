import sys
from pathlib import Path
from collections import Counter
import replay as r
import sixth121 as s
import seventh_rankzero as seven
import eighth_one_parent as eight


def toys():
    for p in (3, 5):
        def count(f, e):
            q = p**e
            return sum(f(x) % q == 0 for x in range(0, q, p**3))

        pairs = [[(count(f, 7), count(f, 8)) for f in fs] for fs in (
            (lambda x: p**4*x, lambda x: p**4*x+p*x*x),
            (lambda x: x*x, lambda x: p**3*x))]
        assert pairs == [[(p**4,p**4),(p**4,2*p**4)],
                         [(p**3,p**4),(p**3,p**3)]]
        cubic = []
        for e in (7,8):
            q = p**e
            n = 0
            for y in range(0,q,p**3):
                base = (-y*y//p**2) % (q//p**2)
                for x in range(base,q,q//p**2):
                    assert x % p**3 == 0 and (p**2*x+y*y) % q == 0
                    n += x*y % q == 0
            cubic.append(n)
        assert cubic == [p**6,p**6]
        print("toys",p,pairs,cubic)


def native(path):
    p = 11
    p2,p3,p6,p8 = (p**i for i in (2,3,6,8))
    F,X,rows,cols = eight.raw_native(path)
    g,jet,free = eight.graph8(F,X,rows,cols)
    w = seven.W6
    P = eight.mod(w,p3)
    assert eight.mod(w,p2)==X and not any(F(w,p6))
    t0 = tuple(((w[j]-X[j])//p2)%p for j in free)

    def gate(y):
        t = r.add(t0,y,p)
        a,x = g(t)
        assert a==jet(t) and eight.mod(x,p3)==P
        return r.divide(a,p2)

    C = s.poly2(gate,7,p2)
    old = {a:eight.mod(v,p) for a,v in C.items() if any(eight.mod(v,p))}
    tr = r.constant_translation(old,7,8)
    assert tr.pivots==[0,1,3] and len(tr.right)==4
    D = tr.right
    q2 = {a:r.divide(v,p) for a,v in s.restrict(C,(0,)*7,D).items()
          if sum(a)==2}
    roots = list(r.axis_roots(old,8,7,tr.pivots))
    hist, live = Counter(), []
    witness = None

    for t in roots:
        J = s.derivative(old,t)
        left = r.Frame(J,8).right
        rank = 8-len(left)
        c = {a:r.divide(v,p)
             for a,v in s.restrict(C,t,D,False).items()}
        c.update(q2)
        E = {a:r.matvec(left,v) for a,v in c.items()}
        obstruction = any(
            v and all(not w[i] for a,w in E.items() if sum(a))
            for i,v in enumerate(E[(0,)*4]))
        if obstruction:
            hist[rank,False] += 1
            continue
        assert all(not any(v) for v in E.values())
        hist[rank,True] += 1
        live.append(t)
        rhs = r.divide(eight.mod(s.peval(C,t),p2),p)
        delta = r.Frame(list(zip(*J)),7).solve(r.negative(rhs))
        assert delta is not None
        z,x = g(r.add(t0,r.add(t,delta,p),p))
        assert not any(z) and not any(F(x,p8)) and eight.mod(x,p3)==P
        if witness is None:
            witness = r.digest(x)

    assert hist=={(0,False):1,(1,False):118,(1,True):2}
    N6,N7 = p**21,len(roots)*p**25
    N8 = sum(n*p**(32-rank) for (rank,ok),n in hist.items() if ok)
    assert (N7,N8)==(p**27,2*p**31)
    assert r.digest(sorted(C.items())) == "3e653e1d8aeeb1810ddc973d7ffa31c79f0013cdd7a0de695f781286007929a7"
    assert witness == "f6759c6b07db9597eb91b8eb293970d9054394d3cb92a418218ce582d9d2d266"
    print("parent",P)
    print("counts",N6,N7,N8,"live",live)
    print("coefficient SHA256",r.digest(sorted(C.items())))
    print("witness SHA256",witness)


if __name__=="__main__":
    toys()
    native(Path(sys.argv[1]))
