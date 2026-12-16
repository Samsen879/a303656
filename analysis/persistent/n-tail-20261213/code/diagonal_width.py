# Replay: python3 -I -B -S code/diagonal_width.py
from collections import Counter,defaultdict
from itertools import product
from math import comb,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from log_dilation import basis,tri

def wt(E,L,r,t):
    B=[(sum(i*l for (i,j),l in zip(a,L)),sum(j*l for (i,j),l in zip(a,L))) for a in E]
    return max(r*x+t*y for x,y in B)-r*min(x for x,y in B)-t*min(y for x,y in B)

def cols(E,i):
    Z=defaultdict(list)
    for h,a in enumerate(E):Z[a[:i]+a[i+1:]].append(h)
    return Z.values()

def matrix(E,L,V):
    A=[]
    for i,m in enumerate(V):
        for h in cols(E,i):
            for u,v in tri(m-1):
                row=[0]*len(E)
                for j in h:
                    x,y=E[j][i];row[j]=comb(x,u)*comb(y,v)
                A.append(row)
    return A

def check(L,M,r,t,B,V,c):
    span=list(product(range(M+1),repeat=2))
    D=[(x,y) for x in range(B//r+1) for y in range(B//t+1) if r*x+t*y<=B]
    Q=list(product(span,repeat=len(L)))
    bins=defaultdict(list)
    for a in Q:
        x=sum(i*l for (i,j),l in zip(a,L))
        y=sum(j*l for (i,j),l in zip(a,L))
        for u,v in D:bins[x-u,y-v].append(a)
    R=[0]*len(L)
    U=(2*sum(l*l*m*m for l,m in zip(L,V))*r*t)
    for E in bins.values():
        W=wt(E,L,r,t);assert W<=B
        for i in range(len(L)):R[i]+=len(cols(E,i))
        if len(E)<95:
            rank=len(basis(matrix(E,L,V)))
            if rank<len(E):
                c['positive']+=1
                assert U<=4*W**2
                c['tight']+=int(U==4*W**2)
            else:c['zero']+=1
    assert sum(map(len,bins.values()))==len(D)*len(Q)
    for i,l in enumerate(L):
        assert R[i]==len(span)**(len(L)-1)*len({(l*x-a,l*y-b) for x,y in span for a,b in D})
        assert R[i]*(M+1)**2<=len(Q)*(l*M+B//r+1)*(l*M+B//t+1)
    c['systems']+=1

def finite(c):
    for L in [(1,1),(1,2),(2,3),(1,2,3),(1,3,5,7)]:
        for r,t in [(1,1),(2,3),(3,2)]:
            for mult in [4,17,64]:
                V=[(i+1)*mult for i in range(len(L))]
                U=sum(l*l*m*m for l,m in zip(L,V))
                R=r*t*U
                B=1
                while (16*B)**2<19**2*R:B+=1
                M=5*B
                n=sum((B-r*i)//t+1 for i in range(B//r+1))
                cost=sum(comb(m+1,2)*(l*M+B//r+1)*(l*M+B//t+1) for l,m in zip(L,V))
                if n*(M+1)**2>cost:c['bound']+=1
                assert (n*(M+1)**2<=cost) or R<=2*B**2

def main():
    c=Counter()
    for L,M in [((1,1),2),((1,2),2),((1,2,3),1),((2,3),2)]:
        for r,t in [(1,1),(2,1)]:
            for B in range(1,7):
                for m in [1,2]:check(L,M,r,t,B,[m]*len(L),c)
    finite(c)
    print(c)

if __name__=="__main__":main()
