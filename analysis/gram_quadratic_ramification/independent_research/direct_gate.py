"""Independent full seven-polynomial determinant linearization, no root recovery.

Only the explicit four F11 seed rows are input.  The kernel and consistency
gates are computed with all A,B,C variables retained.  Polynomial coefficients
are ascending; all linear algebra is over F11.
"""
from itertools import product
from pathlib import Path
import json, time

P=11
AA=(1,5,25,125); BB=(9,81,1,729)
KK=(1740,1722,1688,1362)
ANCHOR=(450,7578,609,*KK)

def conv(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b): out[i+j]+=u*v
    return out

def difference(*terms):
    out=[0]*max(len(q) for z,q in terms)
    for z,q in terms:
        for i,v in enumerate(q):out[i]+=z*v
    return out

def determinant(F):
    a,b,c,*ys=F
    out=[]
    for ai,bi,y in zip(AA,BB,ys):
        u=a[:];v=b[:];u[0]-=ai;v[0]-=bi
        out.append(difference((1,conv(u,v)),(-1,conv(c,c)),(-1,conv(y,y))))
    return out

def rref(M, nvars, certificates=False):
    R=[[v%P for v in row] for row in M]
    L=[[int(i==j) for j in range(len(R))] for i in range(len(R))] if certificates else None
    piv=[]
    for c in range(nvars):
        k=len(piv)
        h=next((h for h in range(k,len(R)) if R[h][c]),None)
        if h is None:continue
        R[h],R[k]=R[k],R[h]
        if L is not None:L[h],L[k]=L[k],L[h]
        u=pow(R[k][c],-1,P)
        R[k]=[(u*v)%P for v in R[k]]
        if L is not None:L[k]=[(u*v)%P for v in L[k]]
        for h in range(len(R)):
            if h==k or not R[h][c]:continue
            u=R[h][c]
            R[h]=[(v-u*w)%P for v,w in zip(R[h],R[k])]
            if L is not None:L[h]=[(v-u*w)%P for v,w in zip(L[h],L[k])]
        piv.append(c)
    free=[i for i in range(nvars) if i not in piv]
    ker=[]
    for j in free:
        v=[0]*nvars;v[j]=1
        for i,c in enumerate(piv):v[c]=-R[i][j]%P
        ker.append(v)
    return R,piv,ker,L

def slots(odd):
    return [(i,j) for i,degree in enumerate((8,8,8,4,4,4,4))
            for j in (range(degree) if odd else range(1,degree+1))]

def jacobian(F,odd):
    a,b,c,*ys=F
    cols=[]
    rows=range(16) if odd else range(1,17)
    for i,j in slots(odd):
        col=[]
        for k in range(4):
            if i==0:q=b[:];q[0]-=BB[k]
            elif i==1:q=a[:];q[0]-=AA[k]
            elif i==2:q=[-2*z for z in c]
            elif i==k+3:q=[-2*z for z in ys[k]]
            else:q=[]
            col.extend(q[h-j]%P if j<=h<j+len(q) else 0 for h in rows)
        cols.append(col)
    return [list(z) for z in zip(*cols)]

def odd_polys(v):
    fs=[[0]*d for d in (8,8,8,4,4,4,4)]
    for (i,j),x in zip(slots(True),v):fs[i][j]=x
    return fs

def lin_comb(cs,basis):
    return [sum(c*v[j] for c,v in zip(cs,basis))%P for j in range(len(basis[0]))]

def actual_seed(seed,eta,sign):
    F=[seed[z][:] for z in ('A','B','C')]+[y[:] for y in seed['y']]
    F=[[x*pow(eta,j,P)%P for j,x in enumerate(f)] for f in F]
    F[-1]=[sign*x%P for x in F[-1]]
    for i,f in enumerate(F):f[0]=ANCHOR[i]*(sign if i==6 else 1)
    return F

def gate(seed,eta,sign):
    F=actual_seed(seed,eta,sign)
    res=determinant(F)
    assert all(c%P==0 for f in res for c in f)
    H=[f[j]//P%P for f in res for j in range(1,17)]
    Jo=jacobian(F,True);Je=jacobian(F,False)
    Ro,po,ko,_=rref(Jo,40)
    Re,pe,ke,L=rref(Je,40,True)
    left=L[len(pe):]
    assert all(all(sum(v[i]*Je[i][j] for i in range(64))%P==0 for j in range(40)) for v in left)
    survival=[]; proofs=[]
    for cs in product(range(P),repeat=len(ko)):
        v=lin_comb(cs,ko);O=odd_polys(v)
        ao,bo,co,*oyo=O
        Q=[]
        for o in oyo:
            z=difference((1,conv(ao,bo)),(-1,conv(co,co)),(-1,conv(o,o)))
            z=[0]+z+[0]*17
            Q.extend(z[j]%P for j in range(1,17))
        rhs=[(-h-q)%P for h,q in zip(H,Q)]
        clash=next(((i,sum(u*v for u,v in zip(row,rhs))%P) for i,row in enumerate(left)
                    if sum(u*v for u,v in zip(row,rhs))%P),None)
        if clash is None:survival.append(cs)
        else:proofs.append({'odd_coordinates':cs,'left_index':clash[0],'nonzero':clash[1]})
    return {'odd_rank':len(po),'even_rank':len(pe),'odd_dimension':len(ko),
            'even_dimension':len(ke),'odd_survivors':survival,'odd_kernel':ko,
            'even_left_kernel':left,'inconsistencies':proofs}

if __name__=='__main__':
    t=time.monotonic();seeds=json.loads((Path(__file__).parent/'seed_matrices.json').read_text())
    results=[]
    for i,seed in enumerate(seeds):
        for eta,sign in product((1,2),(1,-1)):
            d=gate(seed,eta,sign)
            results.append({'seed':i,'eta':eta,'sign':sign,**d})
            print(i,eta,sign,'odd dimension',d['odd_dimension'],'even dimension',d['even_dimension'],'surviving odd residues',len(d['odd_survivors']),flush=True)
            assert len(d['odd_survivors'])==(11 if i==1 else 0)
    (Path(__file__).parent/'direct_gate_results.json').write_text(json.dumps(results))
    print('PASS independent full-matrix linearization',time.monotonic()-t)
