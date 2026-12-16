#!/usr/bin/env python3
"""Here: OPENBLAS_NUM_THREADS=1 python3 -I -B code/row_collisions.py"""
from collections import Counter,defaultdict
from itertools import permutations
from math import gcd, isqrt, prod
from random import Random
from scipy.optimize import linear_sum_assignment
from numpy import array
rng=Random(654321)
cnt=Counter()
def dual(a):
    """Integer maximum transversal dual from longest paths."""
    n=len(a)
    order=list(map(int,linear_sum_assignment(-array(a,dtype=int))[1]))
    x=[0]*n
    for _ in range(n):
        x=[max(x[k]+a[i][j]-a[k][j] for k,j in enumerate(order)) for i in range(n)]
    y=[0]*n
    for k,j in enumerate(order):y[j]=a[k][j]-x[k]
    assert all(x[i]+y[j]>=v for i,row in enumerate(a) for j,v in enumerate(row))
    assert sum(x)+sum(y)==sum(row[j] for j,row in zip(order,a))
    if n<=6:
        assert sum(x)+sum(y)==max(sum(row[j] for j,row in zip(o,a)) for o in permutations(range(n)))
        cnt["brute"]+=1
    return x,y
def norm(a):
    x,y=dual([[-v for v in row] for row in a])
    b=[[v+x[i]+y[j] for j,v in enumerate(row)] for i,row in enumerate(a)]
    assert min(map(min,b))>=0
    u,v=dual(b)
    m=min(u)
    return b,[h-m for h in u],[h+m for h in v]
def div(d):
    return [x for x in range(1,d+1) if d%x==0]
def lm(s,d):
    b=isqrt(d)
    return min([d]+[max(y,min(s*y%d,-s*y%d)) for y in range(1,b+1)])
def rank(rows,p=1000000007):
    V={}
    for x in rows:
        for i,y in V.items():
            m=x[i]
            if m:x=[(a-b*m)%p for a,b in zip(x,y)]
        for i,a in enumerate(x):
            if a:
                m=pow(a,-1,p);V[i]=[a*m%p for a in x];break
    return len(V)
def sub(x,y):return (x[0]-y[0],x[1]-y[1])
def project(x,s,d):return (x[0]+s*x[1])%d
def size(v):return max(abs(t) for t in v)
def near(x,g):
    return tuple((2*t+g)//(2*g) for t in x)
def matrix(a):
    p=1000000007
    return [[pow(9,u,p)*pow(25,v,p)%p for u,v in row] for row in a]
def test(d,a):
    a=[row[:len(a)] for row in a]
    n=len(a);I=range(n)
    mat=matrix(a)
    if rank(mat)<n:return
    cnt["cases"]+=1
    m,x,y=norm([[h[0] for h in row] for row in a])
    q,u,v=norm([[h[1] for h in row] for row in a])
    A=[x[i]+u[i] for i in I];B=[y[j]+v[j] for j in I];W=sum(A)+sum(B)
    j0=min(I,key=lambda j:B[j])
    z=[[(m[i][j]-m[i][j0],q[i][j]-q[i][j0]) for j in I] for i in I]
    assert rank(matrix(z))==n
    assert all(size(z[i][j])<=A[i]+B[j] for i in I for j in I)
    cnt["W<=d"]+=W<=d
    g_edges=defaultdict(lambda:defaultdict(list))
    complete=0
    for s in range(d):
        h=defaultdict(list)
        for i,row in enumerate(z):h[tuple(project(r,s,d) for r in row)].append(i)
        assert all(tuple((project(a[i][j],s,d)-project(a[i][j0],s,d))%d for j in I)==
                   tuple((project(a[k][j],s,d)-project(a[k][j0],s,d))%d for j in I)
                   for L in h.values() for i,k in zip(L,L[1:]))
        complete+=n-len(h)
        for L0 in h.values():
            for i,k in zip(L0,L0[1:]):
                g=gcd(d,*(t for j in I for t in sub(z[i][j],z[k][j])))
                g_edges[g][s].append((i,k))
    cnt["collisions"]+=complete
    total=0
    for g,E in g_edges.items():
        D=d//g;ls=div(D)
        assert 1 in ls
        cnt["reduced"]+=1<g<d
        Z=[[near(h,g) for h in row] for row in z]
        r=[2*h/g for h in A];c=[2*h/g for h in B]
        P=2*W/g
        assert all(size(Z[i][j])<=r[i]+c[j]+1e-10 for i in I for j in I)
        if D==1:
            cnt["universal"]+=len(E)
            assert sum(map(len,E.values()))<=d*8*P
            total+=sum(map(len,E.values()));continue
        graph={}
        for s,edges in E.items():
            if len(graph.get(s%D,[]))<len(edges):graph[s%D]=edges
        chosen={pair:s for s,L0 in graph.items() for pair in L0}
        assert len(chosen)==sum(map(len,graph.values()))
        total+=sum(map(len,E.values()))
        assert sum(map(len,E.values()))<=g*len(chosen)
        for (i,k),s in chosen.items():
            for j in I:
                a0,b0=sub(Z[i][j],Z[k][j])
                assert sub(z[i][j],z[k][j])==(g*a0,g*b0)
                assert (a0+s*b0)%D==0
        # Test the geometric lemmas even when the proof's bounds are large.
        lam=min(lm(s,D) for s in graph);R=lam/5
        for L in [R,lam/8]:
            light=[i for i in I if r[i]<=L]
            C=[j for j in I if c[j]<=L]
            R0=[]
            for i in light:
                if rank([[mat[k][j] for j in C] for k in R0+[i]])>len(R0):R0.append(i)
            assert n-len(R0)<=P/L+1e-10
            assert not any(i in R0 and k in R0 for i,k in chosen)
            for i in set(I)-set(R0):
                S={k:s for (l,k),s in chosen.items() if l==i and k in R0}
                S.update({l:s for (l,k),s in chosen.items() if k==i and l in R0})
                if len(S)<2:continue
                cnt["light fans"]+=1
                assert len(S)==len(set(S.values()))
                k=next(iter(S))
                slots=defaultdict(list)
                for j in C:slots[sub(Z[i][j],Z[k][j])].append(j)
                assert len(S)<=len(slots)
                for h in S:
                    for J in slots.values():assert len({sub(Z[i][j],Z[h][j]) for j in J})==1
                j=next(j for j in C if len({Z[k][j] for k in S})>1)
                for k,s in S.items():
                    f=gcd(D,*sub(Z[i][j],Z[k][j]))
                    assert min(lm(t,f) for t in S.values())<=4*L
        near_edges=defaultdict(dict)
        for (i,k),s in chosen.items():near_edges[i][k]=near_edges[k][i]=s
        for i in I:
            for k in range(i):
                mids=near_edges[i].keys()&near_edges[k].keys()
                m0=[]
                H=max((size(sub(Z[x][j],Z[l][j])) for x in (i,k) for l in mids for j in I),default=0)
                for l in mids:
                    s,t=near_edges[i][l],near_edges[k][l]
                    f=gcd(D,s-t)
                    if D//f*lm(s,f)>2*H:
                        m0.append(l)
                    else:cnt["close"]+=1
                if not m0:continue
                cnt["far"]+=len(m0)
                J=defaultdict(list)
                for j in I:J[sub(Z[i][j],Z[k][j])].append(j)
                assert len(J)>=len(m0)
                for l in m0:
                    for a0 in J.values():assert len({sub(Z[i][j],Z[l][j]) for j in a0})==1
    assert total==complete
def main():
    for d in [3,5,9,15,25,27,45,75,81,125,135,225,243]:
        for n in [3,5,7,11]:
            for h in [1,isqrt(d),d]:
                for typ in range(4):
                    if typ==0:
                        a=[[(rng.randrange(-h,h+1),rng.randrange(-h,h+1)) for _ in range(n)] for _ in range(n)]
                    elif typ==1:
                        w=[(rng.randrange(h+1),rng.randrange(h+1)) for _ in range(n)]
                        a=[[(i*x,i*y) for i in range(n)] for x,y in w]
                    elif typ==2:
                        u=[(rng.randrange(h+1),rng.randrange(h+1)) for _ in range(n)]
                        a=[u]
                        for s in rng.sample(range(d),min(d,n-1)):
                            a.append([min(((x+(s*q)%d-d*k,y-q) for q in range(-isqrt(d),isqrt(d)+1)
                                           for k in range(-1,3)),key=size) for x,y in u])
                    else:
                        w=[rng.choice(div(d)) for i in range(n)]
                        a=[[(w[i],0) if i==j else (0,0) for j in range(n)] for i in range(n)]
                    test(d,a)
    # Many light independent rows, one large row.
    for d in [243,625,729,2025,3125]:
        test(d,[[(j,k*j) for j in range(5)] for k in [0,1,-1,2,d//3]])
    for d in [3125,6561,15625]:
        s=isqrt(d)
        if gcd(s,d)==1:s+=1
        # Two different prescribed residues for the last row.
        z=(-s%d,1)
        test(d,[[(0,0)]*5,[(0,0)]*3+[(1,0)]*2,
                [(int(i==1),0) for i in range(5)],[(int(i==3),0) for i in range(5)],
                [(0,0),(d,d),(d,d),z,z]])
    print(dict(cnt))
if __name__=="__main__":main()
