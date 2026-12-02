"""Retest the plus projection with both endpoint 3-exponents present."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from sys import argv
from tempfile import TemporaryDirectory
import os

src=Path("sources/2042").resolve()
with TemporaryDirectory(prefix="wave216-endpoints-") as wd:
    for p in src.glob("*.py"):
        (Path(wd)/p.name).write_bytes(p.read_bytes())
    os.chdir(wd)
    try:
        f=Path("six7.py")
        text=f.read_text().split("\narg=sys.argv[1]")[0]
        text=text.replace("k0=max(1,ceil(blo-h-h0,Q))","k0=max(0,ceil(blo-h-h0,Q))")
        text=text.replace("k1=min(N-1,(bhi-l-l0)//Q)","k1=min(N,(bhi-l-l0)//Q)")
        text=text.replace("    assert (match,projected,len(actual))==(23640,90,45)","    assert match==23640")
        assert "k0=max(0" in text and "k1=min(N," in text
        ns={}
        with redirect_stdout(StringIO()):
            exec(compile(text,str(f),"exec"),ns)
        d=ns["lock_plus"]()
        assert len(d)==45
        print("lifted plus pairs including endpoint exponents",len(d))
        from collections import Counter

        p,ell,A,S=(ns[k] for k in ("p","ell","A","S"))
        u=pow(S,2,p)
        roots=set()
        # Exhaust squares without using the pinned discriminant solver.
        for y in range(1,(p+1)//2):
            w=y*y%p
            if any((w*w+(ell-ss)*w+u)%p==0 for ss in (-2,2)):
                roots.add(w)
        assert roots=={963945,2546025}
        assert {pow(9,i,p) for i in range(38)}=={pow(9,i,p) for i in range(1,39)}
        assert len({pow(9,i,p) for i in range(38)})==38
        stock=[(q,ns["val"](S,q)) for q in ns["fresh"]]
        def hist(menu):
            c=Counter({1:1})
            for q,e in menu:
                scores=[pow(q,76*j,p) for j in range(e+1)]
                z=Counter()
                for a,k in c.items():
                    for b in scores:
                        z[a*b%p]+=k
                c=z
            return c
        L,R=hist(stock[::2]),hist(stock[1::2])
        assert (sum(L.values()),sum(R.values()))==(49152,16384)
        n=sum(k*R[pow(w,38,p)*pow(a,-1,p)%p]
              for w in roots for a,k in L.items())
        assert n==23640
        print("independent coset multiplicity",n)

        def decode(menu,n):
            place=1
            z=1
            for q,e in menu:
                z*=q**(n//place%(e+1))
                place*=e+1
            assert 0<=n<place
            return z
        from math import prod
        new=ns["new"]
        d0=ns["dstar"]
        base=d0//3**ns["val"](d0,3)//prod(q for q in new if d0%q==0)
        d=base*3**20559*prod(q for i,q in enumerate(new) if 229>>i&1)
        a=ns["cuts"][1]*decode(ns["half"][0],4510143)*decode(ns["half"][1],8938777)
        assert A%a==S%d==0
        s,t=A//a,S//d
        x,y=(s-a)//2,(t-d)//2
        assert 2*x==s-a and 2*y==t-d
        B,C,H,E,F,I=(ns[k] for k in ("B","C","H","E","F","I"))
        U=B+2*(x*x+y*y)
        assert 2*U==a*a+s*s+d*d+t*t and (U%64,U%3)==(27,2)
        assert 4*(x*x+y*y)*((x+a)**2+(y+d)**2)==U**2-B**2
        assert 4*((x+a)**2+y*y)*(x*x+(y+d)**2)==U**2-C**2
        found=[]
        for i,q in enumerate(F,1):
            res=[(U*U-pow(3,e,q*q))%(q*q) for e in E]
            if all(res) and {j for j,v in enumerate(res,1) if v%q==0}=={
                    j for j in range(1,8) if (i&j).bit_count()%2}:
                found.append(q)
        assert all((U*U-pow(3,e,q))%q for q in I for e in E)
        assert found==[73,29,5501,5301533]
        assert tuple(U%(q*q) for q in found)==(4819,666,8873114,20412466002236)
        assert U%2**32==822513563 and 10000*(25+U*U)//H==13857
        print("literal unlocked",822513563,found,13857)
    finally:
        os.chdir(src.parent.parent)
