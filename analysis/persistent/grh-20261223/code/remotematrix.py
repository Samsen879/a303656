"""Here: OPENBLAS_NUM_THREADS=1 python3 -I -B code/remotematrix.py | cmp - code/receipts/remotematrix.txt
Floating-point test of the off-diagonal reconstruction; no spectral data read.
"""
import numpy as np
def test():
    total=ok=0
    for j in range(1,146):
        n=8*j+9
        pos=np.arange(n)
        if j%2:pos=np.cumsum((17*pos+11*j)%19+1)
        dist=pos[:,None]-pos
        for sign in (-1,1):
            q=np.arange(int(pos[-1])+1)
            row=0.001*sign*np.cosh(q*6.0/pos[-1])
            for k in range(j):
                row+=np.cos((k+1)*(0.2+j*0.00017)*q)*((-1.0)**(k+j)/(1+k))
            A=row[np.abs(dist)]
            v=A[0,0]
            # A small sum of arbitrary signed atoms spread over all frequencies
            # plus a constant perturbation. Both signs occur.
            E=1e-7*(np.cos(.71*dist)-.25*np.sin(.071*dist)**2)
            Z=A+E
            np.fill_diagonal(Z,0)
            off=np.linalg.eigvalsh(Z)[n//2]
            assert abs(off+v)<8e-7
            ok+=int(abs(off+v)<1e-7)
            total+=1
    print('median checks',total,'within 1e-7',ok)
    print('PASS')
if __name__=='__main__':test()
