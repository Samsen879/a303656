# Replay: python3 -I -B -S code/log_dilation.py
from collections import Counter
from math import comb, factorial, gcd, isqrt
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from jet_height import kernel, gram
from jet_index import tri, index
from tangent_form import slope

def basis(rows):
    out = {}
    for a in rows:
        v = list(a)
        while any(v):
            h = next(i for i, x in enumerate(v) if x)
            z = gcd(*v)
            v = [x//z for x in v]
            if h not in out:
                out[h] = v
                break
            w = out[h]
            v = [x*w[h] - y*v[h] for x, y in zip(v,w)]
    return list(out.values())

def rows(J, E):
    return basis([[G.get((i-u,j-v),0) for i,j in E] for G in J for u,v in E])

def moment(i, j, E):
    return [comb(u+v,u)*i**u*j**v for u,v in E]

def prod(A, B):
    return [[sum(x*y for x,y in zip(r,c,strict=True)) for c in zip(*B)] for r in A]

def local(s, J, c):
    E = tri(s-1)
    B = rows(J, E)
    n = len(E)-len(B)
    for C in [{(1,0):1,(0,1):1,(0,0):-2},
              {(1,0):3,(0,1):-1,(0,0):-2},
              {(1,1):1,(1,0):-1,(0,1):-2,(0,0):2},
              {(2,0):1,(0,2):1,(1,0):-2,(0,1):-2,(0,0):2}]:
        u = max(i+j for i,j in C)
        r = []
        for k, t in enumerate([1,2,3,5,7,11],1):
            f = {(a,b):sum(w*t**(a+b)*i**a*j**b for (i,j),w in C.items())
                 * factorial(s)//(factorial(a)*factorial(b)) for a,b in E}
            T = basis(B + rows([f], E))
            l = len(E)-len(T)
            if k==1:
                lam=l
            assert lam == l
            for W in r:
                assert len(E)-len(basis(W[0]+T)) <= 2*u*u
                c['pairs'] += 1
            r.append((T,kernel(T)))
            m=len(basis(sum((K for T,K in r), [])))
            assert k*l-k*(k-1)*u*u <= m <= n
            c['sums'] += 1
        assert l*l<=4*u*u*n

    I = kernel(B)
    H = 0
    for N in range(s):
        Z = tri(N)
        T = [moment(i,j,E) for i,j in Z]
        constraints = prod(I, list(zip(*T)))
        old=H
        H=len(basis(constraints))
        assert (H-old)*(N+2)<=2*n
        c['shells']+=1
        if N*N >= 16*n:
            assert len(basis(constraints+[[9**i*25**j for i,j in Z]]))==H+1
    assert H==n

def coeff(L, s, p, e, c):
    a,b=9**L,25**L
    flip,x=slope(a,b,p,e,s)
    u,v=(x,1) if flip else (1,x)
    for P in [{(1,0):v,(0,1):-u},
              {(2,0):v*v,(1,1):-2*u*v,(0,2):u*u+p**(e*s)},
              {(1,0):2*(v+p**(e*s)),(0,1):-2*u}]:
        assert sum(w*u**i*v**j for (i,j),w in P.items())%p**(s*e)==0
        d=max(h+k for h,k in P)
        E=tri(s-1)
        B=rows([P],E)
        I=kernel(B)
        n=len(I)
        assert n==d*s-d*(d-1)//2
        assert gram(B)<=sum(map(abs,P.values()))**(2*len(B))
        content=gcd(*P.values())
        D=p**(s*e)//gcd(content,p**(s*e))
        for N in [1,s-1,s]:
            Z=tri(N)
            T=[moment(i,j,E) for i,j in Z]
            A=prod(I,list(zip(*T)))
            y=[a**i*b**j for i,j in Z]
            r,z=index(A)
            k,t=index(A+[y])
            if k>r:
                assert t%(D*z)==0
                c['independent']+=1
            assert N<s or k>r
            c['tests']+=1
            for f in kernel(basis(A)):
                assert sum(x*w for x,w in zip(f,y))%D==0
                c['vanish']+=1
            c['drop']+=r<n
        c['forms']+=1

def main():
    c=Counter()
    for s in [4,5,7]:
        for J in [[{(1,0):1,(0,1):1}],
                  [{(2,0):1,(1,1):4,(0,2):4}],
                  [{(2,0):1,(0,2):-1},{(1,2):1}],
                  [{(1,0):1},{(0,3):1}]]:
            local(s,J,c)
    for L,p,e in [(1,2,3),(3,7,1),(9,19,1),(15,7,1),(21,7,2)]:
        assert gcd(9**L-1,25**L-1)%p**e==0
        for s in [3,4,5]:
            coeff(L,s,p,e,c)
    for n in range(1,20001):
        N=isqrt(16*n-1)+1
        u=2*n//(N+2)
        assert 8*u<=N and N*N>=16*n
        assert 14*n<=N*(N-u+3) and 7*(2*N+3-u)>9*N
    print(c)

if __name__=='__main__':
    main()
