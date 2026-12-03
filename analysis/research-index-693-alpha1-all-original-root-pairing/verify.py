#!/usr/bin/env python3
"""Exact all-root chart pairing for #693 alpha=1, charts 4 and 5."""
from ast import literal_eval
from hashlib import sha1,sha256
from importlib.util import module_from_spec,spec_from_file_location
from pathlib import Path
from types import ModuleType
import sys

P=11
ZERO=(0,)*5
TANGENT=((1,0,0,0,0),(0,10,1,0,0),(0,5,0,1,0),(0,5,0,0,1))
NORMAL=(0,1,0,0,0)
QUOTIENT=((3,6,1,0,0),(5,7,0,1,0))
SHIFT=(2,6,0,0)
ORIGINS={4:(0,10,0,0,0),5:(0,5,0,0,0)}
PRIOR=("930eea7b28c61052125bed966783635a647f398be5cdbbbd646c9a26767d514a",
       "9ff4e7d1c94a632cbd4d6dbb1dfca6f8e664edd29906a9618f80ac36ea520e7b")

def prior(name,path,pin):
    assert sha256(path.read_bytes()).hexdigest()==pin
    spec=spec_from_file_location(name,path)
    m=module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

def setup(v,root):
    sources={}
    for path,pin in v.PINS.items():
        raw=(root/path).read_bytes()
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==pin,path
        sources[path]=raw.decode()
    base=root/"a303656-codex-audit/evidence/693/base"
    frozen=base/"frozen"
    sys.path[:0]=[str(base),str(frozen)]
    sys.argv=["q4_tenth.py",str(frozen)]
    tenth=ModuleType("q4_tenth")
    sys.modules[tenth.__name__]=tenth
    env={}
    for key,scope in (("tenth",tenth.__dict__),("eleventh",env)):
        path=f".r12_plane_certificate/sources/q4_{key}.py"
        source,sep,_=sources[path].partition("\nlines=")
        assert sep
        if key=="eleventh":
            ret="return H,rows,lambda y:tuple(r.add(t,zroot(uroot(y)),p))"
            assert source.count(ret)==1
            source=source.replace(ret,ret+",(Q,B,zroot,uroot,i,j)",1)
        exec(compile(source,path,"exec"),scope)

    r,F=env["r"],env["F"]
    X=v.scalars(r.shift(env["x1"],env["T"].right,
                    r.shift(env["A"],[env["B"],env["C"]],(1,7)),P),P**2)
    ledger=sources["a303656-codex-audit/evidence/693/input-345"]
    assert (4,1,7,X,11,12*P**35) in [literal_eval(line.removeprefix("parent ")) for line in ledger.splitlines()]
    native=env["compiler"](F,X,11)
    G=env["packet5"](lambda t:r.divide(native(t)[0],P**4),7,P**7)
    assert all(not any(v.scalars(c,P**(2*sum(b)-4))) for b,c in G.items() if sum(b)>=3)
    A,W=env["coarse"]({a:v.scalars(b,P**2) for a,b in G.items() if sum(a)<=2},
                     {a:v.scalars(b,P**4) for a,b in G.items() if sum(a)<=3})
    charts={}
    for j,address in ((4,(211,358,18,347,32,4,0)),(5,(248,425,21,412,38,5,0))):
        t=tuple(r.shift(A,W,(j,0)))
        assert t==address
        H,rows,restore,solvers=env["stage11"](G,t)
        assert tuple(rows)==(14,15,28,29,30,31)
        Q,B,zroot,uroot,i,k=solvers
        assert (i,k)==(2,2)
        assert v.scalars(Q[v.unit(7,0)],P)==(0,0,6,0,0,0,0,0)
        assert v.scalars(B[v.unit(6,0)],P)==(0,0,7,0,0,0,0)
        for poly in (Q,B):
            assert all(not any(v.scalars(c,P)) for b,c in poly.items() if sum(b)>=2)
        direct=env["literal_graph"](native,t)
        charts[j]=(t,H,zroot,uroot,restore,direct)
    return X,native,F,charts

def pull(v,poly,origin,columns):
    if not poly:
        return {}
    out=v.in_coordinates({a:(c,) for a,c in poly.items()},origin,columns)[0]
    return v.divided(out,0)

def form(v,H,j,shift=(0,0,0,0)):
    origin=ORIGINS[j]
    low={a:b[1]%P for a,b in H.items() if b[1]%P}
    lin={ZERO:(-origin[1])%P, v.unit(5,1):1,v.unit(5,2):1,
         v.unit(5,3):6,v.unit(5,4):6}
    square=v.divided(v.mul(lin,lin),0)
    unit=low[(0,2,0,0,0)]
    assert unit and low=={a:unit*c%P for a,c in square.items()}
    origin=v.lift_coordinates(origin,shift)
    rows=v.in_coordinates(H,origin)
    return tuple(v.divided(row,1 if i<2 else 3) for i,row in enumerate(rows))

def monic_remainder(poly,A,B):
    """Reduce in u=w0 by u^2+A(v)u+B(v)."""
    out=poly.copy()
    while True:
        term=max((a for a in out if a[0]>=2),default=None)
        if term is None:
            return out
        c=out.pop(term)
        for u,f in ((1,A),(0,B)):
            for i,b in enumerate(f):
                a=(term[0]-2+u,term[1]+i,*term[2:])
                new=(out.get(a,0)-c*b)%P
                if new:
                    out[a]=new
                else:
                    out.pop(a,None)

def coefficient_checks(v,g,charts):
    left=form(v,charts[4][1],4)
    right=form(v,charts[5][1],5,SHIFT)
    Delta=v.subtract(right[0],left[0])
    assert Delta=={ZERO:4,v.unit(5,0):7,v.unit(5,1):3,v.unit(5,2):5,v.unit(5,3):10}
    assert left[1:]==right[1:] and left[3:]==({},{},{})
    assert all(a[-1]<=1 for a in left[0]) and all(not a[-1] for a in left[1]|left[2])
    axes=(v.unit(5,0),v.unit(5,1),*QUOTIENT,v.unit(5,4))
    C=pull(v,left[1],ZERO,axes)
    M=pull(v,g.partial(left[0],4),ZERO,axes)
    R=pull(v,left[2],ZERO,axes)
    def section(poly):
        assert all(not any(a[2:]) for a in poly)
        return {a[:2]:c for a,c in poly.items()}
    assert section(C)=={(0,0):7,(1,0):7,(0,1):2,(2,0):2,(1,1):8,(0,2):5}
    assert section(M)=={(0,0):5,(1,0):2,(0,1):2}
    # Center the conic, then show the zero-slope line has no intersection.
    center=(5,9,0,0,0)
    centered=pull(v,C,center,tuple(v.unit(5,i) for i in range(5)))
    assert section(centered)=={(0,0):6,(2,0):2,(1,1):8,(0,2):5}
    assert (4*10-8*8)%P==9
    squares={a*a%P for a in range(P)}
    assert 7 not in squares
    line=pull(v,C,(0,3,0,0,0),((1,-1,0,0,0),ZERO,ZERO,ZERO,ZERO))
    assert section(line)=={(0,0):3,(1,0):10,(2,0):10}
    assert (10**2-4*10*3)%P==2 and 2 not in squares
    A,B=(9,4),(9,1,8)
    U,V=(5,9,5),(4,7,10,4)
    rem=monic_remainder(R,A,B)
    assert section(rem)=={(i,j):c for i,row in enumerate((V,U)) for j,c in enumerate(row) if c}
    def ev(poly,t):
        return sum(c*t**j for j,c in enumerate(poly))%P
    resultant=[]
    for t in range(P):
        a,b,u,d=(ev(poly,t) for poly in (A,B,U,V))
        resultant.append((d*d-a*u*d+b*u*u)%P)
    assert resultant==[6,2,4,9,9,4,2,6,10,4,10]
    return left

def digit(v,g,H,y,k,target):
    normalized=g.evaluate(H,y,P**(k+1))
    assert all(c%P**k==0 for c in normalized)
    base=g.evaluate(H,y,P**3)
    slopes=[]
    for d in TANGENT:
        delta=tuple((b-a)%P**3 for a,b in zip(base,g.evaluate(H,v.add(y,d,P),P**3)))
        assert all(x%P**2==0 for x in delta)
        slopes.append(tuple(x//P**2 for x in delta))
    direction=next(i for i,vec in enumerate(slopes) if vec[1])
    e=v.add(y,NORMAL,P**2)
    a,b=g.evaluate(H,y,P**3),g.evaluate(H,e,P**3)
    normal=tuple((d-c)%P**3 for c,d in zip(a,b))
    assert all(x%P**2==0 for x in normal)
    n=tuple(x//P**2 for x in normal)
    assert n[0] and n[1]==0
    r0,r1=(c//P**k for c in normalized[:2])
    u=(target[1]-r1)*pow(slopes[direction][1],-1,P)%P
    w=(target[0]-r0-slopes[direction][0]*u)*pow(n[0],-1,P)%P
    y=v.add(v.add(y,TANGENT[direction],P**(k-1)*u),NORMAL,P**k*w)
    assert g.evaluate(H,y,P**(k+1))==tuple(P**k*c for c in target)+normalized[2:]
    return y,direction,(u,w)

def numeric(v,g,setup_result):
    X,native,F,charts=setup_result
    chosen=((4,(4,6,0,0),2),(5,(6,1,0,0),0))
    out=[]
    for j,w,eta in chosen:
        t,H,zroot,uroot,restore,direct=charts[j]
        y=v.lift_coordinates(ORIGINS[j],w,eta)
        assert g.evaluate(H,y,P**2)==(0,)*6
        # Three free high tangent digits, then two independently chosen residual labels.
        for d,b in zip(TANGENT[1:],(2,4,1)):
            y=v.add(y,d,P*b)
        y,i2,d2=digit(v,g,H,y,2,(0,0))
        assert i2==0
        for d,b in zip(TANGENT[1:],(3,7,4)):
            y=v.add(y,d,P**2*b)
        y,i3,d3=digit(v,g,H,y,3,(2,9))
        assert i3==i2
        for d,b in zip(TANGENT,(6,4,8,1)):
            y=v.add(y,d,P**3*b)
        y=v.add(y,NORMAL,P**4*5)
        fs,x=direct(y)
        # Schur graphs return free coordinates reduced to their working modulus.
        # Their pivot digits are valid, but the literal free coordinates must be reattached.
        raw,clipped=native(restore(y))
        assert raw==fs and clipped!=x
        base_u=(uroot(y)[0],*y)
        base_z=(zroot(base_u)[0],*base_u)
        assert native(v.add(t,base_z,P))==(fs,x)

        # Both omitted unit-pivot tails are nonzero. Varying them affects
        # two original rows at the next layer, but cannot affect row28.
        A,B=1+5*P,1+2*P+3*P**2
        u=(uroot(y)[0]+P**4*B,*y)
        z=(zroot(u)[0]+P**5*A,*u)
        literal=native(v.add(t,z,P))[1]
        f=F(literal,P**11)
        canonical=F(x,P**11)
        target={14:2,15:9,26:6,27:7,28:4}
        assert f==tuple(target.get(i,0)*P**10 for i in range(33))
        assert canonical==tuple(({14:2,15:9,28:4}).get(i,0)*P**10 for i in range(33))
        assert tuple(c%P**10 for c in literal)!=tuple(c%P**10 for c in x)
        assert all(c%P**10==0 for c in f)

        # Recover both omitted tags from the literal free coordinates mod p^10.
        recovered_t=tuple(((a-b)%P**10)//P**2 for a,b in zip(literal[25:],X[25:]))
        recovered_z=tuple(((a-b)%P**8)//P for a,b in zip(recovered_t,t))
        recovered_u=recovered_z[1:]
        recovered_y=recovered_u[1:]
        assert recovered_y==v.scalars(y,P**7)
        a=((recovered_z[0]-zroot(recovered_u)[0])%P**7)//P**5
        b=((recovered_u[0]-uroot(recovered_y)[0])%P**7)//P**4
        assert (a,b)==(A,B)
        out.append(f)
        print("chart",j,"root",w,"eta",eta,"pivot digits",d2,d3,"rows at 11^11",sorted(target.items()))
    assert out[0]==out[1]

def main(obstruction,joint,root):
    v=prior("q4_obstruction",obstruction,PRIOR[0])
    g=prior("q4_joint",joint,PRIOR[1])
    result=setup(v,root)
    coefficient_checks(v,g,result[-1])
    print("PASS full conic transport; no singular point, zero normal slope or zero carry")
    print("PASS chart 4 / chart 5 digit cardinality",12*P**34)
    print("PASS full precision pivot columns 6*e26 and 7*e27")
    numeric(v,g,result)

if __name__=="__main__":
    if not __debug__ or len(sys.argv)!=4:
        raise SystemExit("usage: python3 -I -B verify.py OBSTRUCTION_VERIFIER JOINT_VERIFIER STAGED_ROOT")
    main(*(Path(arg).resolve() for arg in sys.argv[1:]))
