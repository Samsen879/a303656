import os,zlib
from base64 import b64decode
from fractions import Fraction as F
from collections import defaultdict
from hashlib import sha256,sha1
from itertools import product
from json import dumps,loads
from math import comb,prod
from pathlib import Path
from runpy import run_path

ROOT=Path(__file__).resolve().parent
p,m=11,11**16


def pin_check():
    entries=loads((ROOT/"source-map.json").read_text())["sources"]
    for row in entries:
        raw=(ROOT/row["local_path"]).read_bytes()
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==row["git_blob"]
    man=ROOT/"manifest.json"
    if man.exists():
        for row in loads(man.read_text())["files"]:
            raw=(ROOT/row["path"]).read_bytes()
            assert len(raw)==row["bytes"] and sha256(raw).hexdigest()==row["sha256"]
    print("frozen Git blobs",len(entries))


def run():
    os.chdir(ROOT/"inputs")
    ns=run_path(str(ROOT/"sources/1208/verify.py"))
    os.chdir(ROOT)
    old=(ROOT/"inputs/old7-wave53.stdout").read_text().splitlines()
    [line]=[v.split()[1] for v in old if v.startswith("LEDGER64 ")]
    atlas=loads(zlib.decompress(b64decode(line)))
    origins={row[1][1]:(row[1][0],row[2]) for row in atlas if row[3:5]==[121,p**13]}
    assert set(origins)==set(range(11))
    assert [origins[s][0] for s in range(11)]==[9,7,2,5,5,2,7,9,8,4,8]
    A,X,C,B,out,raw=map(ns.get,("A","X","C","B","out","raw"))
    I=tuple(C)
    assert len(I)==comb(10,5)==252
    # Direct forward difference from evaluated source data, not recurrence.
    E={e:out(tuple(x+p*a for x,a in zip(X,e))) for e in I}
    for e in I:
        v=[0]*6
        for w in product(*(range(k+1) for k in e)):
            c=(-1)**(sum(e)-sum(w))*prod(comb(a,b) for a,b in zip(e,w))
            for j,x in enumerate(E[w]):
                v[j]+=c*x
        assert tuple(x%m for x in v)==B[e]
    cl=dict(zip(raw.__code__.co_freevars,(x.cell_contents for x in raw.__closure__)))
    fc=cl["fc"]
    assert len(fc)==5
    base=None
    seen=set()
    by_s=[]
    A0=(16,38,102,117,65)

    def evaluate(v,z):
        f,x,ff=out(tuple(a+p**4*b for a,b in zip(v,z)),True)
        return f,x,ff

    def solve_pair(A,B,y,x,mod):
        det=pow(A[0]*B[4]-A[4]*B[0],-1,mod)
        return ((y*B[4]-x*A[4])*det%mod,(A[0]*x-B[0]*y)*det%mod)

    d=defaultdict(int)
    for e,f in C.items():
        for j,w in ((0,10),(1,1)):
            if e[j]:
                h=e[:j]+(e[j]-1,)+e[j+1:]
                d[h]+=w*e[j]*f[2]
    def derivative(u):
        return sum(a*prod(x**k for x,k in zip(u,e)) for e,a in d.items())%p**13
    mus=[]
    for s,v in enumerate(A):
        f,x,ff=out(v,True)
        assert len(x)==32 and all(a%p**15==0 for a in ff) and x[0]==1
        center_x=x
        offsets=tuple((x[j]-p*p*k)%m for k,j in zip(v,fc))
        if base is None:
            base=offsets
        assert base==offsets
        fingerprint=tuple(x[k]%p**6 for k in fc)
        assert fingerprint not in seen
        seen.add(fingerprint)
        U=tuple((a-b)//p for a,b in zip(v,X))
        assert all((a-b)%p==0 for a,b in zip(v,X))
        B0=tuple((a+p*s*b)%(p*p) for a,b in zip((116,28,8,103,41),(4,4,9,10,8)))
        mu=derivative(U)
        assert mu%p**12==0
        mu//=p**12
        mus.append(mu)
        # All lifts of v mod p^6 keep the derivative modulo p^13.
        H=defaultdict(int)
        for e,w in d.items():
            for h in product(*(range(a+1) for a in e)):
                H[h]+=w*p**(5*sum(h))*prod(comb(a,b)*z**(a-b) for a,b,z in zip(e,h,U))
        assert all(w%p**13==0 for h,w in H.items() if sum(h))
        fifth=sum(f[2]//p**15*prod(u**j for u,j in zip(U,e))
                  for e,f in C.items() if sum(e)==5)%p
        assert fifth==(1+2*s+9*s*s+6*s**3+7*s**4)%p!=0
        points=[]
        for t in ((1,-1,0),(1,0,0),(2,1,3)):
            z=[0,*t,0]
            for j in range(7):
                f,*_=evaluate(v,z)
                C0=f[0]
                C1=(f[1]-6*p*f[0])%m
                assert C0%p**(9+j)==0 and C1%p**min(11+j,16)==0
                a=-C0//p**(9+j)%p
                if j<5:
                    b=-C1//p**(11+j)%p
                    q0,q4=solve_pair(A0,B0,a,b,p)
                else:
                    q0=a*pow(A0[0],-1,p)%p
                    q4=0
                z[0]+=q0*p**j
                z[4]+=q4*p**j
            f,x,ff=evaluate(v,z)
            assert f[:2]==(0,0) and x[0]==1
            g=t[0]+t[1]+2*t[2]
            q28=(4*g*g+p*g*(mu+4*t[0]+10*t[2]+7*g+4*g*g))%p**2
            assert f[2:]==(p**14*q28,p**15*(6*g*g%p),0,0)
            assert (not any(ff))==(g%p==0)
            # Compare the exact two-digit RHS correction against digit lifting.
            q0,q4=solve_pair(A0,B0,-sum(a*b for a,b in zip(A0[1:4],t)),
                              -sum(a*b for a,b in zip(B0[1:4],t)),p*p)
            w=[q0,*t,q4]
            h,*_=evaluate(v,w)
            w0=h[0]//p**9%(p*p)
            w1=((h[1]-6*p*h[0])%m)//p**11%(p*p)
            assert w0==0 and w1%p==0
            k0,k4=solve_pair(A0,B0,0,-w1,p*p)
            assert ((q0+k0)%(p*p),(q4+k4)%(p*p))==(z[0]%(p*p),z[4]%(p*p))
            points.append({"t":t,"raw33_value_sha256":sha256(repr(ff).encode()).hexdigest(),
                           "is_root":not any(ff),"x_mod_11^16":x,"x_sha256":sha256(repr(x).encode()).hexdigest()})
        by_s.append({"s":s,"v_center":v,"physical_center_mod_11^16":center_x,
                     "listed_old_origin":(origins[s][0],s),"listed_old_chart_sha256":origins[s][1],
                     "physical_free_prefix_p6":fingerprint,"mu":mu,
                     "fifth":fifth,"controls":points})
    assert mus==[0,0,3,7,1,5,10,6,8,1,0]
    ds=mus
    while len(ds)>1:
        ds=[(b-a)%p for a,b in zip(ds,ds[1:])]
    assert ds==[8]
    sixth=(1353110111591,389447982,72695256,14234982,1128938222)
    assert all((a-b)%p**5==0 for a,b in zip(sixth,A[0]))
    assert not any(out(sixth,True)[2])
    assert derivative(tuple((a-b)//p for a,b in zip(sixth,X)))==8*p**12
    prior=(1378216835134,389286931,72695256,14234982,439800993)
    assert all((x-y)%p**4==0 for x,y in zip(prior,A[0]))
    _,x,ff=out(prior,True)
    assert not any(ff)
    assert sha256((dumps(x,separators=(",",":"))+"\n").encode()).hexdigest()=="60846ad3a4e745f1b1c774cba181de1d5253682393923694c0c1d45614742b20"
    assert len(seen)==11
    print("independent exact finite differences: 252 nodes; all 11 disjoint physical prefixes")
    print("33 independent raw controls; two-digit correction, fifth term, sixth digit 0 -> 8")
    return {"free_coordinate_slots":fc,"affine_offset_mod_11^16":base,"balls":by_s}

if __name__=="__main__":
    import sys
    save="--ledger" in sys.argv
    pin_check()
    data=run()
    if save:
        (ROOT/"corner-ledger.json").write_text(dumps(data,indent=2)+"\n")
