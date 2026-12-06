import sys
from pathlib import Path

import replay as r
import sixth121 as s
import eighth_one_parent as eight
import q1_eighth_family as fam
import ninth_matched_fibers as nine

p = 11
p4, p5, p8, p9 = (p**j for j in (4,5,8,9))
mod = eight.mod


def compile_branch(path):
    F,parent,rows,cols = fam.setup(path)
    X = parent(1)
    old,H,plane,B,L,Q = eight.packet(F,X,rows,cols)
    K,inverse,gamma,*_ = fam.extract(B,L,Q)
    assert gamma == 1
    g = nine.graph9(F,X,rows,cols)

    def eta(a):
        u,v,z0,z2,z3,z4 = a
        return inverse(u,v,u,0,(z0,0,z2,z3,z4))[2]

    E = s.poly2(eta,6,p)
    assert all(mod(s.peval(E,a),p)==eta(a) for a in r.indices(6,3))

    def t(a):
        u,v,*_ = a
        return r.shift(plane((u+gamma,v)),H,s.peval(E,a))

    def carry(a):
        return r.divide(g(t(a))[0],p4)

    def derivative(a):
        w = (a[0]+gamma,a[1])
        slope = s.peval(L,w)
        dq = s.derivative(Q,s.peval(E,a))
        return tuple(v for j in range(7)
                     for v in mod(r.add(slope[8*j:8*j+8],dq[j]),p))

    C,m = r.interpolate(carry,6,5)
    assert m == 8 and max(map(sum,C)) == 3
    M = s.poly2(derivative,6,p)
    for a in ((4,0,0,0,0,7),(4,0,1,0,0,1),(10,9,8,7,6,5)):
        t0 = t(a)
        v,_ = g(t0)
        assert not any(old(t0)[0])
        assert mod(s.peval(C,a),p)==r.divide(v,p4)
        for j,h in enumerate(H):
            z,_ = g(r.add(t0,h,p))
            assert r.divide(mod(r.add(z,v,-1),p5),p4)==derivative(a)[8*j:8*j+8]
    return F,X,g,H,t,C,M


def forms(a):
    u,v,z0,z2,z3,z4 = a
    D = (6+9*u+v+8*z0+10*z2+7*z3+5*z4)%p
    E = (7+5*u+3*v+2*z0+8*z2+10*z3+4*z4)%p
    return D,E


def main(path):
    F,X,g,H,t,C,M = compile_branch(path)
    for a in r.indices(6,3):
        u = a[0]
        D,_ = forms(a)
        c = mod(s.peval(C,a),p)
        assert c[3]==2*(D*D-u**3-2)%p and c[4:]==(0,)*4

    for a in r.indices(6,2):
        u,v,z0,*_ = a
        D,E = forms(a)
        rows = ((10*u,2*z0,5*u,5*u,u,9*u,8*u),
                (0,2*u,0,0,0,0,0),(D,E,0,0,0,0,0))+((0,)*7,)*5
        assert mod(s.peval(M,a),p)==mod(
            (rows[i][j] for j in range(7) for i in range(8)),p)

    for u,v,z0,z2,z3 in r.indices(5,4):
        z4 = (-6-9*u-v-8*z0-10*z2-7*z3)*pow(5,-1,p)%p
        a = (u,v,z0,z2,z3,z4)
        D,E = forms(a)
        c = mod(s.peval(C,a),p)
        assert D==0 and (2*u*c[2]-E*c[1])%p==(u-u**3*z0+6*u**4)%p

    for a,live in [((4,0,0,0,0,7),True),((4,0,1,0,0,1),False)]:
        c = mod(s.peval(C,a),p)
        m = mod(s.peval(M,a),p)
        cols = [m[j:j+8] for j in range(0,56,8)]
        R = r.Frame(list(zip(*cols)),7)
        tau = R.solve(r.negative(c))
        assert R.rank==2 and c[3]==forms(a)[0]==0
        assert (tau is not None)==live
        if live:
            proposal = tau
            assert proposal==(4,10,0,0,0,0,0)
        v,x9 = g(r.shift(t(a),H,proposal,p))
        assert r.divide(v,p4)==mod(r.add(c,r.lin(cols,proposal,8)),p)
        x8 = mod(x9,p8)
        assert not any(F(x8,p8))
        if live:
            assert not any(F(x9,p9))
        else:
            f = F(x8,p9)
            assert f[14]==3*p8
            assert all(F(r.add(x8,r.unit(32,j),p8),p9)[14]==f[14]
                       for j in range(32))
        print("control",a,live,r.digest(x9 if live else x8))

    n3,n2 = (p-1)*p**4,p**3
    N9 = n3*p**31+n2*p**32
    assert N9==p**36
    print("parent",X)
    print("coefficient SHA256",*(r.digest(sorted(P.items())) for P in (C,M)))
    print("rank 3 fibers",n3,"rank 2 fibers",n2,"N9",N9)


if __name__=="__main__":
    main(Path(sys.argv[1]))
