# OPENBLAS_NUM_THREADS=1 python3 -I -B code/box_rank.py
"""Check simultaneous separated pivots, Schur products and diagonal ranks."""
from math import prod,log
from collections import Counter
from random import Random
from itertools import combinations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from fold_gap import vp
from sympy import Matrix, Rational, diag,eye,zeros
C=Counter()
rng=Random(13)

def val(x,p):
    assert x
    a=Rational(x)
    return vp(int(a.p),p)-vp(int(a.q),p)

def indep(A):
    J=A.rref()[1]
    I=A[:,J].T.rref()[1]
    assert len(I)==len(J)
    return list(I),list(J)

def rank(A,x,y):return (diag(*x)*A-A*diag(*y)).rank()
def sel(x,I):return [x[i] for i in I]
def piv(A,B,D):
    n=A.rows
    T=A
    I=[];J=[]
    a=list(range(n));b=list(range(n))
    for i in range(n):
        if i not in a:continue
        u=a.index(i)
        v=next((j for j in range(len(b)-1,-1,-1) if D[b[j]]>B[i] and T[u,j]),-1)
        if v<0:continue
        I.append(i);J.append(b[v])
        T=T-T[:,v]*T[u,:]/T[u,v]
        a.pop(u);b.pop(v)
        T.row_del(u);T.col_del(v)
    assert all(not T[i,j] or B[a[i]]>=D[b[j]] for i in range(len(a)) for j in range(len(b)))
    if I:
        W=A.extract(I,J)
        L=W.inv()
        assert all(not L[j,i] or D[J[j]]>B[I[i]] for i in range(len(I)) for j in range(len(I)))
        assert T==A.extract(a,b)-A.extract(a,J)*L*A.extract(I,b)
        C['W']+=1
        if len(I)>1:C['multi']+=1
    return a,b,T,I,J

def minors(A):
    for s in range(1,A.rows+1):
        for I in combinations(range(A.rows),s):
            for J in combinations(range(A.cols),s):
                yield I,J,A.extract(I,J).det()

def phase(fam,p,s,c,H,q):
    blocks=[]
    z=2*q*s
    n0=M=R=R1=L=D0=WA=0
    for A,x,y in fam:
        I=[i for i,u in enumerate(x) if (val(u,p)//z)%3==c]
        if not I:continue
        n0+=len(I)
        J=list(A[I,:].rref()[1])
        I.sort(key=lambda i:val(x[i],p))
        J.sort(key=lambda j:val(y[j],p))
        A=A.extract(I,J);x=sel(x,I);y=sel(y,J)
        B=[val(u,p)//z for u in x]
        Y=[(val(v,p)//z-c+1)//3*3+c for v in y]
        for i,bi in enumerate(B):
            for j,bj in enumerate(Y):
                diff=val(x[i],p)-val(y[j],p)
                assert (abs(diff)<=2*z if bi==bj else diff*(1 if bi>bj else -1)>=z)
        a,b,T,P,J=piv(A,B,Y)
        M+=len(P)
        r=rank(A,x,y);R+=r
        if P:
            W=A.extract(P,J)
            WA+=val(W.det(),p)
            U=diag(*sel(x,P));V=diag(*sel(y,J))
            for t in (1,2,3):
                assert (eye(len(P))-V**t*W.inv()*(U**(-t))*W).rank()<=r*t
                C['powers']+=1
        if not a:continue
        x=sel(x,a);y=sel(y,b)
        rb=rank(T,x,y)
        assert rb<=r
        R1+=rb
        di=dr=0
        for h in sorted(set(sel(B,a))&set(sel(Y,b))):
            I=[i for i,u in enumerate(a) if B[u]==h]
            J=[j for j,v in enumerate(b) if Y[v]==h]
            E=T.extract(I,J)
            l,m=indep(E)
            if not l:continue
            A0=E.extract(l,m)
            u=sel(sel(x,I),l);v=sel(sel(y,J),m)
            di+=len(l)
            dr+=rank(A0,u,v)
            blocks.append((A0,u,v))
        assert dr<=rb
        L+=len(a);D0+=di
        C['res']+=1
        C['strict']+=di<len(a)
        if T.rows<=6:
            for I,J,d in minors(T):
                if not d:continue
                w=sum(val(x[i],p) for i in I)-sum(val(y[j],p) for j in J)
                assert w>=z*(len(I)-3*di)
                C['minor']+=1
    assert abs(WA)*log(p)<=H+1e-6
    for t in (1,2,3,5,9):
        assert z*t*(M-t*R)*log(p)<=2*H+1e-6
        assert z*t*(L-t*R1-3*D0)*log(p)<=2*H+1e-6
        assert n0<=2*t*R+3*D0+4*H/(z*t*log(p))+1e-6
        C['est']+=1
    return blocks

def run(A,x,y,s,q):
    k=A.rows
    assert A.det()!=0
    h=log(int(max(map(abs,A))))+log(k)/2
    R=rank(A,x,y)
    H=k*h
    cnt=0
    for c in range(3):
        blocks=phase([(A,x,y)],3,s,c,H,q)
        if not blocks:continue
        for c1 in range(3):
            end=phase(blocks,5,s,c1,H,q)
            cnt+=sum(E.rows for E,u,v in end)
            assert all(E.rows<=s*s for E,u,v in end)
    assert k<=60*s*s*R+81*R*s*s+120*H/(2*q*s**3*log(3))+1e-6
    C['systems']+=1
    C['retained']+=cnt

for k in (4,6,8,10):
    for rep in range(9):
        q=1+(rep%2)
        pairs=rng.sample([(i,j) for i in range(18) for j in range(8)],k)
        if rep%2==0:pairs=[(3*i,i%2) for i in range(k)]
        x=[9**(q*i)*25**(q*j) for i,j in pairs]
        y=[-u for u in x]
        if rep%3==1:
            y=[-Rational(u*3**(rng.randrange(4)),5**(rng.randrange(3))) for u in x]
        if rep%3==2:
            y=[-Rational(1,u) for u in x]
        rng.shuffle(y)
        if rep<3:
            A=Matrix([[prod(x[i]-y[t] for t in range(k) if t!=j) for j in range(k)] for i in range(k)])
            A=Matrix([[v*prod(int(w.q) for w in A.row(i)) for v in A.row(i)] for i in range(k)])
            assert rank(A,x,y)==1
        else:
            A=eye(k)
            for i in range(3*k):
                a,b=rng.sample(range(k),2)
                A[a,:]=A[a,:]+rng.choice([-1,1])*A[b,:]
        run(A,x,y,1+int(rep>=6),q)

# A tempting false bound for strictly lower data with different labels.
for k in range(2,18):
    A=Matrix(k,k,lambda i,j:1 if i>=j else 0)
    assert A.det()==1 and rank(A,[9**(i+1) for i in range(k)],[-9**i for i in range(k)])==k
    C['stair']+=1
for R in (2,3,4,5):
    for q in (1,2):
        x=[9**(q*i)*25**(q*j) for i in range(R) for j in range(R)]
        A=Matrix([[prod(z+y for y in x)//(z+w) for w in x] for z in x])
        for p in (101,103,107,109,127,131,137,139,149,151):
            if len({z%p for z in x})==R*R:break
        assert len({z%p for z in x})==R*R
        assert (A.applyfunc(lambda n:n%p)).det()%p
        assert rank(A,x,[-z for z in x])==1
        assert log(int(max(A)))+log(R)<8*q*R**3
        C['sharp_power']+=1
print(C)
