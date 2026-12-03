#!/usr/bin/env python3
"""Run one bounded #693 parent or one contributing #771 terminal block."""
from argparse import ArgumentParser
from pathlib import Path
from subprocess import run
import sys

Q4 = r'''from pathlib import Path
from itertools import product
from runpy import run_path
from types import ModuleType
from hashlib import sha1
import sys

root=Path(sys.argv[1]).resolve()
tools=root/"audit_inputs"
sys.path.insert(0,str(tools))
import q8_resume as q8
driver=run_path(str(tools/"q4_eleventh_resume.py"))
paths,parents8=q8.pins(root)
anchor=(root/"a303656-codex-audit/evidence/693/input-345").read_bytes()
parents=driver["from_anchor"](anchor)
receipt=tools/"alpha-00.json"
assert q8.blob(receipt.read_bytes())=="714af50f4cddb95940fb095a4b377c4eb36fcd65"
expected=q8.load_checked(receipt)
driver["validate"](expected,0,parents)
base=paths["replay.py"].parent
frozen=paths["final_cpp_canonical.json"].parent
sys.path[:0]=[str(base),str(frozen),str(paths["eighth_one_parent.py"].parent)]
sys.argv=[str(paths["q4_eleventh.py"]),str(frozen)]
tenth=ModuleType("q4_tenth")
sys.modules[tenth.__name__]=tenth
defs10=paths["q4_tenth.py"].read_text().split("\nlines=",1)[0]
exec(compile(defs10,str(paths["q4_tenth.py"]),"exec"),tenth.__dict__)
defs,tail=paths["q4_eleventh.py"].read_text().split("\nlines=",1)
env={"__name__":"signed_q4_eleventh","_alpha":0}
exec(compile(defs,str(paths["q4_eleventh.py"]),"exec"),env)
env["newton"]=env["packet5"]
exec(compile(driver["hooks"](paths),str(paths["plane_certificate.py"]),"exec"),env)
env.update(packet5=env["signed_packet"],pivot=env["independent_pivot"])
p=11
checked_witness=[]; charts=[]
def rank(M):
    M=[list(row) for row in M]
    h=0
    for j in range(len(M[0])):
        k=next((i for i in range(h,len(M)) if M[i][j]%p),None)
        if k is None: continue
        M[h],M[k]=M[k],M[h]
        u=pow(M[h][j],-1,p)
        M[h]=[x*u%p for x in M[h]]
        for i in range(h+1,len(M)):
            c=M[i][j]%p
            M[i]=[(x-c*y)%p for x,y in zip(M[i],M[h])]
        h+=1
    return h

def raw_check(x,F):
    assert len(x)==32 and x[0]==1 and tuple(v%p**2 for v in x)==parents[0]
    assert F(x,p**10)==(0,)*33
    f=F(x,p**11)
    c=[v//(p**10) for v in f]
    assert [(i,v) for i,v in enumerate(c) if v]==[(28,4)]
    f2=F(x,p*p)
    assert f2==(0,)*33
    cols=[]
    for j in range(32):
        y=list(x); y[j]+=p
        z=[(a-b)%(p*p) for a,b in zip(F(y,p*p),f2)]
        assert all(v%p==0 for v in z)
        cols.append([v//p for v in z])
    J=list(zip(*cols))
    dims=rank(J),rank([(*row,ci) for row,ci in zip(J,c)])
    assert dims==(25,26)
    checked_witness.append((dims,env["r"].digest(x)))
    print("independent full-coordinate lift test rank and augmented rank",*dims,flush=True)

def monomial(a,t):
    z=1
    for v,k in zip(t,a):
        z=z*pow(v,k,p)%p
    return z
def chart_check(i,row,U,roots,residues,carry):
    # Check the two-coordinate grid and all its 11^2 free offsets
    # using the exact terminal carry evaluator.
    piv=list(U.pivots); assert len(piv)==len(U.right)==2
    coordinate_axes=[tuple(int(i==j) for i in range(4)) for j in piv]
    assert rank([*U.right,*coordinate_axes])==4
    assert max(map(sum,row),default=0)<p
    for v in U.right:
        derivative={}
        for a,(c,) in row.items():
            for j,e in enumerate(a):
                if e:
                    lead=a[:j]+(e-1,)+a[j+1:]
                    derivative[lead]=(derivative.get(lead,0)+c*e*v[j])%p
        assert not any(derivative.values())
    def check_poly(t):
        return sum(coeff[0]*monomial(a,t) for a,coeff in row.items())%p
    options=[]
    for u,v in product(range(p),repeat=2):
        t=[0]*4
        t[piv[0]],t[piv[1]]=u,v
        if check_poly(t)==0:
            options.append(tuple(t))
    assert set(options)==set(map(tuple,roots)) and len(options)==12
    for b,residual in zip(roots,residues):
        for u,v in product(range(p),repeat=2):
            t=tuple((x+u*v0+v*v1)%p for x,v0,v1 in zip(b,*U.right))
            assert check_poly(t)==0 and carry(t)==residual and residual
    charts.append((i,len(options),len(options)*p*p))

env.update(_raw_check=raw_check,_chart_check=chart_check)
tail=q8.replace_once("lines="+tail,"for alpha in range(p):","for alpha in [_alpha]:")
main_hook='            print("original control",x,r.digest(x))'
tail=q8.replace_once(tail,main_hook,main_hook+"\n            _raw_check(x,F)")
grid_hook="        record.append((i,t,tuple(U.pivots),roots,residues))"
tail=q8.replace_once(tail,grid_hook,"        _chart_check(i,row,U,roots,residues,carry)\n"+grid_hook)
exec(compile(tail,str(paths["q4_eleventh.py"]),"exec"),env)
(alpha,parent,rows),=env["ledger"]
assert alpha==0 and tuple(parent)==parents[0]
assert q8.packed(rows)==q8.packed(expected["record"])
assert len(checked_witness)==1
assert [i for i,_,_ in charts]==list(range(p))
print("matched signed receipt; checked",len(charts),"charts and",sum(n for _,_,n in charts),"free offset root evaluations")
print("parent",parent,"p10 roots",env["n10"],"p11 roots",0,"raw control",checked_witness)
'''
THIN = r'''from pathlib import Path
from hashlib import sha1,sha256
from itertools import product
import sys

def blob(b):
    return sha1(f"blob {len(b)}\0".encode()+b).hexdigest()

class TerminalOnce(Exception):
    pass

def poly_read(poly,z,p,m):
    sums=[0]*m
    for a,coeff in poly.items():
        value=1
        for zi,e in zip(z,a):
            value=value*pow(zi,e,p)%p
        sums=[(x+c*value)%p for x,c in zip(sums,coeff)]
    return tuple(sums)

def span_count(poly,d,p,m):
    rows={}
    assert max(map(sum,poly)) < p
    for a,v in poly.items():
        for j,e in enumerate(a):
            if not e: continue
            mon=a[:j]+(e-1,)+a[j+1:]
            for i,c in enumerate(v):
                key=(i,mon)
                row=rows.setdefault(key,[0]*d)
                row[j]=(row[j]+e*c)%p
    mat=list(rows.values())
    rank=0; pivots=[]
    for j in range(d):
        i=next((i for i in range(rank,len(mat)) if mat[i][j]),None)
        if i is None: continue
        mat[i],mat[rank]=mat[rank],mat[i]
        u=pow(mat[rank][j],-1,p)
        mat[rank]=[x*u%p for x in mat[rank]]
        for i in range(rank+1,len(mat)):
            c=mat[i][j]
            mat[i]=[(x-c*y)%p for x,y in zip(mat[i],mat[rank])]
        pivots.append(j)
        rank+=1
    assert rank<=4
    passed=[]
    for point in product(range(p),repeat=rank):
        z=[0]*d
        for j,zi in zip(pivots,point):
            z[j]=zi
        if not any(poly_read(poly,z,p,m)):
            passed.append(point)
    return rank,len(passed),len(passed)*p**(d-rank),tuple(pivots),passed


seen=0
def audit_block(env,f):
    global seen
    seen+=1
    if not f["n"]:
        return
    P,d,m=f["P"],f["d"],f["m"]
    B,D,H=f["B"],f["D"],f["H"]
    p=env["p"]; r=env["r"]
    assert f["a"]==(8,5,0,0)
    pcount=span_count(P,d,p,m)
    print("block",seen,f["a"],"chart",f["q0"],
          "ranks",B.rank,D.rank,H.rank,"d,m,degree",d,m,max(map(sum,P)),
          "solutions",f["n"],"derivative quotient",pcount[:4],"lift_mass",f["ctl"]["n14"])
    assert pcount[2]==f["n"]
    lin={a:v for a,v in P.items() if sum(a)<2}
    simple=span_count(lin,d,p,m)
    print("drop quadratic",simple[:4],flush=True)
    mismatch=None
    for point in pcount[4]:
        q=[0]*d
        for j,qi in zip(pcount[3],point):
            q[j]=qi
        if any(poly_read(lin,q,p,m)):
            mismatch=tuple(q)
            break
    assert mismatch is not None
    assert poly_read(P,mismatch,p,m)==(0,)*m
    print("quadratic adverse",mismatch,poly_read(lin,mismatch,p,m),flush=True)
    evalvec=env["evalvec"]
    for z in [tuple((3*i+1)%p for i in range(d)),tuple((9-2*i)%p for i in range(d)),mismatch]:
        v=r.add(f["X"],evalvec(f["U"],z),p)
        ff,x=f["raw"](f["a"],v,14)
        vals=f["F"](x,p**14)
        assert len(x)==32 and len(vals)==33 and x[1]==2 and not any(t%p**13 for t in vals)
        assert ff==tuple(p**4*t for t in f["Q"](v))
        carry=r.matvec(H.left,r.matvec(D.left,r.matvec(B.left,r.divide(ff,p**13))))
        sums=[0]*m
        for a,coeff in P.items():
            t=1
            for zi,e in zip(z,a):
                t=t*pow(zi,e,p)%p
            sums=[(x+c*t)%p for x,c in zip(sums,coeff)]
        assert tuple(sums)==carry
        print("extra raw control",z,"carry",carry,"coordinate_sha",r.digest(x))
    raise TerminalOnce

orig=Path("fourteenth.py").read_bytes()
assert blob(orig)=="6280e4daa91fff48fbbc2ad431ccbf89c4eeaa42"
src=orig.decode()
line='    ctl["n14"] += n*p**(25-3*B.rank-2*D.rank-H.rank)'
assert src.count(line)==1
src=src.replace(line,line+"\n    audit_block(globals(),locals())")
mark='else (0,1,6)):'
assert src.count(mark)==1
src=src.replace(mark,'else (0,)):')
sys.argv=["fourteenth.py","thirteenth.py","twelfth.py","rankzero_sixth.py",
          "rankzero_seventh.py","eighth.py","ninth.py","tenth.py","eleventh.py","base205"]
try:
    exec(compile(src,"fourteenth.py","exec"),{"__name__":"__main__","audit_block":audit_block})
except TerminalOnce:
    print("intentional stop after first contributing terminal block")
else:
    raise AssertionError("no terminal block reached")
'''

def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("certificate", choices=("693", "771"))
    parser.add_argument("staged_inputs", type=Path)
    args = parser.parse_args()
    inputs = args.staged_inputs.resolve(strict=True)
    if args.certificate == "693":
        program, workdir = Q4, inputs.parent
    else:
        program, workdir = THIN, inputs
    run([sys.executable, "-I", "-u", "-B", "-", str(inputs)],
        cwd=workdir, input=program, text=True, check=True)

if __name__ == "__main__":
    main()
