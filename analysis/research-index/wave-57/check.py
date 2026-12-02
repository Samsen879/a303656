import ast
import os
from fractions import Fraction as F
from hashlib import sha1,sha256
from itertools import product
from json import loads,dumps
from math import gcd,lcm
from pathlib import Path

ROOT=Path(__file__).resolve().parent
p=11
ALPHA=(1,47,9,0)
MU=(0,0,3,7,1,5,10,6,8,1,0)
K=(0,5,9,7,7,5,3,10,9,9,4)
GATE={(0,0):(3,10,4,0),(3,5):(2,6,8,5),(3,8):(1,9,9,6),
      (5,7):(6,10,4,0),(9,8):(2,1,7,0)}


def pins():
    for row in loads((ROOT/"source-map.json").read_text())["sources"]:
        b=(ROOT/row["local_path"]).read_bytes()
        assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==row["git_blob"]
    q=ROOT/"manifest.json"
    if q.exists():
        for row in loads(q.read_text())["files"]:
            b=(ROOT/row["path"]).read_bytes()
            assert len(b)==row["bytes"] and sha256(b).hexdigest()==row["sha256"]
    print("source and manifest pins verified",flush=True)


def pell643():
    def mul(x,y,q=None):
        a,b=x
        c,d=y
        v=(a*c+10*b*d,a*d+b*c)
        return v if q is None else tuple(k%q for k in v)
    def power(x,n,q):
        r=(1,0)
        for c in bin(n)[2:]:
            r=mul(r,r,q)
            if c=="1":
                r=mul(r,x,q)
        return r
    D=(19,6)
    beta=(1,0)
    for _ in range(5):
        beta=mul(beta,D)
    assert beta==(39480499,12484830)
    assert D[0]**2-10*D[1]**2==1
    n=643
    B=n-(1 if pow(10,(n-1)//2,n)==1 else -1)
    assert power(D,B,n*n)==(1,0)
    assert power(beta,4*B,n*n)==(1,0)
    source=ast.parse((ROOT/"inputs/verify_nine.py").read_text())
    rows=next(ast.literal_eval(node.value) for node in source.body
              if isinstance(node,ast.Assign) and any(isinstance(x,ast.Name) and x.id=="ROWS" for x in node.targets))
    R,M=0,25034856
    for _,_,_,r,N in rows:
        c=gcd(M,N)
        assert (R-r)%c==0
        L=lcm(M,N)
        R=(r+N*((R-r)//c*pow(N//c,-1,M//c)%(M//c)))%L
        M=L
    [row]=[z for z in rows if z[2]==n]
    c,d,_,r,h=row
    assert (c,d)==(2,29)
    assert (R-r)%h==0 and M%h==0 and power(beta,h,n*n)==(1,0)
    W,V=R+20487*M,27532*M
    assert V%n==0
    for j in (0,1,19):
        x=power(beta,4*(W+V*j),n*n)
        s=2*x[0]
        f=(s*s+356*s+19284)*pow(2000,-1,n*n)%(n*n)
        assert f%n==317 and (2*f+9)%n==0 and (2*f+9)%(n*n)!=0
    old=loads((ROOT/"inputs/multiplier-panel.json").read_text())
    assert int(old["V"])==V
    assert {z["p"] for z in old["factors"] if z["gaussian_inert"]} >= {3,31,43,643}
    full=(ROOT/"receipts/1215-full.stdout").read_bytes()
    assert full==(ROOT/"receipts/1215-independent.stdout").read_bytes()
    assert full.split()[-4:]==[b"total",b"1440469",b"only",b"643"]
    print("1215 two complete panels agree; beta=D^5; 643 is a protected unit (residue 317)",flush=True)


def exact_corners():
    os.chdir(ROOT/"inputs")
    s=Path("p18.py").read_text().split("def div(f,k):",1)[0]
    ns={}
    exec(compile(s,"<frozen p18 prelude>","exec"),ns)
    os.chdir(ROOT)
    A,raw,original=map(ns.get,("A","raw","original"))
    old=loads((ROOT/"inputs/p16-corner-ledger.json").read_text())
    assert tuple(tuple(o["v_center"]) for o in old["balls"])==A
    fc=old["free_coordinate_slots"]
    prefix=[]
    for a in A:
        _,x=raw(ALPHA,a,18)
        prefix.append(tuple(x[i]%p**6 for i in fc))
    assert prefix==[tuple(o["physical_free_prefix_p6"]) for o in old["balls"]]
    assert len(set(prefix))==11

    def solve(s,lev,a,b,h):
        z=[0,a,-a-2*b+p*h,b,0]
        M=p**lev
        b0=5
        b4=10
        c0=6
        c4=8
        det=pow(b0*c4-b4*c0,-1,p)
        def value():
            v=tuple(i+p**4*j for i,j in zip(A[s],z))
            f,x=raw(ALPHA,v,lev)
            return v,x,f
        for j in range(lev-9):
            _,_,f=value()
            R=f[0]
            S=(f[1]-6*p*f[0])%M
            assert R%p**(9+j)==0 and S%p**min(lev,11+j)==0
            r=-R//p**(9+j)%p
            if j<lev-11:
                t=-S//p**(11+j)%p
                d,e=det*(r*c4-t*b4)%p,det*(t*b0-r*c0)%p
            else:
                d,e=r*pow(b0,-1,p)%p,0
            z[0]+=p**j*d
            z[4]+=p**j*e
        v,x,f=value()
        ff=original(x,M)
        assert f[:2]==(0,0) and len(ff)==33
        assert tuple(ff[i] for i in (14,15,28,29,30,31))==f
        return v,x,ff

    def expected17(s,y):
        return (y*y+6*MU[s]*y+K[s])%p

    saved=[]
    branches={}
    for s in range(11):
        roots=[]
        for y in range(p):
            v,x,ff=solve(s,17,0,0,6*y)
            want=expected17(s,y)
            assert [(i,r) for i,r in enumerate(ff) if r]==([(28,p**16*want)] if want else [])
            if not want:
                roots.append(y)
        if roots:
            branches[s]=roots
    assert branches=={0:[0],3:[5,8],5:[7],9:[8]}
    v0,x0,ff0=solve(0,17,0,0,0)
    v1,x1,ff1=solve(0,17,0,0,1)
    assert all((a-b)%p**5==0 for a,b in zip(v0,v1))
    assert any((a-b)%p**6 for a,b in zip(v0,v1))
    assert not any(ff0) and ff1[28]==4*p**16
    saved.append({"level":17,"ball":0,"v_prefix":5,"good_v":v0,"bad_v":v1,"good_x":x0,"bad_x":x1})

    for (s,y),(c,Aa,Bb,C) in GATE.items():
        assert C==2*(2*y+6*MU[s])%p
        assert sum((c+Aa*a+Bb*b+C*k)%p==0 for a,b,k in product(range(p),repeat=3))==p*p
        def ev(a,b,k):
            ans=solve(s,18,a,b,6*(y-a-8*b)+p*k)
            v,x,ff=ans
            t=(c+Aa*a+Bb*b+C*k)%p
            assert [(i,r) for i,r in enumerate(ff) if r]==([(28,p**17*t)] if t else [])
            return ans
        for a in range(p):
            ev(a,0,0)
        for k in range(p):
            ev(0,0,k)
        v0,x0,ff0=ev(0,0,0)
        if C:
            v1,x1,ff1=ev(0,0,(-c*pow(C,-1,p))%p)
            kprec=6
        else:
            v1,x1,ff1=ev((-c*pow(Aa,-1,p))%p,0,0)
            kprec=4
            assert ev(0,0,0)[2]==ev(0,0,1)[2]
        assert all((a-b)%p**kprec==0 for a,b in zip(v0,v1))
        assert any((a-b)%p**(kprec+1) for a,b in zip(v0,v1))
        assert any(ff0) and not any(ff1)
        saved.append({"level":18,"ball":s,"old_y":y,"v_prefix":kprec,
                      "good_v":v1,"bad_v":v0,"good_x":x1,"bad_x":x0})
    assert (p*p*p**29*p**8,p**(12+12+11-2)*p**8)==(p**39,p**41)
    print("1213 121 direct raw scalar controls; 11 disjoint physical balls; conditional p6 sharp",flush=True)
    print("1216/1219 110 direct raw p18 controls, all 5 disjoint branches; p7/p5 sharp",flush=True)
    return {"p17_old_y":branches,"p18_branches":[{"s":s,"y":y,"gate":g} for (s,y),g in GATE.items()],
            "sharp_controls":saved,"p17_total":5*p**39,"p18_total":5*p**41}


if __name__=="__main__":
    import sys
    save="--ledger" in sys.argv
    pins()
    pell643()
    rows=exact_corners()
    if save:
        (ROOT/"corner-branches.json").write_text(dumps(rows,indent=2)+"\n")
