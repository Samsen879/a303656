from fractions import Fraction as F
from math import gcd, isqrt
from pathlib import Path

def check(phase, rows, M, mm, h, X, H, root, angles,
          z0, z1, qL, qR, slopes, guard):
    p = 29
    m = mm[0]
    v = [b-a for a,b in zip(m,mm[1])]
    C = 2*angles[0]%M
    ep = angles[0]
    while any(gcd(a,e)**20 >= X
              for (a,*_),e in zip(rows(0)[1],(ep,C-ep))):
        ep += M
    ell = (ep,C-ep)
    for i,(a,*_) in enumerate(rows(0)[1]):
        for Z in (z0-H,z1-H,z0,z1):
            for Y in (Z,Z+H):
                _,hi,gl = slopes(a,isqrt(qL-a*a),Y)
                lo,_,gr = slopes(a,isqrt(qR-a*a),Y)
                assert abs(ell[i])-h*(hi+gl)>guard
                assert h*(lo-gr)-abs(ell[i])>guard

    T = root(X**4,5)
    J = p*(int(F(C*(m[1]+v[1]*T),p*m[1]))+2)
    left = (J-F(1,2)-C)*m[1]/(C*v[1])
    rc = (-(m[0]-12*m[1])*pow(v[0]-12*v[1],-1,p*p))%(p*p)
    r = -((-left)//1)
    r += (rc-r)%(p*p)
    def qr(r):
        return tuple(a+r*b for a,b in zip(m,v))
    while gcd(*qr(r))!=p:
        r += p*p
    q = qr(r)
    assert T<=r<2*T<=X and round(F(C*q[1],m[1]))==J

    xi = [F(a*b,c) for a,b,c in zip(ell,q,m)]
    W = min(q)//root(X,2)
    n0 = round(xi[0])+min(q)//10
    for n in (n0,n0+W):
        assert all(100*W<abs(t-y)<F(b,2)
                   for t,y,b in zip((n,J-n),xi,q))

    lam = []
    for i in range(2):
        x = m[i]//3+(1-m[i]//3)%M
        while gcd(x,M*m[i]*q[i]*v[i])>1:
            x += M
        z = (x-1)//M
        a = pow(M,-1,q[i])
        assert F(a*x-a-z,q[i]).denominator==1 and z*W<q[i]
        lam.append(F(a,q[i]))

    u,w = [a//p for a in q]
    Q = u*w
    a = pow(p*M,-1,Q)
    A,B,D = a*(w-u),a*u,-4*h*a*(w+u)
    invA = pow(A,-1,Q)
    t = round(Q*(sum(lam)%1))
    while gcd(t,Q)>1:
        t += 1
    z = t*invA%Q
    lhs = F((A*n0+B*J)*z+D*pow(z,-1,Q),Q)
    rhs = F((n0+B*J*invA)*t+D*A*pow(t,-1,Q),Q)
    assert (lhs-rhs).denominator==1

    def nu(l,i):
        a,b = (pow(M//l**2*row[i],-1,l*l) for row in (mm[1],m))
        assert (a-b)%l==0
        return ((a-b)%l**2)//l
    assert sum(F(2*(nu(l,0)-nu(l,1)),l) for l in (7,11))%1==F(53,77)
    print(phase,"literal tails, carriers, BJ and 53/77 passed")

p = Path(__file__).with_name("q-reciprocity-prefix.py").resolve()
src = p.read_text().replace("gcd(g*t,77)==1","gcd(g*t,77*29)==1")
key = "    print(phase,'nonzero mod-77"
assert src.count(key)==1
hook = "    check(phase,rows,M,mm,h,X,H,root,angles,z0,z1,qL,qR,slopes,guard)\n"
exec(compile(src.replace(key,hook+key),str(p),"exec"),
     dict(__name__="__main__",__file__=str(p),check=check))
