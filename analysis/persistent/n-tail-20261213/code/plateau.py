# OPENBLAS_NUM_THREADS=1 python3 -I -B code/plateau.py
"""Compressed coordinates and symmetric amplification on free x-blocks."""
from fractions import Fraction as F
from math import lcm,prod,factorial,gcd,comb
from itertools import product,permutations
from collections import Counter
from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form
C=Counter()

def add(*A):return [sum(t) for t in zip(*A)]
def scale(A,b):return [x*b for x in A]
def mul(A,B):
    n=len(A);H=[0]*n
    for i,x in enumerate(A):
        if x:
            for j,y in enumerate(B[:n-i]):
                if y:H[i+j]+=x*y
    return H
def power(A,n):
    a=unit(len(A))
    for i in range(n):a=mul(a,A)
    return a
def unit(k):return [1]+[0]*(k-1)
def zeros(k):return [0]*k
def data(k,w,co):
    # co[j-1] is b_j: Y^w = b_1(X)Y^(w-1) + ... + b_w(X)
    V=[[unit(k)]+[zeros(k) for _ in range(w-1)]]
    for r in range(w+k-1):
        T=[zeros(k)]+V[-1][:-1]
        for i in range(w):
            T[i]=add(T[i],mul(co[w-1-i],V[-1][-1]))
        V.append(T)
    rows=Matrix([[V[p][j][i-t] if i>=t else 0 for p,t in product(range(len(V)),range(k))]
                       for j,i in product(range(w),range(k))])
    assert rows[:,:k*w]==Matrix.eye(k*w)
    return V,rows

def vol(W,basis=False):
    d=lcm(*(int(t.q) for t in W))
    DW=Matrix((d*W).tolist())
    assert all(z.q==1 for z in DW)
    B=hermite_normal_form(DW,D=d**W.rows)
    h=(DW*DW.T).det(method='domain-ge')/B.det()**2
    assert h.q==1
    if not basis:return int(h)
    T=d*B.inv()*W
    assert all(y.q==1 for y in T)
    return int(h),T

def coords(M,j,k,V):
    a=(k+1)//2
    W=M[j*k+k-a:j*k+k,:]
    h,B=vol(W,True)
    # Use a small enumeration in Gram-reduced bases, then check norm directly.
    try:
        L=Matrix(B.tolist()).lll()
    except (AssertionError,OverflowError):
        L=B
    def sq(Z):return int((Z*Z.T)[0])
    Z=min([L[i,:] for i in range(a)],key=sq)
    if sq(Z)**a>a**a*h:
        for coeff in product(range(-2,3),repeat=a):
            if not any(coeff):continue
            z=Matrix([coeff])*L
            if sq(z)<sq(Z):Z=z
    assert sq(Z)**a<=a**a*h
    q=[int(Z[0,j*k+i]) for i in range(k-1,-1,-1)]
    j0=next(i for i,b in enumerate(q) if b)
    assert j0<a
    C['nonzero shift']+=j0>0
    Q=q[j0:]+[0]*j0
    for v in V:
        values=mul(Q,v[j])[:k-j0]
        assert all(F(x).denominator==1 and x*x<=sq(Z) for x in values)
        C['convolutions']+=1
    C['vectors']+=1
    return Q,sq(Z),h

def output_height(k,w,V,Z,height):
    for n in range(1,k//(2*w)+1):
        M=Matrix([[V[j][l][i-t] if t<=i else 0 for j,t in product(range(w*n),range(n))]
                  for l,i in product(range(w),range(n))])
        h=vol(M)
        # Basic global height and the exact (unrounded) version with explicit Q_j.
        m=k//(2*w*n)
        upper=(factorial(w)**2*k**w)**2*prod(s for _,s,_ in Z)
        assert h**m<=(upper*(2*k*w)**(6*w*w*m))**n
        assert h**(k*k)<=height**(8*w*w*n*n)*(2*k*w)**(40*w*w*n*k*k)
        C['height rows']+=1
        C['nontrivial row height']+=h>1
        # Leading determinant via F_i=y^i x^t+ mixed higher terms.
        for t in range(n):
            F0=[]
            for j in range(w):
                A=[zeros(k) for _ in range(w)]
                A[j][t]=(-1)**j*(j+1)
                for u in range(w):
                    if u>j:A[u][t]=j+u+1
                for u in range(w):
                    for v in range(t+1,k):A[u][v]=(u+v+j)%3-1
                F0.append(A)
            R=power(detpol(F0,k),m)
            assert not any(R[:m*w*t])
            assert R[m*w*t]==(factorial(w)*(-1)**(w*(w-1)//2))**m
            C['initial determinants']+=1

def sign(S):return (-1)**sum(u>v for t,u in enumerate(S) for v in S[t+1:])
def detpol(T,k):
    S=zeros(k)
    for p in permutations(range(len(T))):
        z=unit(k)
        for j,l in enumerate(p):z=mul(z,T[j][l])
        S=add(S,scale(z,sign(p)))
    return S

def check(k,w,co):
    V,M=data(k,w,co);height=vol(M)
    Z=[coords(M,j,k,V) for j in range(w)]
    assert all(h<=height for Q,s,h in Z)
    Q=unit(k)
    for a,b,h in Z:Q=mul(Q,a)
    D=1;maximum=1
    for n in range(1,k//2+1):
        m=(k//2)//n
        d=D
        for b in co:
            t=b[n];D=lcm(D,t.denominator)
            assert F(d**m*Q[0]*t**m).denominator==1
            upper=(factorial(w)*k**w*(2**w+n)**m)**2*maximum**(2*m)*prod(s for _,s,_ in Z)
            assert (Q[0]*t**m)**2<=upper
            C["coefficient"]+=1
        assert (D//d)**m<=abs(Q[0]) and Q[0]%(D//d)**m==0
        maximum=max(maximum,max(abs(b[n]) for b in co))
        C['common denominator']+=1
    C['tables']+=1
    output_height(k,w,V,Z,height)
    return V

def alternation(k,w,co,V):
    # Expand Vandermonde times a symmetric polynomial, then reduce in each variable.
    for j in range(1,w+1):
        for n in (1,2):
            m=min(3,k//(2*n))
            b=co[j-1][:n]+[0]*(k-n)
            d={p:scale(unit(k),sign(p)) for p in permutations(range(w))}
            e=[a for a in product([0,1],repeat=w) if sum(a)==j]
            for _ in range(m):
                F0={}
                for p,f in d.items():
                    def append(a,v):F0[a]=add(F0.get(a,zeros(k)),v)
                    append(p,scale(mul(f,b),-1))
                    for a in e:append(tuple(x+y for x,y in zip(a,p)),scale(f,(-1)**(j-1)))
                d=F0
            out=zeros(k)
            for p,f in d.items():
                if list(p)!=sorted(set(p)) or not any(f):continue
                g=detpol([V[r] for r in p],k)
                out=add(out,mul(f,g))
                C['alternants']+=1
            assert out==power(add(co[j-1],scale(b,-1)),m)
            C['identities']+=1

def samples(k,w):
    yield [zeros(k) for _ in range(w)]
    yield [[0]+[F((j+i)**2+1,3+i+j)*(-1)**(j*i) for i in range(1,k)] for j in range(w)]
    yield [[0]+[F(3**i,5**min(i,4)) if i==j+1 else 0 for i in range(1,k)] for j in range(w)]
    # y^w = x / 2, allowing ramification
    yield [zeros(k) for _ in range(w-1)]+[[0,F(1,2)]+zeros(k-2)]
    # (y-x/3)^w, including repeated roots
    yield [[-comb(w,j)*F(-1,3)**j if i==j else 0 for i in range(k)] for j in range(1,w+1)]
if __name__=='__main__':
    for k,w in [(5,1),(8,2),(9,3),(10,4),(15,2)]:
        for co in samples(k,w):
            V=check(k,w,co)
            if k<=10:alternation(k,w,co,V)
    print(C)
