"""Independent full seven-variable mod-11 tangent and mod-121 lift audit.

Inputs are the four E4/D8 tuples in the R5 public-data replay.  No lifted
candidate or elimination code is imported. Polynomial coefficients ascend.
"""
from itertools import product
import json
from pathlib import Path

P = 11
a = (1,5,25,125)
b = (9,81,1,729)
k = (1740,1722,1688,1362)

SEEDS = [
  dict(id=1, roots=[[2,6,8,0,10],[6,3,1,2,1],[5,3,3,10,10],[9,7,6,2,2]], A=[10,1,10,7,5,4,0,1,5], B=[10,1,5,6,4,5,0,3,9], C=[4,1,8,1,0,9,10,10,10]),
  dict(id=2, roots=[[2,4,8,8,9],[6,8,0,5,9],[5,10,0,10,2],[9,5,8,9,4]], A=[10,5,2,6,0,3,0,8,9], B=[10,0,4,0,5,4,10,7,3], C=[4,0,7,5,2,2,3,7,7]),
  dict(id=4, roots=[[2,4,6,10,9],[6,8,8,10,8],[5,10,0,8,1],[9,8,2,0,4]], A=[10,7,5,0,8,4,7], B=[10,8,1,4,1,3,1,5,7], C=[4,1,5,5,9,2,1,4]),
  dict(id=7, roots=[[2,8,0,10,5],[6,9,1,1,9],[5,7,9,3,8],[9,3,0,10,7]], A=[10,4,5,2,2,4,5,6,3], B=[10,8,10,5,2,6,10,6,9], C=[4,0,1,4,3,9,10,2,7]),
]

def conv(f,g):
    h=[0]*(len(f)+len(g)-1)
    for j,x in enumerate(f):
        for n,y in enumerate(g): h[j+n]+=x*y
    return h

def sub(f,g):
    h=[0]*max(len(f),len(g))
    for j,x in enumerate(f):h[j]+=x
    for j,x in enumerate(g):h[j]-=x
    return h

def residual(data):
    A,B,C,ys=data
    out=[]
    for i,y in enumerate(ys):
        F=A[:];G=B[:];F[0]-=a[i];G[0]-=b[i]
        h=sub(sub(conv(F,G),conv(C,C)),conv(y,y))
        out.append((h+[0]*17)[:17])
    return out

def matrix(data):
    """64 x 40 matrix for odd (degree 3/7) variations.

    Column ordering: 4 roots (four coefficients each), then A,B,C
    (eight coefficients each). Row (i,j) is coefficient of s^j.
    """
    A,B,C,ys=data
    M=[[0]*40 for _ in range(64)]
    for i,y in enumerate(ys):
        for j in range(4):
            for d,v in enumerate(y): M[16*i+j+d][4*i+j]-=2*v
        for j in range(8):
            for d,v in enumerate(B): M[16*i+j+d][16+j]+=v
            M[16*i+j][16+j]-=b[i]
            for d,v in enumerate(A): M[16*i+j+d][24+j]+=v
            M[16*i+j][24+j]-=a[i]
            for d,v in enumerate(C): M[16*i+j+d][32+j]-=2*v
    return [[v%P for v in row] for row in M]

def rref(M,rhs=None):
    A=[row[:]+([] if rhs is None else [rhs[i]%P]) for i,row in enumerate(M)]
    n=len(M[0]);piv=[];U=[[int(i==j) for j in range(len(M))] for i in range(len(M))]
    for j in range(n):
        h=next((h for h in range(len(piv),len(A)) if A[h][j]),None)
        if h is None:continue
        r=len(piv);A[r],A[h]=A[h],A[r];U[r],U[h]=U[h],U[r]
        z=pow(A[r][j],-1,P)
        A[r]=[v*z%P for v in A[r]];U[r]=[v*z%P for v in U[r]]
        for h in range(len(A)):
            if h!=r and A[h][j]:
                z=A[h][j];A[h]=[(u-z*v)%P for u,v in zip(A[h],A[r])];U[h]=[(u-z*v)%P for u,v in zip(U[h],U[r])]
        piv.append(j)
    kernel=[]
    for j in range(n):
        if j in piv:continue
        x=[0]*n;x[j]=1
        for h,col in enumerate(piv):x[col]=-A[h][j]%P
        kernel.append(x)
    bad=next((h for h in range(len(piv),len(A)) if rhs is not None and A[h][-1]),None)
    return piv,kernel,None if bad is None else (U[bad],A[bad][-1])

def dot(a,b):return sum(x*y for x,y in zip(a,b))%P

def run():
    results=[]
    for seed in SEEDS:
      for scale,sign in product((1,2),(-1,1)):
        arrays=[seed['A'],seed['B'],seed['C']]+seed['roots']
        arrays=[[c*pow(scale,j,P)%P for j,c in enumerate(f)] for f in arrays]
        arrays[6]=[c*sign%P for c in arrays[6]]
        for f,c in zip(arrays,(450,7578,609,*k[:3],sign*k[3])):f[0]=c
        A,B,C,*ys=arrays;data=(A,B,C,ys)
        rs=residual(data)
        assert all(x%P==0 for row in rs for x in row)
        assert all(row[0]==0 for row in rs)
        M=matrix(data)
        piv,kernel,_=rref(M)
        deriv=[]
        for f,cap in zip(ys+[A,B,C],[4]*4+[8]*3):
            deriv+=([j*f[j]%P for j in range(1,len(f))]+[0]*cap)[:cap]
        assert len(deriv)==40 and any(deriv)
        assert all(dot(row,deriv)==0 for row in M)
        # Multiplying an odd tangent by s gives exactly the ordinary
        # anchored tangent.  RHS is the seed residual/11, omitting constants.
        rhs=[-row[j]//P%P for row in rs for j in range(1,17)]
        _,_,bad=rref(M,rhs)
        expected_dim=2 if seed['id']==4 else 1
        assert len(kernel)==expected_dim
        assert (bad is None)==(seed['id']==4)
        rec=dict(seed_id=seed['id'],scale=scale,sign=sign,odd_rank=len(piv),odd_kernel_dimension=len(kernel),mod121_lift_possible=bad is None)
        if bad:
            left,value=bad
            assert all(dot(left,col)==0 for col in zip(*M))
            assert dot(left,rhs)==value!=0
            rec['certificate']={'left_nonzero':[(i,v) for i,v in enumerate(left) if v],'rhs_value':value,'row_index':'16*i+j-1 = row i coefficient s^j, 1<=j<=16'}
        results.append(rec)
    path=Path(__file__).with_name('quadratic_descent_certificates.json')
    path.write_text(json.dumps(results,indent=2)+'\n')
    for r in results: print({k:v for k,v in r.items() if k!='certificate'})
    print('PASS: all 16 odd tangents audited; 12 classes have no mod121 anchored lift.')

if __name__=='__main__':run()
