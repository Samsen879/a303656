"""Independent 7-digit lift and exact certificate of the native 5^60000 kernel."""
from fractions import Fraction as F
from hashlib import sha256
import json
from itertools import combinations

C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*(127*103*131*151+1)//2
DEPTH,SHIFT,B=60000,41000,18981

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def determinant(a):
    x,y,z=a
    return (x[0]*(y[1]*z[2]-y[2]*z[1])
            -x[1]*(y[0]*z[2]-y[2]*z[0])
            +x[2]*(y[0]*z[1]-y[1]*z[0]))

def search_reduce(A,values):
    # This numerical search is not an acceptance test.
    k=1
    while k<3:
        orth=[]
        lengths=[]
        mu=[]
        shift=max(0,max(abs(t).bit_length() for row in A for t in row)-50)
        for row in A:
            w=[float(t>>shift) for t in row]
            cs=[dot(w,u)/l for u,l in zip(orth,lengths)]
            v=[w[j]-sum(x*u[j] for x,u in zip(cs,orth)) for j in range(3)]
            orth.append(v)
            lengths.append(dot(v,v))
            mu.append(cs)
        assert min(lengths)>0
        for j in range(k-1,-1,-1):
            q=int(round(mu[k][j]))
            A[k]=[x-q*y for x,y in zip(A[k],A[j])]
            values[k]-=q*values[j]
            for i in range(j):
                mu[k][i]-=q*mu[j][i]
            mu[k][j]-=q
        if lengths[k]>=(0.8-mu[k][k-1]**2)*lengths[k-1]:
            k+=1
        else:
            A[k],A[k-1]=A[k-1],A[k]
            values[k],values[k-1]=values[k-1],values[k]
            k=max(1,k-1)

def main():
    modulus=5**DEPTH
    a,b,c=(pow(3,e,modulus) for e in (C,K+U,K))
    u,v=(a-b)%modulus,(a-c)%modulus
    g=[u*u%modulus,u*v%modulus,v*v%modulus]
    assert g[-1]%5 and 2*B+2<SHIFT and DEPTH<U//2
    A=[[int(i==j) for j in range(3)] for i in range(3)]
    values=g[:]
    for d in range(0,DEPTH,7):
        m=5**min(7,DEPTH-d)
        k=next(i for i,s in enumerate(values) if s%5)
        inv=pow(values[k],-1,m)
        for j in range(3):
            if j==k:
                continue
            q=values[j]*inv%m
            A[j]=[x-q*y for x,y in zip(A[j],A[k])]
            values[j],r=divmod(values[j]-q*values[k],m)
            assert r==0
        A[k]=[m*x for x in A[k]]
        search_reduce(A,values)
    assert all(dot(row,g)%modulus==0 for row in A)
    assert abs(determinant(A))==modulus
    # Use exact cofactors, independently of the upstream Gauss-Jordan routine.
    D=[[x//(1<<SHIFT) for x in col] for col in zip(*A)]
    det=determinant(D)
    def minor(i,j):
        a,b=[r for r in range(3) if r!=i]
        c,d=[s for s in range(3) if s!=j]
        return D[a][c]*D[b][d]-D[a][d]*D[b][c]
    inverse=[[F((-1)**(i+j)*minor(j,i),det) for j in range(3)] for i in range(3)]
    assert all(dot(D[i],col)==int(i==j) for i in range(3) for j,col in enumerate(zip(*inverse)))
    norm=max(sum(map(abs,row)) for row in inverse)
    assert 0<norm<F(1,2**1000) and norm/(1-3*norm)<1
    exact='\n'.join(' '.join(format(x,'x') for x in row) for row in A)
    print(json.dumps(dict(depth=DEPTH,shift=SHIFT,digit_block=7,abs_det='5^60000',
                          exact_members=3,short_bound='2^41000',
                          bits=[max(abs(x).bit_length() for x in row) for row in A],
                          basis_hex_sha256=sha256(exact.encode()).hexdigest(),
                          inverse_bound='2^-1000'),sort_keys=True))

if __name__=='__main__':
    main()
