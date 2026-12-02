#!/usr/bin/env python3
"""Independent finite H91 shells, singletons and signed C++ contract controls."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from functools import cache
from hashlib import sha256
from itertools import combinations
from math import gcd, lcm, prod
from pathlib import Path
from runpy import run_path
from subprocess import run
from tempfile import TemporaryDirectory

HOME=Path(__file__).resolve().parent
LO,HI=-10**15,10**15
FROZEN={
    "prior_roots.py":"863baffdb340304351aae7fcf2fc50a9c9cbbb169cad5e417464ea62500ac990",
    "h91_compressed_odd_shell_union.py":"182d19ab7522036746fcbd3991986e6860d446158d550cdb5ed2f525e881cfa2",
    "h91_full_window_1e15.py":"b5bd35fd4571d911f305840d7df6ed347ed02bb703472dd5fcf87f7b72ce94f0",
}


def load(name):
    path=HOME/name
    assert sha256(path.read_bytes()).hexdigest()==FROZEN[name]
    return run_path(str(path))


def clipped(cls,lo=LO,hi=HI):
    a,m=cls
    i=(lo-a+m-1)//m
    j=(hi-a)//m
    length=max(0,j-i+1)
    return a+m*i,m,length


def count(cls,lo=LO,hi=HI):
    return 0 if cls is None else clipped(cls,lo,hi)[2]


def hit(k,cls):
    a,m=cls
    return k%m==a


def root_classes(orbit):
    out=[]
    stop=defaultdict(list)
    terminal_empty=0
    for p,(T,rr) in orbit.roots.items():
        for a,slope in rr.values():
            m,e=T*p,2
            while True:
                k,_,size=clipped((a,m))
                if size==0:
                    terminal_empty+=1
                    break
                if size==1:
                    stop[k].append((p,e))
                    break
                b=orbit.lift(p,a,m,e,slope)
                if e%2 and size>count((b,m*p)):
                    out.append((p,e,(a,m),(b,m*p)))
                a,m,e=b,m*p,e+1
    assert terminal_empty+sum(map(len,stop.values()))==221
    print("Higher shells",len(out),"empty branches",terminal_empty,"stopped reports",
          sum(map(len,stop.values())),"distinct raw stopped addresses",len(stop))
    return out,stop


def intersects(join,x,y):
    if x is None or y is None:
        return None
    return join(*x,*y)


def pair_overlaps(orbit,join,shells):
    results=[]
    for (p,e,A,a),(q,f,B,b) in combinations(shells,2):
        ab=intersects(join,A,B)
        if not count(ab):
            continue
        t1,t2,t12=(intersects(join,a,B),intersects(join,A,b),intersects(join,a,b))
        nc=count(ab)-count(t1)-count(t2)+count(t12)
        if not nc:
            continue
        assert nc==1
        x,m,n=clipped(ab)
        # An actual pair of shell identities. Only enumerate short overlap
        # progressions; ordinary disjoint or covered pairs were counted above.
        assert n<1000
        kk=[x+i*m for i in range(n) if not hit(x+i*m,a) and not hit(x+i*m,b)]
        assert len(kk)==nc
        k=kk[0]
        actual=orbit.direct(k)
        assert actual[p][0]==e and actual[q][0]==f
        okay=orbit.permits(k)
        print("Literal overlapping shells",k,p,q,okay,actual)
        results.append((p,q,k,okay))
    assert results==[(823,1439,865571009591549,True),
                     (823,3547,-560158064815864,False)]
    return results


@cache
def pull_step(m,n):
    g=gcd(m,n)
    v=n//g
    return g,v,pow(m//g,-1,v) if v>1 else 0


def pull(k,m,a,n,h):
    g,v,inv=pull_step(m,n)
    d=a-k
    if d%g:
        return None
    t=(d//g)*inv%v
    if t>=h:
        return None
    length=(h-1-t)//v+1
    return slice(t,h,v),length


def bitmap(orbit,shells,overlaps):
    # Independent byte masks only on the short quotient of EACH odd shell.
    # Restore previously saved child bits, not unconditional ones, after
    # applying the parent veto. This preserves vetoes by other primes.
    all_report=0
    raw_max=0
    accepted=[0,0]
    quota=0
    for p,e,P,C in shells:
        k,m,h=clipped(P)
        quota+=h
        raw_max=max(raw_max,h)
        ok=bytearray(b"\x01")*h
        desc=pull(k,m,*C,h)
        if desc:
            child,cnt=desc
            ok[child]=bytes(cnt)
            all_report+=h-cnt
        else:
            all_report+=h
        for q,(T,first) in orbit.roots.items():
            for a,(b,slope) in first.items():
                r=pull(k,m,a,T,h)
                if not r:
                    continue
                root,root_count=r
                lift=pull(k,m,b,T*q,h)
                if lift is None:
                    ok[root]=bytes(root_count)
                    continue
                child,child_count=lift
                if child_count==root_count:
                    continue
                previous=ok[child]
                ok[root]=bytes(root_count)
                ok[child]=previous
        qzero=max(0,min(h,(-1-k)//m+1))
        accepted[0]+=ok.count(1,0,qzero)
        accepted[1]+=ok.count(1,qzero,h)
    assert all_report>len(overlaps)
    raw_union=all_report-len(overlaps)
    for _,_,k,good in overlaps:
        if good:
            accepted[int(k>=0)]-=1
    assert accepted==[38364607,38364643]
    print("Independent quotient masks: parent slots",quota,"maximum mask",raw_max,
          "raw shell union",raw_union,"settled negative/nonnegative",*accepted)
    return sum(accepted)


def singleton_checks(orbit,shells,stop):
    keep=set()
    odd=set()
    for k,loc in sorted(stop.items()):
        values=orbit.direct(k)
        assert all(values[p][0]>=e for p,e in loc)
        covered=[(p,e) for p,e,a,b in shells if hit(k,a) and not hit(k,b)]
        cap=orbit.permits(k)
        assert cap==all(e!=1 for e,d in values.values())
        assert all(values[p][0]==e for p,e in covered)
        if cap and not covered:
            keep.add(k)
            assert {p for p,(e,d) in values.items() if e%2}<={p for p,_ in loc}
            if any(e%2 for e,d in values.values()):
                odd.add(k)
        print("Stopped",k,loc,"literal",values,"depth-two",cap,"covered",covered)
    assert (len(keep),len(odd))==(11,3)
    assert len(keep-odd)==8
    print("Exact exclusions of relevant singletons",sorted(odd))


def component_specs(orbit,join):
    bags=[]
    for p,(T,roots,first) in sorted(orbit.masks.items()):
        m=p*T
        bag=[p]
        for i in range(len(bags)-1,-1,-1):
            P,cells=bags[i]
            if gcd(P,m)>1:
                bag+=cells
                m=lcm(P,m)
                bags.pop(i)
        bags.append((m,bag))
    packs=[]
    for M,cells in sorted(bags,reverse=True):
        product={(0,1):1}
        rows=[]
        for p in sorted(cells):
            T,branches=orbit.roots[p]
            xs=sorted(branches)
            ys=[branches[x][0] for x in xs]
            rows.append((p,T,xs,ys))
            bins=defaultdict(int)
            for (a,m),c in product.items():
                bins[a,m]+=c
                for b,d,s in [(x,T,-1) for x in xs]+[(y,p*T,1) for y in ys]:
                    item=join(a,m,b,d)
                    if item is not None:
                        bins[item]+=c*s
            product={key:v for key,v in bins.items() if v}
        term={key:-v for key,v in product.items()}
        term[0,1]=term.get((0,1),0)+1
        atoms=sorted((a,m,c) for (a,m),c in term.items() if c)
        assert all(M%m==0 and 0<=a<m for a,m,c in atoms)
        packs.append((M,atoms,rows))
    assert len(packs)==92 and sum(len(r) for _,_,r in packs)==103
    assert all(gcd(a[0],b[0])==1 for a,b in combinations(packs,2))
    return packs


def verify_contract(orbit,packs):
    base=load("h91_compressed_odd_shell_union.py")
    frozen_rows={p:(T,x,[r[u][0] for u in x])
                 for p,(T,r) in orbit.roots.items() for x in [sorted(r)]}
    original=base["block_tables"](frozen_rows,-10**12,10**12)
    assert {m:sorted(t) for m,d,t,x in original}=={m:t for m,t,x in packs}
    maxrow=max(p*T for p,(T,_,_) in orbit.masks.items())
    all_atoms=[a for _,t,_ in packs for a in t]
    maxatom=max(m for a,m,c in all_atoms)
    maxcoef=max(abs(c) for a,m,c in all_atoms)
    l1=sum(abs(c) for a,m,c in all_atoms)
    width=HI-LO+1
    assert maxrow<2*10**12+1 and maxatom<2**63 and maxcoef<2**63
    assert (l1+1)*width<2**127 and maxatom*maxatom+maxatom<2**127
    print("Exact input arithmetic bounds: max p*T",maxrow,"max atom modulus",maxatom,
          "atoms",len(all_atoms),"max |coef|",maxcoef,"coef l1",l1,
          "max block period",max(m for m,_,_ in packs))

    for k in (LO-1,LO,LO+1,-1,0,HI-1,HI,HI+1):
        depths=orbit.direct(k)
        val=int(all(e%2==0 for e,digit in depths.values()))
        print("Both signed boundaries / beyond",k,"survival",val,depths)
    # Occupancy of an outside residue of a period bigger than the window.
    q=10**16
    assert [count((k%q,q)) for k in (LO-1,LO,HI,HI+1)]==[0,1,1,0]


def native_controls(orbit,packs):
    old=load("h91_full_window_1e15.py")
    with TemporaryDirectory(prefix="h91-bounded-audit-") as path:
        base=Path(path)
        cpp=base/"count.cpp"
        exe=base/"count"
        cpp.write_text(old["NATIVE"])
        run(["g++","-O2","-g","-std=c++17","-fsanitize=undefined",
             "-fno-sanitize-recover=undefined",str(cpp),"-o",str(exe)],check=True)
        for lo,hi in ((LO-65,LO+65),(-200,201),(HI-65,HI+65),
                      (865571009591549-64,865571009591549+65)):
            observed=sum(orbit.permits(k) for k in range(lo,hi+1))
            for limit in (1,16,64):
                r=run([str(exe),str(limit)],input=old["encode"](lo,hi,packs),
                      text=True,capture_output=True,check=True)
                assert not r.stderr and int(r.stdout.split()[0])==observed
            print("Pinned C++ at leaf 1/16/64 vs Python brute",lo,hi,observed)


def main(native):
    previous=load("prior_roots.py")
    R,M,aux=previous["sources"]()
    orbit=previous["SignedOrbit"](R,M,aux)
    packs=component_specs(orbit,aux["join"])
    verify_contract(orbit,packs)
    shells,stop=root_classes(orbit)
    assert len(shells)==225 and sum(map(len,stop.values()))==14
    overlap=pair_overlaps(orbit,aux["join"],shells)
    settled=bitmap(orbit,shells,overlap)
    assert settled==76729250
    singleton_checks(orbit,shells,stop)
    print("Corrected literal count conditional on pinned/native optimistic cap",
          1761212068883001-settled-3)
    if native:
        native_controls(orbit,packs)
    print("PASS: independent wide-window correction and bounded quotient CRT controls")


if __name__=="__main__":
    p=ArgumentParser()
    p.add_argument("--native-controls",action="store_true")
    main(p.parse_args().native_controls)
