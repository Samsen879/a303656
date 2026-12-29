"""Here: OPENBLAS_NUM_THREADS=1 python3 -I -B code/shiftsim.py | cmp - code/receipts/shiftsim.txt
Numerical test of simultaneous projection, spectrum distinct from arithmetic data.
"""
import numpy as np
def loops():
    rows=checks=cases=0;costs=0
    rng=np.random.default_rng(303656)
    for k in range(2,18):
        for u in (1,2,4):
            n=2*k*(1+u);dim=n-2*k
            J=np.arange(n)
            low=rng.uniform(-np.pi,np.pi,k)
            high=rng.uniform(-np.pi,np.pi,4*k)
            AT=np.cos((J[:,None]-J)*low[:,None,None])
            AH=np.cos((J[:,None]-J)*high[:,None,None])
            simple=0
            xx=[];dots=[]
            for a in range(8):
                # signed sensor and positive majorant
                z=rng.random(k);z[rng.random(k)<.4]=0
                w=rng.random(4*k)*1e-11
                Z=np.einsum('a,aij->ij',z,AT)+np.einsum('a,aij->ij',w,AH)
                X=np.einsum('a,aij->ij',rng.uniform(-1,1,k)*z,AT)+np.einsum('a,aij->ij',rng.uniform(-1,1,4*k)*w,AH)
                simple+=Z
                dots.append(X[0,0]);xx.append(X[0,1:])
            # No diagonal entered in the choice of the weights.
            np.fill_diagonal(simple,0)
            y,A=np.linalg.eigh(simple)
            C=A[:,:dim]@A[:,:dim].T/dim
            weights=np.array([2*np.trace(C,j) for j in range(1,n)])
            assert np.dot(weights,weights)<=2/u+1e-10
            assert np.max(np.abs(weights))<=2/u+1e-10
            recovered=-np.array(xx)@weights
            assert np.max(np.abs(recovered-np.array(dots)))<1e-7
            # Simulate a mixture of one-charge diagonal and ordered cross terms.
            L=rng.random(8)
            A=rng.random((8,8));A=A+A.T;np.fill_diagonal(A,0)
            def price(x):return L@x+x@A@x
            assert abs(price(recovered)-price(np.array(dots)))<1e-6
            checks+=8;costs+=1;rows+=n;cases+=1
    print('shift families dimension sum recovered prices',cases,rows,checks,costs)
if __name__=='__main__':
    loops();print('PASS')
