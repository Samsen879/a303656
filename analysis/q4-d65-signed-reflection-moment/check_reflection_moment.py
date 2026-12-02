from collections import Counter
from fractions import Fraction as F
from math import gcd
from pathlib import Path

def crt(a,m,b,n):
    return a+m*((b-a)*pow(m,-1,n)%n)

def check(phase,g,rows,M,mm,h,X,root,angles):
    L = 864*65
    m = mm[0]
    v = [b-a for a,b in zip(m,mm[1])]
    R = rows(0)[1]
    _,b,c,_,_ = R[0]
    B0 = crt(b,g*L,-4*h,77**2)
    C0 = crt(c,g*L,-4*pow(B0,-1,77**2),77**2)
    for i,(a,*_) in enumerate(R):
        x = m[i]//3+(1-m[i]//3)%M
        while gcd(x,m[i]*v[i]) > 1:
            x += M
        B = crt(B0,M,x,m[i])
        C = crt(C0,M,-4*pow(x,-1,m[i]),m[i])
        E,z = divmod(4+B*C,a)
        assert z == E%4 == C%4 == 0 and gcd(a,B)==1
        Y = 9*(a*a+B*B)+(C*C+E*E)//4-12
        assert Y%216==phase and Y*(Y+24)%65==0

    def nu(p,i):
        u,w = [pow(M//p**2*A[i],-1,p*p) for A in (mm[1],m)]
        assert (u-w)%p==0 and (-4*h*angles[i]-1)%p**2==0
        return ((u-w)%p**2)//p

    assert sum(F(2*(nu(p,0)-nu(p,1)),p) for p in (7,11))%1==F(53,77)
    p,s = (17,19) if phase==73 else (19,23)
    r0 = crt((p-m[0])*pow(v[0],-1,p*p),p*p,
             (s-m[1])*pow(v[1],-1,s*s),s*s)
    T = root(X**4,5)
    r = T+(r0-T)%(p*s)**2
    assert T<=r<2*T<=X
    for l,q in zip((p,s),(a+r*b for a,b in zip(m,v))):
        assert q%l**2==l
        a = pow(M*(q//l),-1,l)
        b = -4*h*a
        for d in (0,1,2):
            H = Counter((a*((n+d)*x-n*y)+b*(pow(x,-1,l)-pow(y,-1,l)))%l
                        for n in range(l) for x in range(1,l) for y in range(1,l))
            H[0] -= l*(l-1) if d==0 else -l
            assert len({H[k] for k in range(l)})==1
    print(phase, "common gate, 53/77, six signed moments passed")

p = Path(__file__).with_name("q-reciprocity-prefix.py").resolve()
src = p.read_text()
marker = "    print(phase,'nonzero mod-77"
assert src.count(marker)==1
hook = "    check(phase,g,rows,M,mm,h,X,root,angles)\n"
exec(compile(src.replace(marker,hook+marker),str(p),"exec"),
     {"__name__":"__main__","__file__":str(p),"check":check})
