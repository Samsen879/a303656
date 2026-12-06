"""Conceptual IV obstruction: odd transverse square and quartic mod-1331 gate.

Uses only this directory's independent full 7-variable polynomial identities.
"""
from quadratic_descent import *

def gauss(M,rhs):
    A=[row[:]+[rhs[i]%P] for i,row in enumerate(M)]
    U=[[int(i==j) for j in range(len(M))] for i in range(len(M))]
    n=len(M[0]);piv=[]
    for j in range(n):
        z=next((z for z in range(len(piv),len(A)) if A[z][j]%P),None)
        if z is None:continue
        h=len(piv);A[h],A[z]=A[z],A[h];U[h],U[z]=U[z],U[h]
        inv=pow(A[h][j]%P,-1,P)
        A[h]=[v*inv%P for v in A[h]];U[h]=[v*inv%P for v in U[h]]
        for z in range(len(A)):
            if z!=h and A[z][j]:
                c=A[z][j]
                A[z]=[(u-c*v)%P for u,v in zip(A[z],A[h])]
                U[z]=[(u-c*v)%P for u,v in zip(U[z],U[h])]
        piv.append(j)
    assert not any(row[-1] for row in A[len(piv):])
    x=[0]*n
    for h,j in enumerate(piv):x[j]=A[h][-1]
    basis=[]
    for j in range(n):
        if j in piv:continue
        v=[0]*n;v[j]=1
        for h,c in enumerate(piv):v[c]=-A[h][j]%P
        basis.append(v)
    return x,basis,U[len(piv):]

def unpack(v,constant=False):
    off=1 if constant else 0
    ys=[([0] if off else [])+v[4*i:4*i+4] for i in range(4)]
    A=([0] if off else [])+v[16:24]
    B=([0] if off else [])+v[24:32]
    C=([0] if off else [])+v[32:40]
    return A,B,C,ys

def quadratic(v):
    A,B,C,ys=unpack(v)
    return [sub(sub(conv(A,B),conv(C,C)),conv(y,y))+[0] for y in ys]

def linear(base,change):
    A,B,C,ys=base;AA,BB,CC,zz=change
    out=[]
    for i,(y,z) in enumerate(zip(ys,zz)):
        f=A[:];g=B[:];f[0]-=a[i];g[0]-=b[i]
        out.append(sub(sub(sub(conv(f,BB),[-v for v in conv(g,AA)]),[2*v for v in conv(C,CC)]),[2*v for v in conv(y,z)]))
    return out

def changed(base,x,m):
    A,B,C,ys=base;AA,BB,CC,zz=unpack(x,True)
    rows=[A,B,C]+ys;drows=[AA,BB,CC]+zz
    new=[]
    for f,g in zip(rows,drows):
        new.append([(f[j] if j<len(f) else 0)+m*(g[j] if j<len(g) else 0) for j in range(max(len(f),len(g)))])
    return new[0],new[1],new[2],new[3:]

def main():
    seed=next(x for x in SEEDS if x['id']==4)
    arrays=[seed['A'][:],seed['B'][:],seed['C'][:]]+[y[:] for y in seed['roots']]
    for f,c in zip(arrays,(450,7578,609,*k)):f[0]=c
    base=arrays[0],arrays[1],arrays[2],arrays[3:]
    M=matrix(base);_,kern,_=rref(M)
    deriv=[]
    for f,cap in zip(base[3]+list(base[:3]),[4]*4+[8]*3):
        deriv+=([j*f[j]%P for j in range(1,len(f))]+[0]*cap)[:cap]
    def multiple(v,w):
        j=next(j for j,x in enumerate(w) if x)
        z=v[j]*pow(w[j],-1,P)%P
        return all((x-z*y)%P==0 for x,y in zip(v,w))
    N=next(v for v in kern if not multiple(v,deriv))
    QN=[x%P for row in quadratic(N) for x in (row+[0]*16)[:16]]
    _,_,bad=rref(M,QN)
    assert bad
    ell,c=bad
    assert c and all(dot(ell,col)==0 for col in zip(*M))
    assert dot(ell,QN)==c
    # Cross and derivative squares vanish in the obstruction quotient.
    qd=[x%P for row in quadratic(deriv) for x in (row+[0]*16)[:16]]
    qsum=[x%P for row in quadratic([(x+y)%P for x,y in zip(deriv,N)]) for x in (row+[0]*16)[:16]]
    assert dot(ell,qd)==0
    assert dot(ell,[(x-y-z)%P for x,y,z in zip(qsum,qd,QN)])==0
    print('odd_transverse_certificate',c,'times mu^2 = 0')

    # Independent ordinary E4/D8 lift. Normalize (y0-y1)' to its
    # base integer value, a unit at 11. Include that equation explicitly.
    rhs=[-row[j]//P%P for row in residual(base) for j in range(1,17)]
    norm=[0]*40;norm[0]=1;norm[4]=-1
    JJ=M+[norm];x0,K,left=gauss(JJ,rhs+[0])
    assert len(K)==1
    v=K[0];pb=changed(base,x0,P)
    r0=residual(pb)
    assert all(x%(P*P)==0 for row in r0 for x in row)
    lv=linear(pb,unpack(v,True))
    assert all(x%P==0 for row in lv for x in row)
    # v represents coefficients of polynomials with zero constant.
    # Q(s*v) = s^2 Q(v).
    qv=[[0,0]+row for row in quadratic(v)]
    vectors=[]
    for row0,row1,row2 in zip(r0,lv,qv):
        row1=(row1+[0]*17)[:17];row2=(row2+[0]*17)[:17]
        for j in range(1,17):
            vectors.append([row0[j]//(P*P)%P,row1[j]//P%P,row2[j]%P])
    vectors.append([0,0,0])
    obs=[]
    for lam in left:
        f=[dot(lam,col) for col in zip(*vectors)]
        if any(f) and f not in obs:obs.append(f)
    assert obs
    survivors=[s for s in range(P) if all(sum(c*pow(s,j,P) for j,c in enumerate(f))%P==0 for f in obs)]
    assert survivors==[]
    assert obs==[[8,0,3],[7,6,6]]
    g,f=obs
    check=[(x+y)%P for x,y in zip(conv([2,5],f),conv([-3,1],g))]
    assert check==[1,0,0,0]
    pair={'f':f,'g':g,'u':[2,5],'v':[-3,1],'constant':1}
    print('ordinary_mod1331_obstruction_polynomials',obs)
    print('polynomial_Bezout',pair)
    out={'odd_kernel_dimension':2,'normal':N,'left_nonzero':[(i,x) for i,x in enumerate(ell) if x],'normal_square_value':c,'ordinary_particular':x0,'ordinary_free_direction':v,'obstruction_polynomials':obs,'bezout':pair}
    Path(__file__).with_name('iv_descent_certificate.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS: IV quadratic ramified branch cannot lift through pi^5.')

if __name__=='__main__':main()
