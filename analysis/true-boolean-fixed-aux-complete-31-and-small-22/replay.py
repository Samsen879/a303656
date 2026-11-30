from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod

X,Z,T,J,M,l = 2**60,2**36,2**64,432,432*343,11

def prime(p):
    return p >= 2 and all(p%d for d in range(2,isqrt(p)+1))

def crt(x,m,b,d):
    return x+m*((b-x)*pow(m,-1,d)%d)

def local(z):
    return z%7!=0 or z%49==0 and z%343!=0

def replay(A,B,B0,exps,rps,qps,n0,hist):
    c,d,e,f = exps
    s,t = A**c+B**d,A**e+B**f
    R,Q = prod(rps),prod(qps)
    core = sorted((*rps,*qps))
    K,h = R*Q,(t-s)//4
    assert 0<s<t<X and gcd(h,l*K)==1 and gcd(M*l,K)==1
    assert Z**5==X**3 and T**15==X**16 and prod(core[1:])<=T<K
    assert K*core[0]>Z*Z
    assert all(p**5>X and p%4==3 and prime(p) for p in core)
    if len(qps)==1:
        assert Q**20>X**7 and Q**5<X**2
    else:
        assert Q<R and Q**100<X**49

    n = crt(crt(B0,J,s,R),J*R,t,Q)
    n += J*K*((X-n)//(J*K)+1)
    assert n==n0 and X<n<=2*X and local(n-s) and local(n-t)

    def w(n):
        return (F(8,7)-F(hist[n%7],9))**-2
    def xi(n):
        return 1-F(l,2)*((n-s)*(n-t)%l==0)

    D = M//4
    lo,hi = (X-s)//(4*R),(2*X-s)//(4*R)
    hclasses = [h*pow(R,-1,p)%p for p in qps]
    cache = {ix:F(0) for ix in product(range(3),repeat=len(qps))}
    for b in range(B0,M,J):
        if not (local(b-s) and local(b-t)):
            continue
        assert (b-s)%4==0
        v0 = (b-s)//4*pow(R,-1,D)%D
        for j in range(l):
            a = crt(v0,D,j,l)
            w0 = w(b)*xi(s+4*R*j)
            for ix in cache:
                u,m = a,D*l
                for i,p,hp in zip(ix,qps,hclasses):
                    if i:
                        u = crt(u,m,0 if i==1 else hp,p)
                        m *= p
                cache[ix] += w0*((hi-u)//m-(lo-u)//m)

    # J 为实际根，U 为局部主投影，E=J-U。
    def project(ops):
        terms = []
        for op,p in zip(ops,qps):
            f = F(1,p-1)
            choices = {"J":((2,F(1)),), "U":((0,f),(1,-f)),
                       "E":((2,F(1)),(0,-f),(1,f))}
            terms.append(choices[op])
        return sum(cache[tuple(i for i,c in states)]*
                   prod(c for i,c in states) for states in product(*terms))

    jall = project("J"*len(qps))
    parts = [project("".join(ops)) for ops in product("UE",repeat=len(qps))]
    assert jall==sum(parts)==w(n)*xi(n)

    splits = [(core[0]*p,K//(core[0]*p)) for p in core[1:]]
    yz = [(Z//a,Z//b) for a,b in splits if max(a,b)<=Z]
    assert len(yz)==2
    cap = max(min(y,z) for y,z in yz)
    tab = {1:F(1)}
    for p in range(11,cap+1,4):
        if p!=l and h%p and prime(p):
            tab.update({d*p:g*F(2,p-2) for d,g in tab.items() if d*p<=cap})
    def V(y):
        return sum(g for d,g in tab.items() if d<=y)

    C = [V(min(y//l,z))+V(min(y,z//l))
         +(F(2,l-2)-1)*V(min(y//l,z//l)) for y,z in yz]
    print(A,B,B0,Q,n%343,jall,yz,C,[a*10**18//1 for a in parts])

replay(3,5,220,(3,3,7,3),(16519,16547,16651),(4149367,),
       2139131596890976780,[0,2,2,1,2,1,1])
replay(7,13,4,(1,2,5,2),(262271,373171),(16703,31543),
       2025282275162405284,[0,9,0,0,0,0,0])
