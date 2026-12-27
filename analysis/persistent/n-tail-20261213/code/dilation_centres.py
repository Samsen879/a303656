# Replay: python3 -I -B -S code/dilation_centres.py
from collections import Counter
from math import comb, factorial
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from log_dilation import rows, tri, basis
from jet_height import kernel

def mul(A,B,n=999):
    P=Counter()
    for (i,j),a in A.items():
        for (k,l),b in B.items():
            if i+j+k+l<n:
                P[i+k,j+l]+=a*b
    return {ij:z for ij,z in P.items() if z}

def add(A,B,t=1):
    C=Counter(A)
    for p,z in B.items():
        C[p]+=t*z
    return {ij:z for ij,z in C.items() if z}

def Q(A,k):
    return {(i,j):v*(i if k==0 else j) for (i,j),v in A.items()}

def derivative(A,k):
    return {(i-1+k,j-k):v*(i if k==0 else j) for (i,j),v in A.items()
            if (i if k==0 else j)}

def curvature(F,D):
    x,y=D(F,0),D(F,1)
    return add(add(mul(mul(y,y),D(x,0)),mul(mul(x,x),D(y,1))),mul(mul(x,y),D(y,0)),-2)

def expan(F,t,E):
    N=factorial(max(i+j for i,j in E))
    return {(i,j):sum(z*a**i*b**j for (a,b),z in F.items())*t**(i+j)*N//(factorial(i)*factorial(j))
            for i,j in E}

def contact(n,C):
    E=tri(n-1)
    for i in (1,2,3):
        for j in (1,2,3,4):
            # (X-1)^i+(Y-1)^j, with high order and singular examples
            F=add({(a,0):comb(i,a)*(-1)**(i-a) for a in range(i+1)},
                  {(0,b):comb(j,b)*(-1)**(j-b) for b in range(j+1)})
            Z=curvature(F,Q)
            G=expan(F,1,E)
            h={(1,0):1,(0,1):2}
            g=curvature(G,derivative)
            pieces=[{(a,b):v for (a,b),v in G.items() if a+b==k} for k in range(1,n)]
            B=rows(pieces,E)
            H=mul(mul(h,h),g,n)
            assert len(basis(B+[[H.get(m,0) for m in E]]))==len(B)
            W=expan(Z,1,E)
            A=rows([G,W],E)
            z=len(E)-len(A)
            order=min(i,j)
            tests=[]
            for t in (-1,2,3,4,5):
                r=len(E)-len(rows([G,expan(F,t,E)],E))
                tests.append(r)
                if r>z+2*order:
                    C['exceptions']+=1
                    print('exception',i,j,t,r,z,order)
                C['pairs']+=1
            assert min(tests)<=z+2*order, (i,j,tests,z)
            C['singular']+=order>1
            C['Euler']+=1

def norm(N,c):
    # Norm of f(z) over a monic quadratic with companion y^2=A(x).
    def m(P,Q):return mul(P,Q,N)
    def order(P):return min([i for (i,j),z in P.items() if z]+[N])
    for e in range(1,5):
        A={(e,0):1,(e+1,0):-2}
        def pm(u,v):
            return (add(m(u[0],v[0]),m(A,m(u[1],v[1]))),add(m(u[0],v[1]),m(u[1],v[0])))
        def nm(u):return add(m(u[0],u[0]),m(A,m(u[1],u[1])),-1)
        for i in range(1,7):
            f=[({(i+k,k):k+1},{(i, k):(-1)**k}) for k in range(4)]
            P=tuple(sum_polys(w) for w in zip(*f))
            R=order(nm(P))
            for b in range(1,4):
                B=[({(k%b,0):2-b},{(b,0):k+1}) for k in range(4)]
                H=tuple(sum_polys(w) for w in zip(*(pm(v,tuple({(a,0):z for (a,t),z in p.items()} for p in u))
                                                    for u,v in zip(f,B))))
                assert order(nm(H))>=R
                c['norm']+=1

def sum_polys(P):
    A={}
    for B in P:A=add(A,B)
    return A

def angular(c):
    for L,p,e,j in [(1,7,1,3),(3,19,1,3),(1,19,1,9),(1,163,1,81)]:
        a,b=9**L,25**L
        assert pow(a,j,p)==pow(b,j,p)==1
        assert pow(a,j//3,p)!=1
        h=next(k for k in range(j) if pow(a,k,p)==b%p)
        for s in [2,3,4]:
            pe=p**(s*e)
            w=pow(a,p**(s*e-1),pe)
            assert pow(w,j,pe)==1 and pow(w,h,p)==b%p
            r=a*pow(w,-1,pe)%pe
            t=b*pow(w,-h,pe)%pe
            # Truncate at p^s. Choose a generator of all principal units.
            def logunit(r):
                k=0
                for h0 in range(1,s):
                    k+=((r*pow(1+p,-k,pe)%pe-1)//p**h0%p)*p**(h0-1)
                assert pow(1+p,k,pe)==r
                return k
            U,V=logunit(r),logunit(t)
            S=tri(3)
            # Simultaneous logarithmic directional derivatives, at all primitive roots.
            M=[[(i*U+l*V)**k*((j if (i+h*l-z)%j==0 else 0)-
                 (j//3 if (i+h*l-z)%(j//3)==0 else 0)) for i,l in S]
                for z in range(j) for k in range(s)]
            C=basis(M)
            rank=len(C)
            assert rank<=s*(2*j//3)
            y=[a**i*b**l for i,l in S]
            if rank<len(S):
                for x in kernel(C):
                    assert sum(i*k for i,k in zip(x,y))%pe==0
                    c['angular_kernel']+=1
            c['angular_systems']+=1

def main():
    c=Counter()
    contact(9,c)
    norm(30,c)
    angular(c)
    print(c)

if __name__=='__main__':
    main()
