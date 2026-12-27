# Replay: python3 -I -B -S code/block_index.py
from math import comb, factorial, prod
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from hankel_box import det

def interp(values):
    # Values at 0,...,d.
    out=[0]*len(values)
    g=[1]
    for k in range(len(out)):
        c,r=divmod(values[0],factorial(k))
        assert not r
        for j,x in enumerate(g):out[j]+=c*x
        g=[y-k*x for x,y in zip(g+[0],[0]+g)]
        values=[x-y for x,y in zip(values[1:],values)]
    return out

def ord_at(v,z):
    return next(k for k in range(len(v))
                if sum(v[j]*comb(j,k)*z**(j-k) for j in range(k,len(v))))

def matrix(d,i):
    c=len(d)
    W=c*(c+1)-1
    box=[u for u in product(*(range(1 if j==i else W*r+1) for j,r in enumerate(d)))
         if sum(F(x,r) for x,r in zip(u,d))<=W]
    ix={u:j for j,u in enumerate(box)}
    def choose(u):
        j=next((j for j,r in enumerate(d) if u[j]>=(c+1)*r),i)
        v=tuple(x-int(k==j and i!=j)*(c+1)*d[k] for k,x in enumerate(u))
        return j,v
    Z=[choose(u) for u in box]
    assert len(Z)<= (c*(c+1))**(c-1)*prod(r for j,r in enumerate(d) if j!=i)
    for j,v in Z:
        assert tuple(x+(k!=i)*d[k] for k,x in enumerate(v)) in ix
        assert tuple(x+(k==j and i!=j)*(c+1)*d[k] for k,x in enumerate(v)) in ix
    return ix,Z

def check(P,d,roots,C):
    c=len(P)
    for i in range(c):
        ix,Z=matrix(d,i)
        R=len(ix)
        def evaluate(z,t):
            A=[[0]*R for _ in Z]
            for h,(j,v) in enumerate(Z):
                for u,w in P[j].items():
                    key=tuple(x+(k!=i)*u[k] for k,x in enumerate(v))
                    A[h][ix[key]]+=w*z**u[i]
                A[h][h]+=t*z**((j==i)*(c+1)*d[i])
            return det(A)
        T=[interp([evaluate(z,t) for t in range(R+1)])
           for z in range(R*(c+1)*d[i]+1)]
        for z,row in enumerate(T):
            assert row[-1]==z**(sum(i==j for j,v in Z)*(c+1)*d[i])
        k=next(j for j in range(R+1) if any(r[j] for r in T))
        P0=interp([r[k] for r in T])
        assert any(P0)
        M=Counter()
        for root,h in roots:
            M[root[i]]+=h
        for z,h in M.items():
            assert ord_at(P0,z)>=h
            C['roots']+=1
        C['perturbed']+=k>0
        C['matrices']+=1
        C['max_size']=max(C['max_size'],R)

def examples(C):
    for a in (1,2,3):
        for z in (0,1,3):
            check([{(k,):comb(a,k)*(-z)**(a-k) for k in range(a+1)}],
                  [a],[((z,),a)],C)
    # Two transversal points, sharing an x coordinate.
    check([{(1,0):1,(0,0):-9},{(0,2):1,(0,1):-6,(0,0):5}],
          [1,2],[((9,1),1),((9,5),1)],C)
    # A double point at (1,1).
    check([{(1,0):1,(0,1):-1},{(1,1):1,(1,0):-1,(0,1):-1,(0,0):1}],
          [1,1],[((1,1),2)],C)
    # A local complete intersection of length four.
    check([{(2,0):1,(1,0):-2,(0,0):1},{(0,2):1,(0,1):-4,(0,0):4}],
          [2,2],[((1,2),4)],C)
    # Both equations share the line X=0. The point (1,1) is isolated.
    check([{(2,0):1,(1,0):-1},{(1,1):1,(1,0):-1}],
          [2,1],[((1,1),1)],C)
    for d in [(1,1,1),(1,2,3),(2,2,2),(1,1,1,1)]:
        for i in range(len(d)):
            matrix(d,i)
            C['boxes']+=1

def param(C):
    for m in range(2,101):
        for c in range(1,m+1):
            for delta in (F(1,3),F(1,32),F(1,10000)):
                a=(c+1)*(c*(c+1))**(c-1)*(c/delta)**c
                assert a<=(2*m**3/delta)**c
                C['scales']+=1
    for d in [(3,4),(2,3,5),(4,5,6),(1,2,3,4)]:
        for t in (F(1,4),F(1,2),F(1,3),F(1)):
            count=sum(sum(F(i,e) for i,e in zip(v,d))<t
                      for v in product(*(range(e+1) for e in d)))
            assert count>=prod(d)*(t/len(d))**len(d)
            C['lengths']+=1

if __name__=='__main__':
    C=Counter()
    examples(C)
    param(C)
    print(C)

def ranks(C):
    # All subspaces over F_2 for 2,4,6 coordinates, using row echelon bases.
    from itertools import combinations
    for m in [2,4,6]:
        k=m//2
        exponents=[k-1-i//2 for i in range(m)]
        for r in range(m):
            c=m-r
            for piv in combinations(range(m),r):
                pos=[(i,j) for i,p in enumerate(piv) for j in range(p+1,m) if j not in piv]
                for mask in range(1<<len(pos)):
                    cols=[0]*m
                    for i,j in enumerate(piv):cols[j]=1<<i
                    for a,(i,j) in enumerate(pos):cols[j]|=((mask>>a)&1)<<i
                    def rank(idx):
                        coords={0}
                        for j in idx:coords.update({x^cols[j] for x in coords})
                        return len(coords).bit_length()-1
                    spread=sum(rank(range(j))+rank(range(j,m))-r for j in range(2,m,2))
                    values=[sum(exponents[i] for i in s) for s in combinations(range(m),r) if rank(s)==r]
                    assert spread==max(values)-min(values)
                    if 4*spread<c:
                        assert any(rank([i,i+1])<2 and rank([i,i+1])+
                                   rank([j for j in range(m) if j//2!=i//2])==r
                                   for i in range(0,m,2))
                        C['single']+=1
                    C['matroids']+=1
if __name__=='__main__':
    C=Counter()
    ranks(C)
    print(C)
