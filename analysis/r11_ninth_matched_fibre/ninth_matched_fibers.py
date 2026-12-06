import sys
from pathlib import Path

import replay as r
import sixth121 as s
import eighth_one_parent as eight
import q1_eighth_family as fam

p = 11
p2, p3, p4, p5, p6, p7, p8, p9 = (p**j for j in range(2, 10))
mod = eight.mod


def graph9(F, X, rows, cols):
    f = r.divide(F(X, p9), p2)

    def odd(u, d):
        a, b = (F(r.add(X,u,sign*d*p2),p9) for sign in (1,-1))
        w = ((x-y)*pow(2*d,-1,p9) for x,y in zip(a,b))
        return r.divide(mod(w,p9),p2)

    jac = []
    for j in range(len(X)):
        a, b = (odd(r.unit(len(X),j),d) for d in (1,2))
        jac.append(mod(((4*x-y)*pow(3,-1,p7) for x,y in zip(a,b)),p7))
    S = s.UnitSchur(list(zip(*jac)),p,p7,rows,cols)
    assert all(v%p2==0 for col in S.S for v in col)
    assert not any(v%p2 for v in S.project(f,p7))

    def g(t):
        y = S.graph(f,t)
        for _ in range(3):
            h = r.divide(F(r.add(X,y,p2),p9),p2)
            d = s.mv(S.inv,[h[i] for i in rows])
            for j,z in zip(cols,d):
                y[j] = (y[j]-z)%p7
        x = r.add(X,y,p2)
        h = F(x,p9)
        assert all(h[i]==0 for i in rows)
        return r.divide(S.project(h,p9),p4),mod(x,p9)

    return g


def fiber(F, X, rows, cols, args):
    prev,H,plane,B,L,Q = eight.packet(F,X,rows,cols)
    K,inverse,*_ = fam.extract(B,L,Q)
    g = graph9(F,X,rows,cols)
    w,e,raw = inverse(*args)
    assert not any(K(w,e))
    t = r.shift(plane(w),H,raw)
    f,_ = g(t)
    assert mod(f,p4)==prev(t)[0]==(0,)*8
    c = r.divide(f,p4)

    columns = []
    for h in H:
        u,_ = g(r.add(t,h,p))
        columns.append(r.divide(mod(r.add(u,f,-1),p5),p4))
    slope, dq = s.peval(L,w), s.derivative(Q,raw)
    assert all(columns[j]==mod(r.add(slope[8*j:8*j+8],dq[j]),p)
               for j in range(7))
    J = r.Frame(list(zip(*columns)),7)

    def witness(tau):
        un,x9 = g(r.shift(t,H,tau,p))
        assert r.divide(un,p4)==mod(r.add(c,r.lin(columns,tau,8)),p)
        x8 = mod(x9,p8)
        assert not any(F(x8,p8))
        return un,x8,x9

    for tau in ((1,2,3,4,5,6,7),(10,0,1,0,0,3,6)):
        witness(tau)
    return c,J,witness


def main(path):
    F,X,rows,cols = fam.setup(path)
    data = {}
    for a in (0,1):
        for branch in (0,1):
            args = (1,2,branch,0,(0,)*5)
            c,J,here = fiber(F,X(a),rows,cols,args)
            y = J.solve(r.negative(c))
            h = r.matvec(J.left,c)
            assert J.rank==3
            assert (y is not None)==((a,branch)==(1,1))
            assert h[0]==c[3] and not any(h[1:])
            data[a,branch] = here,y
            print(a,branch,"rank",J.rank,"carry",c,"left",h,"next",y)

    tau = data[1,1][1]
    assert tau==(10,3,0,0,0,0,0)
    for a in (0,1):
        c,x8,x9 = data[a,1][0](tau)
        print("shared digit",a,"x8 SHA256",r.digest(x8))
        if a:
            assert not any(c) and not any(F(x9,p9))
            print("x9",x9,"SHA256",r.digest(x9))
        else:
            f = F(x8,p9)
            J = r.Frame(s.central_jet(F,x8,p),32)
            d = r.divide(f,p8)
            assert J.rank==25 and J.solve(r.negative(d)) is None
            assert d[27]==7
            assert all(F(r.add(x8,r.unit(32,j),p8),p9)[27]==f[27]
                       for j in range(32))
            print("dead x8",x8,"constant obstructing row",27,d[27])
    print("compatible fixed fiber count",p**31)


if __name__=="__main__":
    main(Path(sys.argv[1]))
