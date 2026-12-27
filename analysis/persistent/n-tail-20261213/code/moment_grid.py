# Replay: python3 -I -B -S code/moment_grid.py
from collections import Counter
from math import comb, gcd, factorial
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from tangent_form import val
from jet_height import kernel
from log_dilation import basis,tri

def bez(a,b):
    if not b:return 1,0
    y,x=bez(b,a%b)
    return x,y-a//b*x

def add(A,B,z=1):
    C=A.copy()
    for m,v in B.items():
        y=C.get(m,0)+z*v
        if y:C[m]=y
        elif m in C:del C[m]
    return C

def scale(A,z):
    return {m:z*x for m,x in A.items() if z*x}

def times(A,B,k=10**6):
    C=Counter()
    for (i,j),x in A.items():
        for (u,v),y in B.items():
            if i+u<k and j+v<k:C[i+u,j+v]+=x*y
    return {m:x for m,x in C.items() if x}

def shift(A,axis,n):
    return {(i+n*(1-axis),j+n*axis):x for (i,j),x in A.items()}

def norm(A):
    return sum(map(abs,A.values()))

def move(R,sign,t):
    # T=1+Z for +1, Z=T-1 for -1
    out=[{} for _ in range(t)]
    for j,A in enumerate(R):
        for h in range(min(t,j+1)):
            out[h]=add(out[h],A,comb(j,h)*sign**(j-h))
    return out

def build(D,d,t,c):
    k=2*t
    a,b=9**D,25**D
    g=gcd(a-1,b-1)
    r,s=bez(a-1,b-1)
    assert r*(a-1)+s*(b-1)==g
    one={(0,0):1}
    A=[add({(i,0):a*comb(n,i) for i in range(n+1)},one,-1) for n in range(d,d+2*t)]
    B=[add({(0,i):b*comb(n,i) for i in range(n+1)},one,-1) for n in range(d,d+2*t)]
    P=[add(scale(A[j],r),B[j],s) for j in range(t)]
    H0=one
    for p in P:H0=times(H0,p,k)
    R0=g**(4*t)
    H={m:x%R0 for m,x in H0.items() if x%R0}
    assert H[0,0]==g**t
    Z={m:x//R0 for m,x in add(H0,H,-1).items()}
    assert add(H,Z,R0)==H0
    X=[];Y=[]
    Z0=2*(d+2*t+1);Hstar=2**(t+3)*(b-1+R0)
    for j in range(t):
        w=comb(t-1,j)*(-1)**(t-1-j)
        L=one
        for j1,p in enumerate(P):
            if j!=j1:L=times(L,p,k)
        W=add(scale(one,g),P[j],-1)
        Q=one
        for l in range(1,4*t):Q=add(times(Q,W,k),one,g**l)
        assert times(Q,P[j],k)==scale(one,R0)
        U=scale(add(L,times(Q,Z,k),-1),w)
        C,E=scale(U,r),scale(U,s)
        # Koszul changes without disturbing the equation in the box.
        for i in range(k):
            for l in range(k):
                q=C.get((i,l),0)//(b-1)
                if q:
                    C=add(C,times(B[j],{(i,l):-q},k))
                    E=add(E,times(A[j],{(i,l):q},k))
                assert 0<=C.get((i,l),0)<b-1
                assert abs(E.get((i,l),0))<=Hstar*(8*Z0)**(i+l)
        assert add(times(C,A[j],k),times(E,B[j],k))==scale(H,w)
        X.append(C);Y.append(E)
    res=[add(scale(H,comb(t-1,j)*(-1)**(t-1-j)),add(times(C,A[j]),times(E,B[j])),-1)
         for j,(C,E) in enumerate(zip(X,Y))]
    for axis,table in enumerate((X,Y)):
        part=[{m:z for m,z in F.items() if (m[0]>=k)==(axis==0)} for F in res]
        assert all(m[axis]>=k for A0 in part for m in A0)
        Pz=move([shift(F,axis,-k) for F in part],1,t)
        V=[{} for _ in range(t)]
        for j,F in enumerate(Pz):
            for l in range(t-j):
                V[j+l]=add(V[j+l],shift(F,axis,t-l),(-1)**(t+1)*comb(t+l-1,l))
        out=[{} for _ in range(2*t)]
        for j,F in enumerate(V):
            for l in range(t+1):
                out[j+l]=add(out[j+l],shift(F,axis,t-l),comb(t,l)*(-1)**(t-l))
        assert out[:t]==[scale(F,-1) for F in move(part,1,t)]
        table.extend({} for _ in range(t))
        for j,F in enumerate(move(out,-1,2*t)):table[j]=add(table[j],F)
    out=[add(times(C,P0),times(E,Q0)) for C,P0,E,Q0 in zip(X,A,Y,B)]
    assert move(out,1,t)==[{}]*(t-1)+[H]
    ymax=max(sum(m) for F in out for m in F)
    assert ymax<=2*d+7*t
    W=2**(d+2*t+2)*(b-1)
    M=2*t*k*k*Hstar*(8*Z0)**(4*t)
    height=sum(norm(F) for F in out)
    assert height<=t*2**(6*t+2)*W**2*M
    c['build']+=1
    c['max_support']=max(c['max_support'],sum(len(F) for F in out))
    c['max_bits']=max(c['max_bits'],height.bit_length())

def moment(E,D,d,m,t,c):
    rows=[]
    a,b=9**D,25**D;g=gcd(a-1,b-1)
    for j in range(m):
        n=d+j
        W=[a**((max(x for x,y in E)//n)-u//n)*b**((max(y for x,y in E)//n)-v//n)
           for u,v in E]
        for x,y in sorted({(u%n,v%n) for u,v in E}):
            R=[z if (u%n,v%n)==(x,y) else 0 for (u,v),z in zip(E,W)]
            rows.append([0]*(j*len(E))+R+[0]*((m-1-j)*len(E)))
    for h in range(t-1):
        for r in range(len(E)):
            rows.append([comb(j,h)*int(l==r) for j in range(m) for l in range(len(E))])
    V=kernel(basis(rows))
    for f in V:
        z=sum(comb(j,t-1)*sum(f[j*len(E):(j+1)*len(E)]) for j in range(m))
        assert z*factorial(t-1)%g**t==0
        c['kernel']+=1;c['nonzero']+=int(z!=0)

def main():
    c=Counter()
    for D,d,t in product([1,3,5,9],[1,3],[1,2,3,4]):
        build(D,d,t,c)
    for D,d,t in [(21,8,5),(9,19,6),(7,11,7)]:build(D,d,t,c)
    for D,d,m,t in product([1,3,5],[1],[2,3,4],range(2,5)):
        if t<=m:moment(tri(m+1),D,d,m,t,c)
    for p,e in [(2,3),(3,1),(5,1),(7,1),(11,2)]:
        for k in range(41):
            for x in [1,2,11]:
                if not x%p:continue
                a=p**e*x
                T=list(range(k+1));T=[n**k for n in T]
                v=0
                for j in range(k+1):
                    v+=T[0]*a**(k-j)
                    T=[y-x for x,y in zip(T,T[1:])]
                assert val(v,p)==val(factorial(k),p)
                c['valuation']+=1
    print(c)

if __name__=="__main__":main()
