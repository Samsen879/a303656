#!/usr/bin/env python3
"""Here: OPENBLAS_NUM_THREADS=1 python3 -I -B code/arch_pack.py   # NumPy (diagnostics only)."""
from collections import Counter
from math import gcd
import numpy as np

def test_angles(st, q, idx, shape):
    units=np.array([k for k in range(q) if gcd(q,k)==1])
    # One row per primitive embedding.  The test deliberately allows
    # independent radius/argument choices in each row.
    N=len(units)
    n=len(idx)
    A=q/N
    angles=(units[:,None]*idx[None,:]%q)*(2*np.pi/q)
    if shape==0:
        t=np.full((N,1),.25)
        phi=units[:,None]*.25
    elif shape==1:
        t=np.ones((N,1))
        phi=angles[:,0:1]+1e-8
    elif shape==2:
        t=np.full((N,1),1-1e-10)
        phi=np.diag(angles[:,np.arange(N)%n])[:,None]
    elif shape==3:
        t=1/(1+units[:,None])
        phi=np.ones((N,1))
    else:
        t=np.ones((N,1))
        phi=np.full((N,1),np.pi/q)
    Z=np.exp(1j*(angles-phi))
    C=Z.real
    M=np.log(np.abs(Z-t))/t
    assert np.isfinite(M).all()
    assert M.max()<1.00001
    st['systems']+=1
    # All but the largest entry of each row.
    L=np.sort(np.abs(M),axis=1)[:,::-1]
    assert (L[:,1:]**2).sum()/N<=(4+32*np.sqrt(A))*n
    for u in [2,3,5,6,8,10,15,20]:
        k=(M< -u).sum(axis=1)
        assert (k*(k-1)).sum()/N<=n*(n-1)*A*np.exp(-u/2)+1e-7
        st['tail inequalities']+=1
    # Cauchy vs pair differences and Gram bounds for a subset of columns.
    J=np.arange(n)
    if n>=5:J=J[1:]
    s=J.size
    D=C[:,J]
    D=D-D.mean(axis=1)[:,None]
    corr=-(M[:,J]*D).sum()/N
    var=(D**2).sum()/N
    assert corr>=(var/4)-1e-8
    assert var>=(s-np.sqrt(2*A*s))/2-A-1e-7
    # Monotone extension to the full q Fourier system also works
    # for non-odd q and leaves any repeated doubled frequencies.
    v=np.cos(np.arange(s)+q)
    assert ((D@v)**2).sum()<=N*A*(v@v)+1e-5
    # The projector onto the low leverage coordinates, determined
    # numerically by a singular-value threshold.
    _,w,V=np.linalg.svd(M,full_matrices=False)
    k=int(np.count_nonzero(w>1e-9))
    lev=(V[:k]**2).sum(axis=0)
    keep=lev<=.5
    assert keep.sum()>=n-2*k
    if keep.any():
        assert np.all(np.max(M[:,keep]**2,axis=1)<=.5*(M**2).sum(axis=1)+1e-6)
        assert (M[:,keep]**2).sum()<=2*(L[:,1:]**2).sum()+1e-5
        st['leverage reductions']+=1
    # Small smooth bases and a product of many distinct primes.
    if A<=2:assert 1152*(4+32*np.sqrt(A))*A<120000
    st['row evaluations']+=N

def extra(st):
    # Rational leverage check in the low rank situation, including
    # very large spikes in some columns.  Rows are orthogonal.
    for k in range(1,24):
        n=10*k
        X=[[0]*n for _ in range(k)]
        for j,row in enumerate(X):
            for t in range(10):row[10*j+t]=1
            if j%2==0:row[10*j]=10**12
        norms=[sum(x*x for x in row) for row in X]
        J=[i for i in range(n) if 2*X[i//10][i]**2<=norms[i//10]]
        assert len(J)>=n-2*k
        for a in range(7):
            row=[(i//10-a)*X[i//10][i] for i in range(n)]
            U=sum(x*x for x in row)
            assert sum(row[i]**2 for i in J)<=2*(U-max(x*x for x in row))
            st['exact leverages']+=1

if __name__=='__main__':
    assert __debug__
    st=Counter()
    for q in (3,5,7,9,15,16,25,27,30,45,75,105,125,135,150,210,225,243,375):
        for idx in (np.arange(q),np.arange(q)[::2]):
            for shape in range(5):test_angles(st,q,idx,shape)
    extra(st)
    print(st)
