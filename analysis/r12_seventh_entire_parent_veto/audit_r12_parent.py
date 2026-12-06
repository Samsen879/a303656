import json
import sys
from pathlib import Path

import replay as r
import sixth121 as s
import seventh_rankzero as seven

p = 11
p2,p3,p4,p5,p6,p7 = (p**i for i in range(2,8))
w = (1,1328004,865173,515169,411079,743428,1186944,1613964,
     192757,231404,820869,544098,74021,607405,1372448,1450482,
     1357220,261212,130935,219466,1045101,792722,1723227,602393,
     804917,8194,1718407,9004,585,73,66,55)
bad = (1,370,1211,611,471,829,682,990,1071,503,60,115,1157,931,
       528,704,1063,336,189,203,343,172,1254,1188,58,307,889,699,
       1267,106,44,99)

def mod(x,q):
    return tuple(v%q for v in x)

def det(A):
    A = [list(row) for row in A]
    d = 1
    for i in range(len(A)):
        j = next(j for j in range(i,len(A)) if A[j][i]%p)
        if j!=i:
            A[i],A[j] = A[j],A[i]
            d = -d
        u = A[i][i]%p
        d = d*u%p
        for j in range(i+1,len(A)):
            A[j] = mod(r.add(A[j],A[i],-A[j][i]*pow(u,-1,p)),p)
    return d

def native(path):
    for name,h in r.INPUT_HASHES.items():
        assert r.sha256((path/name).read_bytes()).hexdigest()==h
    sys.path.insert(0,str(path.resolve()))
    from ramified import k,residual

    cat = json.loads((path/"final_cpp_canonical.json").read_bytes())
    assert mod(w,p)==tuple(a for row in cat[76][0] for a in row[1:])

    def F(x,m,full=False):
        y = [[k[i]]+list(x[8*i:8*i+8]) for i in range(4)]
        if full:
            return residual(y,m,twist=1,full=True)
        return tuple(residual(y,m,twist=1))+((x[0]-1)%m,)

    assert not any(F(w,p6))
    R = (0,1,2,3,4,5,6,7,8,9,11,10,12,13,16,17,18,19,20,21,22,23,24,25,32)
    J = s.central_jet(F,w,p)
    S = s.UnitSchur(J,p,p4,R,range(25))
    assert det([[J[i][j] for j in range(25)] for i in R])==7
    K = [mod(S.graph((0,)*33,r.unit(7,j)),p2) for j in range(7)]
    assert all(not any(mod(s.mv(J,v),p2)) for v in K)
    assert all(not any(mod(J[i],p)) for i in (15,27))

    def Y(t):
        return r.shift(w,K,t,p2)

    L,E,G = (1,3,9,4,8,10,3),(0,7,5,4,0,4,8),(0,2,7,2,6,9,8)
    assert r.Frame([L,E,G],7).rank==3

    def top(t):
        _,(a,b,c,_) = F(Y(t),p4,True)
        return r.divide(mod((a[16],b[16],c[16]),p4),p3)

    T = ((0,5,1,5,4,6,9),(2,4,0,6,10,0,9),(4,0,5,4,7,8,8))
    for t in r.indices(7,1):
        assert top(t)==mod(r.add((8,0,1),s.mv(T,t)),p)
    for t in r.indices(7,2):
        l,g = (r.dot(v,t) for v in (L,G))
        f = r.divide(F(Y(t),p5),p4)
        assert (f[15],f[27])==(10*l*l%p,(g+6*l*l)%p)
        a,b,c = top(t)
        assert (a*b-c*c)%p==(10+l*(8+6*l+9*g)+4*g)%p
    for l,g in r.indices(2,3):
        h = 10+l*(8+6*l+9*g)+4*g
        assert ((10+3*l)*h+(4+8*l)*(g+6*l*l)+(9+5*g)*10*l*l)%p==1

    def gate(t):
        v = S.graph((0,)*33,t)
        return r.divide(S.project(F(r.add(w,v,p2),p6),p6),p4)

    assert list(S.free_rows)==[14,15,26,27,28,29,30,31]
    B = ((1,10,7,4,0,0,0),(4,8,5,10,1,0,0),
         (2,8,6,5,0,1,0),(3,8,3,5,0,0,1))
    m14,m26 = (3,1,10,10,6,8,2),(1,1,2,10,10,5,10)
    for t in r.indices(7,2):
        l,e,g = (r.dot(h,t) for h in (L,E,G))
        q = (l*(5+r.dot(m14,t)),10*l*l,e+l*r.dot(m26,t),g+6*l*l,0,0,0,0)
        assert mod(gate(t),p)==mod(q,p)
    assert r.Frame(B,7).rank==4
    assert all(not any(r.matvec([L,E,G],b)) for b in B)
    assert r.matvec(B,m14)==(2,0,0,0)
    for a in r.indices(4,2):
        assert r.divide(gate(r.lin(B,a,7)),p)[4]==3*a[0]%p
    for a in r.indices(3,2):
        q = r.divide(gate(r.lin(B[1:],a,7)),p)
        assert all(q[i]==0 for i in (1,4,5,6,7))

    for live,x in ((True,mod(w,p3)),(False,bad)):
        S3 = s.UnitSchur(s.central_jet(F,x,p),p,p4,R,range(25))
        M = [r.divide(mod(S3.S[j],p3),p2) for j in S3.free_cols]
        b = r.divide(S3.project(r.divide(F(x,p6),p3),p3),p2)
        J3 = r.Frame(list(zip(*M)),7)
        assert J3.rank==3 and (J3.solve(r.negative(b)) is not None)==live

    w6 = seven.W6
    b = r.divide(F(w6,p7),p6)
    z = r.Frame(s.central_jet(F,w6,p),32).solve(r.negative(b))
    assert z is not None and mod(w6,p2)!=mod(w,p2)
    w7 = r.add(w6,z,p6)
    assert not any(F(w7,p7))
    print("native N5/N6/N7",p**18,p**21,0)
    print("#217 positive SHA256",r.digest(w7))

def independent():
    for p in (3,5):
        center = (7,-4)
        q3,q4,q6,q7 = (p**j for j in (3,4,6,7))
        for delta in (0,-1):
            def F(x):
                u,v = r.add(x,center,-1)
                X,Y = u+2*v,3*u+7*v
                a = (p+p*p)*X+p*p*Y+p**4
                b = p*p*X+2*p**3*Y+Y*Y+p**5+delta*p**6
                return a+2*b,2*a+5*b,a+3*b

            def point(X,Y,q):
                return mod(r.add(center,(7*X-2*Y,Y-3*X)),q)

            observed = []
            for q in (q6,q7):
                raw = set()
                for Y in range(0,q,q3):
                    b = (-(p*Y+p**3)*pow(1+p,-1,q//p))%(q//p)
                    for X in range(b,q,q//p):
                        x = point(X,Y,q)
                        if not any(mod(F(x),q)):
                            raw.add(x)
                observed.append(raw)

            roots = [u for u in range(p) if (u*u+u+1+delta)%p==0]
            restored = set()
            for u in roots:
                for h in range(p):
                    for j in range(q3):
                        z0,z1 = (-1+q3*h)%q4,u+p*j
                        X = (z0-p*z1)*pow(1+p,-1,q4)%q4
                        restored.add(point(q3*X,q3*z1,q7))
            assert len(observed[0])==p**4 and observed[1]==restored
            assert len(restored)==len(roots)*p**4
            print("mixed",p,delta,roots,len(observed[0]),len(restored))

        assert all((x**3-p**4*x)%p**7==0
                   for x in range(0,p**7,p*p))==(p==3)
        assert ((p**3)**3-p**4*p**3)%p**8!=0
        quartic = [sum((z*z-p**6)%q==0 for x in range(0,q,p*p)
                       for z in range((x*x//p)%(q//p),q,q//p))
                   for q in (q6,q7)]
        assert quartic==[p**5,(2 if p==3 else 4)*p**5]
        vp = [[sum((p**4*(z+p))%q==0 and (p**4*((1-a*p)*z+p))%q==0
                   for z in range(p*p-p,q,p*p)) for q in (q6,q7)]
              for a in (0,1)]
        assert vp==[[p**4,p**4],[p**4,0]]
        print("quartic/VP",p,quartic,vp)

if __name__=="__main__":
    native(Path(sys.argv[1]))
    independent()
