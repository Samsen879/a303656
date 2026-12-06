#!/usr/bin/env python3
"""Certify the two original unit columns on all eleven fixed #693 chart lines."""
from ast import literal_eval
from hashlib import sha1
from math import comb, prod
from pathlib import Path
from types import ModuleType
import json
import sys

P=11
N=8
HERE=Path(__file__).resolve().parent
LINES=(1,0,6,8,6,0,1,9,2,2,9)
Z=(0,)*7

def unit(n,i):
    return tuple(int(j==i) for j in range(n))

def residues(values,mod):
    return tuple(x%mod for x in values)

def multiply(a,b,mod):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]=(c[i+j]+x*y)%mod
    return c

def add(a,b,mod):
    n=max(len(a),len(b))
    return [(x+y)%mod for x,y in zip(a+[0]*(n-len(a)),b+[0]*(n-len(b)))]

def scaled(a,c,mod):
    return [c*x%mod for x in a]

def divide(a):
    assert all(x%P==0 for x in a)
    return [x//P for x in a]

def diff(poly,i):
    return {tuple(x-(j==i) for j,x in enumerate(a)):tuple(a[i]*x for x in c)
            for a,c in poly.items() if a[i]}

def line(poly,t,w,mod):
    """Retain all coefficients after t -> t+s*w, never evaluate at chart s."""
    rows=[[0]*4 for _ in range(N)]
    for a,c in poly.items():
        term=[1]
        assert sum(a)<=3
        for j,d in enumerate(a):
            if d:
                factor=[comb(d,k)*t[j]**(d-k)*w[j]**k%mod for k in range(d+1)]
                term=multiply(term,factor,mod)
        for i,ci in enumerate(c):
            for j,x in enumerate(term):
                rows[i][j]=(rows[i][j]+ci*x)%mod
    return rows

def chart_columns(G,t,w,r):
    a=2                         # row26 among 14,15,26,27,28,29,30,31
    q0=[divide(row) for row in line(G,t,w,P**3)]
    linear=[line(diff(G,j),t,w,P**2) for j in range(7)]
    assert residues(linear[0][a],P)==(6,0,0,0)
    for i,row in enumerate(q0):
        if i!=a:
            assert not any(residues(row,P))
    for column in linear:
        for i,row in enumerate(column):
            if i==a:
                assert not any(residues(row[1:],P))
            else:
                assert not any(residues(row,P))
    inverse=pow(6,-1,P)
    h=scaled(q0[a],-inverse,P)
    ell=[-inverse*column[a][0]%P for column in linear[1:]]

    # Q_i/p outside row26 is well-defined as a polynomial.  On the
    # first pivot graph only z0=h(s)+ell*u modulo p matters.  Its
    # quadratic part in u is the restriction of the fixed G quadratic.
    quadratic={exponent:residues(c,P) for exponent,c in G.items() if sum(exponent)==2}
    for u in r.indices(6,2):
        z=(sum(a*b for a,b in zip(ell,u))%P,*u)
        out=[0]*N
        for exponent,c in quadratic.items():
            value=prod(pow(x,k,P) for x,k in zip(z,exponent))%P
            out=[(a+value*b)%P for a,b in zip(out,c)]
        assert not any(c for i,c in enumerate(out) if i!=a)

    # Differentiate the first pivot restriction at u=0.  A second
    # derivative supplies the p*h Hessian shift from t to t+p*h*e0.
    H00=line(diff(diff(G,0),0),t,w,P)
    H01=line(diff(diff(G,0),1),t,w,P)
    for i in range(N):
        if i==a:
            continue
        affine=add(linear[1][i],scaled(linear[0][i],ell[0],P**2),P**2)
        Hessian=add(H01[i],scaled(H00[i],ell[0],P),P)
        assert not any(Hessian[1:])
        vector=add(affine,scaled(multiply(h,Hessian,P),P,P**2),P**2)
        second=residues(divide(vector),P)
        assert second[0]==(7 if i==3 else 0) and not any(second[1:])
    return tuple(ell)

def main(root):
    meta=json.loads((HERE/"PINS.json").read_bytes())
    sources={}
    for item in meta["inputs"]:
        path=item["local_path"]
        raw=(root/path).read_bytes()
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==item["git_blob"],path
        sources[path]=raw.decode()
    base=root/"a303656-codex-audit/evidence/693/base"
    frozen=base/"frozen"
    sys.path[:0]=[str(base),str(frozen)]
    sys.argv=["q4_tenth.py",str(frozen)]
    module=ModuleType("q4_tenth")
    sys.modules[module.__name__]=module
    prefix,sep,_=sources[".r12_plane_certificate/sources/q4_tenth.py"].partition("\nlines=")
    assert sep
    exec(compile(prefix,"pinned_tenth_definitions","exec"),module.__dict__)
    signed=sources[".r12_plane_certificate/sources/q4_eleventh.py"].split("\nlines=",1)[1]
    assert literal_eval(signed.splitlines()[0])==LINES
    assert module.out==(14,15,26,27,28,29,30,31)
    r,F=module.r,module.F
    ledger=[literal_eval(line.removeprefix("parent "))
            for line in sources["a303656-codex-audit/evidence/693/input-345"].splitlines()]
    assert sum(q==4 and depth==11 for q,alpha,beta,X,depth,n in ledger)==P
    old_seed=None
    for alpha in range(P):
        beta=(4+3*alpha)%P
        X=residues(r.shift(module.x1,module.T.right,
                      r.shift(module.A,[module.B,module.C],(alpha,beta)),P),P**2)
        assert (4,alpha,beta,X,11,12*P**35) in ledger
        if old_seed is None:
            old_seed=residues(X,P)
            base28=F(old_seed,P**2)[28]
            for i in range(32):
                z=F(r.add(old_seed,unit(32,i),P),P**2)[28]
                assert z==base28
        assert residues(X,P)==old_seed
        raw=module.compiler(F,X,8)
        G=module.packet(lambda t:r.divide(raw(t)[0],P**4),7,3,P**4)
        assert all(not any(residues(c,P**(2*sum(a)-4))) for a,c in G.items() if sum(a)>=3)
        a,W=module.coarse({b:residues(c,P**2) for b,c in G.items() if sum(b)<=2},G)
        t0=tuple(r.shift(a,W,(0,LINES[alpha])))
        ell=chart_columns(G,t0,W[0],r)
        print("parent",alpha,"unit columns 6*e26, 7*e27", "first tangent",ell)
    print("PASS 11 polynomial lines, covering 121 charts; no signed root tables regenerated")
    print("PASS original row28 derivative vanishes on the common native mod-11 seed")

if __name__=="__main__":
    if not __debug__ or len(sys.argv)!=2:
        raise SystemExit("usage: python3 -I -B verify.py STAGED_ROOT")
    main(Path(sys.argv[1]).resolve())
