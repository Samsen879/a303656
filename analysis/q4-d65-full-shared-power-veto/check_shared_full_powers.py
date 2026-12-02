from fractions import Fraction as F
from math import gcd
from pathlib import Path

def variant(s, extended):
    if not extended:
        return s
    return s.replace(
        "p=J*N",
        "J += 29*force*((59**2-J)*pow(29*force,-1,59**3)%59**3)\np=J*N",
    )

def zero(A, B, p, e):
    q = p**e
    c = [0]*q
    for x in range(1,q):
        if x%p:
            c[(A*x+B*pow(x,-1,q))%q] += 1
    return all(len(set(c[i::q//p]))==1 for i in range(q//p))

def check(phase,M,mm,h,X,root,angles,extended):
    p = 59
    m = mm[0]
    V = [b-a for a,b in zip(m,mm[1])]
    C = 2*angles[0]%M
    T = root(X**4,5)
    s = 1+extended
    cases = ((3,2,0),(2,2,0),(3,2,1)) if extended else ((2,1,0),)

    def row(r):
        return tuple(a+r*b for a,b in zip(m,V))

    for ep,em,jb in cases:
        J = p*(int(F(C*(m[1]+V[1]*T),p*m[1]))+2)+jb
        left = (J-F(1,2)-C)*m[1]/(C*V[1])
        step = p**(ep+1)
        D = p**ep
        base = -m[0]*pow(V[0],-1,D)%D
        rc = next(base+b*D for b in range(p)
                  if all(z%p**e==0 and z%p**(e+1)
                         for z,e in zip(row(base+b*D),(ep,em))))
        r = -((-left)//1)
        r += (rc-r)%step
        while gcd(*row(r)) != p**s:
            r += step
        assert T<=r<2*T<=X and round(F(C*row(r)[1],m[1]))==J

        es = (ep,em)
        a = [pow(M*(q//p**e),-1,p**e) for q,e in zip(row(r),es)]
        def gate(n,e):
            return e==1 or pow((-4*h*n)%p,(p-1)//2,p)==1
        active = [n for n in range(p) if gate(n,ep) and gate(J-n,em)]
        if extended and jb==0:
            assert not active
            for n in (0,1,p-1):
                N = (n,J-n)
                i = next(i for i in range(2) if not gate(N[i],es[i]))
                assert zero(a[i]*N[i],-4*h*a[i],p,es[i])
        else:
            n = active[0]
            assert all(not zero(u*z,-4*h*u,p,e)
                       for u,z,e in zip(a,(n,J-n),es))
        print(phase,(ep,em),jb,rc,"nonzero" if active else "veto")

p = Path(__file__).with_name("q-reciprocity-prefix.py").resolve()
src = p.read_text()
src = src.replace("gcd(g*t,77)==1","gcd(g*t,77*59)==1")
src = src.replace("    src=parent.read_text()",
                  "    src=variant(parent.read_text(),extended)")
key = "    print(phase,'nonzero mod-77"
assert src.count(key)==1
hook = "    check(phase,M,mm,h,X,root,angles,extended)\n"
for extended in (False,True):
    exec(compile(src.replace(key,hook+key),str(p),"exec"),
         dict(__name__="__main__",__file__=str(p),
              check=check,variant=variant,extended=extended))
