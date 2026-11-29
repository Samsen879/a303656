"""Full-matrix independent ramified lifting, all seven polynomials retained."""
import json,time
from itertools import product
from pathlib import Path
from direct_gate import *

def vector_polys(v, odd):
    fs=[[0]*(d+(not odd)) for d in (8,8,8,4,4,4,4)]
    for (i,j),z in zip(slots(odd),v):fs[i][j]=z
    return fs

def plus(F,V,mult=1):
    return [[x+mult*y for x,y in zip(a,b)] for a,b in zip(F,V)]

def linear_system(J):
    R,piv,k,L=rref(J,40,True)
    def solve(rhs):
        b=[sum(x*y for x,y in zip(row,rhs))%P for row in L]
        if any(b[len(piv):]):return None
        v=[0]*40
        for i,j in enumerate(piv):v[j]=b[i]
        return v
    return solve,k,L[len(piv):]

def odd_residual(E,O):
    a,b,c,*ys=E;u,v,w,*zs=O
    out=[]
    for ai,bi,y,z in zip(AA,BB,ys,zs):
        ea=a[:];eb=b[:];ea[0]-=ai;eb[0]-=bi
        out.append(difference((1,conv(ea,v)),(1,conv(eb,u)),(-2,conv(c,w)),(-2,conv(y,z))))
    return [x for q in out for x in q]

def even_residual(E,O):
    a,b,c,*ys=O
    out=[]
    for f,y in zip(determinant(E),ys):
        g=difference((1,conv(a,b)),(-1,conv(c,c)),(-1,conv(y,y)))
        out.extend(difference((1,f),(P,[0]+g))[1:])
    return out

def addvec(v,basis,cs):
    return [(x+sum(c*b[j] for c,b in zip(cs,basis)))%P for j,x in enumerate(v)]

def run(seed,eta,sign):
    start=time.monotonic();E0=actual_seed(seed,eta,sign)
    Jo=jacobian(E0,True);Je=jacobian(E0,False)
    norm=[int(i==3 and j==1)-int(i==4 and j==1) for i,j in slots(False)]
    Je.append(norm)
    so,ko,lo=linear_system(Jo);se,ke,le=linear_system(Je)
    assert len(ko)==2 and len(ke)==1
    counts=[0,0,0,0];bad={};positive=None
    for cs in product(range(P),repeat=len(ko)):
        O0=vector_polys(lin_comb(cs,ko),True)
        f=even_residual(E0,O0)
        assert len(f)==64 and all(x%P==0 for x in f)
        ev=se([-x//P%P for x in f]+[0])
        if ev is None:continue
        counts[0]+=1
        for alpha in range(P):
            E1=plus(E0,vector_polys(addvec(ev,ke,(alpha,)),False),P)
            assert all(x%(P*P)==0 for x in even_residual(E1,O0))
            f=odd_residual(E1,O0)
            assert len(f)==64 and all(x%P==0 for x in f)
            ov=so([-x//P%P for x in f])
            if ov is None:continue
            counts[1]+=1
            for bs in product(range(P),repeat=len(ko)):
                O1=plus(O0,vector_polys(addvec(ov,ko,bs),True),P)
                assert all(x%(P*P)==0 for x in odd_residual(E1,O1))
                f=even_residual(E1,O1)
                assert all(x%(P*P)==0 for x in f)
                rhs=[-x//(P*P)%P for x in f]+[0]
                ob=[sum(x*y for x,y in zip(row,rhs))%P for row in le]
                counts[2]+=1
                if not any(ob):counts[3]+=1
                else:
                    j=next(i for i,v in enumerate(ob) if v)
                    bad[j]=bad.get(j,0)+1
                if positive is None:positive={'E':E1,'O':O1,'obstruction':ob}
    assert counts==[11,121,14641,0],counts
    return {'eta':eta,'sign':sign,'counts':counts,'first_nonzero_left_rows':bad,
            'positive_pi4_control':positive,'seconds':time.monotonic()-start}

if __name__=='__main__':
    seeds=json.loads((Path(__file__).parent/'seed_matrices.json').read_text())
    out=[]
    for eta,sign in product((1,2),(1,-1)):
        d=run(seeds[1],eta,sign);out.append(d)
        print({k:v for k,v in d.items() if k!='positive_pi4_control'},flush=True)
    (Path(__file__).parent/'direct_pi5_results.json').write_text(json.dumps(out,indent=2))
    print('PASS complete independent full-matrix pi5 exclusion')
