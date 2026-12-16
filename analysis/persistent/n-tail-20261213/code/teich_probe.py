#!/usr/bin/env python3
"""Here: OPENBLAS_NUM_THREADS=1 python3 -I -B code/teich_probe.py"""
from math import comb
import numpy as np
def data(S,L,w,r,t,d,mod):
    R=r+w
    mat=np.zeros((t*(t+1)//2, S*L*((r+1)*(w+1)+w*(w+1)//2)),dtype=np.int64)
    index=[];col=0
    def column(q,u,a):
        return np.array([sum((-1)**(q-i)*comb(q,i)*pow(a,d*i+u,mod)*comb(d*i+u,j) for i in range(q+1))%mod for j in range(t)],dtype=np.int64)
    X=[[column(q,u,9) for q in range(R+1)] for u in range(L)]
    Y=[[column(q,u,25) for q in range(R+1)] for u in range(S+L-1)]
    ij=np.triu_indices(t)
    for k in range(r,R+1):
        for l in range(k+1):
            for u in range(L):
                for s in range(S):
                    v=s+L-1-u
                    mat[:,col]=(X[u][l][ij[0]]*Y[v][k-l][t-1-ij[1]])%mod
                    index.append((u,v,l,k-l))
                    col+=1
    V=np.array([(-1)**(l+j) if u==0 and v==L-1 else 0 for u,v,l,j in index],dtype=np.int64)
    return np.vstack((mat,V)),index
def pivots(J,mod):
    A=J.copy()
    c=0
    heads=[]
    for i in range(len(A)):
        j=np.nonzero(A[i,c:]%mod)[0]
        if not j.size:continue
        if j[0]:A[:,[c,c+j[0]]]=A[:,[c+j[0],c]]
        heads.append(i)
        A[i,c:]=(A[i,c:]%mod)*pow(int(A[i,c]),-1,mod)%mod
        A[i+1:,c:]=(A[i+1:,c:]-np.outer(A[i+1:,c]%mod,A[i,c:]))%mod
        c+=1
    return heads
if __name__=="__main__":
    for S,L,w,r in [(2,3,3,4),(2,3,3,5),(2,4,3,4),(2,4,3,6),(3,3,4,8),(3,4,3,10),(4,4,3,12)]:
        t=r+S*(w+L)+1
        A,I=data(S,L,w,r,t,15,65537)
        k=pivots(A,65537)
        good=int(k[-1]==A.shape[0]-1)
        print(S,L,w,r,t,A.shape,len(k)-good,good,flush=True)
