import json
import sys
from pathlib import Path

import replay as r
import sixth121 as s
import eighth_one_parent as eight

p, p2, p3, p7, p8 = eight.p, eight.p2, eight.p3, eight.p7, eight.p8
mod = eight.mod


def setup(path):
    F, _, rows, cols = eight.raw_native(path)
    data = json.loads((path/"final_cpp_canonical.json").read_bytes())
    x0 = tuple(v for row in data[76][0] for v in row[1:])
    R, x1 = r.initial_chart(F, x0)
    A = (0,0,1,9,0,3,9)
    B = (1,0,0,3,5,4,2)
    C = (0,1,3,9,8,7,3)

    def parent(alpha):
        beta = (1+3*alpha) % p
        t = r.add(r.add(A,B,alpha),C,beta)
        return mod(r.shift(x1,R.right,t,p),p2)

    return F, parent, rows, cols


def extract(B, L, Q):
    e0, e1 = (r.unit(7,j) for j in (0,1))
    swap = not Q[r.add(e1,e1)][3]

    def original(eta):
        return (eta[1],eta[0])+tuple(eta[2:]) if swap else eta

    def K(w, eta):
        v = s.peval(L,w)
        cols = [v[j:j+8] for j in range(0,56,8)]
        return mod(r.add(r.add(s.peval(B,w),r.lin(cols,original(eta),8)),
                         s.peval(Q,original(eta))),p)

    kappa = Q[original(r.add(e1,e1))][3]
    inv = pow(2*kappa,-1,p)
    d = Q[original(r.add(e0,e1))][3]*inv % p

    def offset(w):
        return (K(w,e1)[3]-K(w,(0,)*7)[3]-kappa)*inv % p

    def affine(fun, w):
        c = fun((0,0))
        a, b = (r.add(fun(u),c,-1) for u in ((1,0),(0,1)))
        return mod((x+w[0]*y+w[1]*z for x,y,z in zip(c,a,b)),p)

    for w in r.indices(2,3):
        assert (offset(w),)==affine(lambda w:(offset(w),),w)
    for u,v,a,b,*z in r.indices(9,3):
        assert K((u,v),(a,b,*z))[3]==kappa*(b+d*a+offset((u,v)))**2 % p

    def sub(w, a, tail=(0,)*5):
        return K(w,(a,-d*a-offset(w))+tuple(tail))[1]

    o = (0,0)
    nu = (sub(o,1)+sub(o,-1)-2*sub(o,0))*pow(2,-1,p) % p

    def tau(w):
        return -(sub(w,1)-sub(w,-1))*pow(2*nu,-1,p) % p

    def disc(w):
        return (tau(w)**2-4*sub(w,0)*pow(nu,-1,p)) % p

    g0,g1,g2 = (disc((u,0)) for u in (0,1,2))
    s2 = (g2-2*g1+g0)*pow(2,-1,p) % p
    gamma = -(g1-g0-s2)*pow(2*s2,-1,p) % p
    scale = next(x for x in range(1,p) if x*x%p==s2)

    def heads(w):
        diff = scale*(w[0]-gamma)
        a = [(tau(w)+sgn*diff)*pow(2,-1,p) % p for sgn in (-1,1)]
        return tuple(x for t in a for x in (t,(-d*t-offset(w))%p))

    for w in r.indices(2,3):
        assert heads(w)==affine(heads,w)
    H = lambda w:affine(heads,w)

    for u,v,a,*z in r.indices(8,3):
        h = H((u,v))
        assert sub((u,v),a,z)==nu*(a-h[0])*(a-h[2]) % p

    branches = []
    for i in (0,1):
        def val(w,z):
            return K(w,H(w)[2*i:2*i+2]+tuple(z))

        def at_zero(w):
            return val(w,(0,)*5)

        origin,_ = r.interpolate(
            lambda w:at_zero((w[0]+gamma,w[1])),2,3)
        assert all(not any(c) for a,c in origin.items() if a[0]==0)
        C = {(a[0]-1,a[1]):c for a,c in origin.items() if a[0]}
        w = (gamma+1,0)
        cross = [mod(r.add(val(w,r.unit(5,j)),at_zero(w),-1),p)
                 for j in range(5)]
        V = next(c for c in cross if any(c))
        j = next(j for j,x in enumerate(V) if x)

        def scalar(c):
            t = c[j]*pow(V[j],-1,p) % p
            assert mod((t*v for v in V),p)==tuple(c)
            return t

        tail = tuple(scalar(c) for c in cross)
        for U,v,*z in r.indices(7,3):
            value = r.add(s.peval(C,(U,v)),r.lin(cross,z,8))
            assert val((U+gamma,v),z)==mod((U*t for t in value),p)
        branches.append(({a:scalar(c) for a,c in C.items()},tail))

    T = [row for C,row in branches]
    assert r.Frame(T,5).rank==2
    for j in range(5):
        e = r.unit(5,j)
        if r.Frame(T+[e],5).rank>len(T):
            T.append(e)
    assert len(T)==5
    M = r.Frame(T,5)

    def inverse(U,V,A,B,Z):
        w = (U+gamma,V)
        a = H(w)[0]+scale*A
        b = B-d*a-offset(w)
        shift = [sum(c*U**i*V**j for (i,j),c in C.items())
                 for C,row in branches]+[0,0,0]
        tail = M.solve(r.add(Z,shift,-1))
        eta = mod((a,b)+tuple(tail),p)
        return w,eta,original(eta)

    return K,inverse,gamma,scale,d,kappa,nu,swap


def main(path):
    F,parent,rows,cols = setup(path)
    packets, gamma_all, swaps = [], [], []
    for alpha in range(p):
        X = parent(alpha)
        exact,H,plane,B,L,Q = eight.packet(F,X,rows,cols)
        K,inverse,gamma,scale,d,kappa,nu,swap = extract(B,L,Q)
        gamma_all.append(gamma)
        if swap:
            swaps.append(alpha)
        hashes = tuple(r.digest(sorted(poly.items())) for poly in (B,L,Q))
        packets.append((alpha,X,gamma,scale,d,kappa,nu,swap,hashes))

        if alpha in (0,1,7):
            for live in (True,False):
                Z = (0,)*5 if live else (1,0,0,0,0)
                w,eta,raw = inverse(1,2,0,0,Z)
                residual,x8 = exact(r.shift(plane(w),H,raw))
                x7 = mod(x8,p7)
                assert not any(F(x7,p7))
                assert r.divide(residual,p3)==K(w,eta)
                J = r.Frame(s.central_jet(F,x7,p),32)
                carry = r.matvec(J.left,r.divide(F(x7,p8),p7))
                assert J.rank==25 and (not any(carry))==live
                if live:
                    assert not any(F(x8,p8))
                print("control",alpha,live,"eta",raw,"left",carry,
                      "witness SHA256",r.digest(x8 if live else x7))

    assert len({X for alpha,X,*rest in packets})==11
    assert gamma_all==[0,1,9,2,2,9,1,0,6,8,6] and swaps==[7]
    collapsed, split = p**2, p**2*(p-1)
    N8 = (collapsed*p**5+split*2*p**4)*p**27
    assert N8==31*p**33
    h = r.digest(packets)
    assert h=="30f30d588f12059f8ea9ee63371260d47e775b915c520cf18201357ba15b6dc5"
    print("gamma",gamma_all,"swap",swaps)
    print("collapsed",collapsed,"split",split,"N8",N8)
    print("packet records SHA256",h)

if __name__=="__main__":
    main(Path(sys.argv[1]))
