from collections import Counter
from fractions import Fraction as F
from math import gcd
from pathlib import Path

def graph_check(phase, M, mm, h, X, root, angles):
    l = 29
    m = mm[0]
    v = [b-a for a,b in zip(m, mm[1])]
    det = v[1]*m[0]-v[0]*m[1]
    assert gcd(l,M*h*v[0]*v[1])==1 and det%l==0 and det%l**2
    C = 2*angles[0]%M
    assert 0<C<M and gcd(C,77)==1

    def nu(p,i):
        a,b = (pow(M//p**2*row[i],-1,p**2) for row in (mm[1],m))
        assert (a-b)%p==0
        return ((a-b)%p**2)//p

    assert sum(F(2*(nu(p,0)-nu(p,1)),p) for p in (7,11))%1==F(53,77)
    T = root(X**4,5)
    J = l*(int(F(C*(m[1]+v[1]*T),l*m[1]))+2)
    left = (J-F(1,2)-C)*m[1]/(C*v[1])
    out = []
    for lam in (12,-12,1):
        r0 = (-(m[0]-lam*m[1])*pow(v[0]-lam*v[1],-1,l*l))%(l*l)
        r = -((-left)//1)
        r += (r0-r)%(l*l)
        Q = [a+r*b for a,b in zip(m,v)]
        assert T<=r<2*T<=X and round(F(C*Q[1],m[1]))==J
        assert all(q%l==0 and q%l**2 for q in Q)
        a,b = [pow(M*(q//l),-1,l) for q in Q]
        assert gcd(Q[0],Q[1])==29
        u,vcut = Q[0]//29,Q[1]//29
        qq=u*vcut
        mm29=pow(29*M,-1,qq)
        A=mm29*(vcut-u)%qq
        B=mm29*u%qq
        H=-4*h*mm29*(vcut+u)%qq
        assert gcd(A,qq)==1 and gcd(H,qq)==gcd(h,qq)
        for n in (0,1,J//2,J,J+2027):
            for z in (1,2,3,5,43):
                if gcd(z,qq)!=1: continue
                qi=(A*n*z+B*J*z+H*pow(z,-1,qq))%qq
                p1=pow(29*M,-1,u)*(n*z-4*h*pow(z,-1,u))
                p2=pow(29*M,-1,vcut)*((J-n)*z-4*h*pow(z,-1,vcut))
                assert (qi*pow(vcut,-1,u)-p1)%u==0
                assert (qi*pow(u,-1,vcut)-p2)%vcut==0
                ft=A*z%qq
                assert (B*J*pow(A,-1,qq)*ft+H*A*pow(ft,-1,qq)-qi+A*n*z)%qq==0

        def ex(A,n):
            return Counter(A*(n*x-4*h*pow(x,-1,l))%l for x in range(1,l))

        if lam!=1:
            assert all(ex(a,n)==ex(b,J-n) for n in range(l))
        H = Counter((u-w)%l for n in range(l)
                    for u in ex(a,n).elements()
                    for w in ex(b,J-n).elements())
        H[0] -= l*(l-1) if lam!=1 else -l
        assert len({H[k] for k in range(l)})==1
        out.append(r0)
    print(phase, out, "square, square, negative; gcd=29, exact CRT and Fourier phases")

p = Path(__file__).with_name("q-reciprocity-prefix.py").resolve()
src = p.read_text()
marker = "    print(phase,'nonzero mod-77"
assert src.count(marker)==1
hook = "    graph_check(phase,M,mm,h,X,root,angles)\n"
exec(compile(src.replace(marker,hook+marker),str(p),"exec"),
     {"__name__":"__main__","__file__":str(p),"graph_check":graph_check})
