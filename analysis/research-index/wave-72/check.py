from fractions import Fraction as F
from hashlib import sha1, sha256
from itertools import combinations, product
from json import dumps, loads
from math import gcd, isqrt, prod
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parent


def read(name):
    return loads((ROOT/name).read_text())


def masks(ps):
    return [frozenset(s) for n in range(len(ps)+1) for s in combinations(ps,n)]


def combine(mod, residues, p, hit):
    inv=pow(mod,-1,p)
    return mod*p,[r+mod*((s-r)*inv%p) for r,s in product(residues,hit)]


def crt_controls():
    c0_candidates=(4,6,8)
    for a in range(7):
        c0=next(c for c in c0_candidates if (3**c+5**5)%7!=a)
        assert all((3**(c0+6*j)+5**d)%7!=a for d in (5,23) for j in range(3))
    tags=tuple(3**c+5**d for d in (5,23) for c in (4,10,16))
    assert len(set(tags))==6
    a=443
    center=a+1512*((max(tags)+3024-a)//1512+1)
    b=[(center-s)//9 for s in tags]
    assert all((center-s)%9==0 for s in tags)
    assert all(n%3 and n%7 for n in b)
    hard=(3,7,11)
    ps=(19,47,59)
    roots={p:{(-n*pow(168,-1,p))%p for n in b} if gcd(p,168)==1 else set()
           for p in hard+ps}
    assert roots[19]=={(-n*pow(168,-1,19))%19 for n in b[:3]}=={
        (-n*pow(168,-1,19))%19 for n in b[3:]}
    assert len(roots[47])==6
    g={p:F(len(roots[p]),p) for p in ps}
    h={p:g[p]/(1-g[p]) for p in ps}
    w,accept=1,[0]
    for p in hard:
        w,accept=combine(w,accept,p,set(range(p))-roots[p])
    z=F(len(accept),w)
    assert z==F(6,11)

    X=10*center
    x=(2*X-center)//3024
    lo,hi=x+1007,x+1007+8193
    assert hi<=2*x and X<1512*(lo+1)+center<1512*hi+center<=2*X
    all_masks=masks(ps)
    joint={}
    actual={}
    for s in all_masks:
        mod,residues=w,accept
        for p in sorted(s):
            mod,residues=combine(mod,residues,p,roots[p])
        joint[s]=sum((hi-r)//mod-(lo-r)//mod for r in residues)
        assert abs(joint[s]-(hi-lo)*z*prod(g[p] for p in s))<=len(residues)
        actual[s]=0
    for j in range(lo+1,hi+1):
        if any(j%p in roots[p] for p in hard):
            continue
        s=frozenset(p for p in ps if j%p in roots[p])
        actual[s]+=1
    assert all(joint[s]==sum(n for t,n in actual.items() if s<=t) for s in all_masks)
    chance={s:prod(g[p] if p in s else 1-g[p] for p in ps) for s in all_masks}
    assert sum(chance.values())==1

    t=F(1,3)
    r=2
    true_t=sum(n*t**len(s) for s,n in actual.items())
    even_cap=sum((-(1-t))**len(s)*joint[s] for s in all_masks if len(s)<=r)
    assert 0<=even_cap-true_t<=(1-t)**3*joint[frozenset(ps)]

    cutoffs={}
    for cutoff in (60,1000,60000):
        slices=[s for s in all_masks if prod(s)<cutoff]
        d={s:sum(prod(-1 if p in s else h[p] for p in v) for v in slices) for s in all_masks}
        second=sum(chance[s]*d[s]**2 for s in all_masks)
        fourth=sum(chance[s]*d[s]**4 for s in all_masks)
        assert second==sum(prod(h[p] for p in v) for v in slices)
        marg={}
        for p in ps:
            direct=sum(chance[s]*d[s]**2 for s in all_masks if p in s)/second
            tail=sum(prod(h[i] for i in v) for v in slices
                     if p not in v and prod(v)*p>=cutoff)
            assert direct==g[p]*tail/second
            marg[p]=str(direct)

        coefficients={}
        for s in slices:
            for v in masks(sorted(s)):
                coefficients[v]=coefficients.get(v,0)+prod(-(1+h[p]) if p in v else h[p] for p in s)
        crt_weight=sum(a*b*joint[v|u] for v,a in coefficients.items() for u,b in coefficients.items())
        for p in ps:
            weighted=sum(a*b*joint[v|u|{p}] for v,a in coefficients.items() for u,b in coefficients.items())
            assert weighted==sum(n*d[s]**2 for s,n in actual.items() if p in s)
        assert crt_weight==sum(n*d[s]**2 for s,n in actual.items())
        actual_ratio=F(hi-lo)*sum(n*d[s]**4 for s,n in actual.items())/crt_weight**2
        cutoffs[cutoff]={"p_marginals":marg,"conditioned_model_ratio":str(fourth/second**2),
                         "actual_window_ratio":str(actual_ratio)}
    return {"joint_roots":[len(roots[p]) for p in hard+ps],"window_length":hi-lo,
            "window_survivors":joint[frozenset()],"joint_terms_checked":len(joint),
            "hard_support_model":str(z),"even_bonferroni_order":r,"cutoffs":cutoffs}


def norm(z):
    return sum(a*a for a in z)


def mul(x,y):
    a,b=x
    c,d=y
    return a*c-b*d,a*d+b*c


def conjugate(x):
    return x[0],-x[1]


def exact(z,w):
    a,b=mul(z,conjugate(w))
    m=norm(w)
    if a%m or b%m:
        return None
    return a//m,b//m


def controls_rank7():
    controls=[]
    for M,u,k,b,sgn in ((941,6,1,31,1),(53,6,2,16,1),(13,10,5,11,-1)):
        assert b*b==M*k*k+sgn*4*u*k-4
        scale=1 if k%2 else 2
        n,c,B=k//scale,2//scale,b//scale
        d=M*n+sgn*2*c*u
        w=(sgn*c,B)
        for a in range(-isqrt(n),isqrt(n)+1):
            for j in range(-isqrt(n),isqrt(n)+1):
                G=(a,j)
                if norm(G)!=n or (H:=exact(w,G)) is None:
                    continue
                assert norm(H)==d
                A=(u*H[0]+M*G[0],u*H[1]-M*G[1])
                out=exact(A,conjugate(H))
                assert out is not None and norm(out)==M+u*u
                if (M,u)==(13,10):
                    assert exact(A,H) is None
                controls.append({"M":M,"u":u,"k":k,"n":n,"d":d,"gcd":gcd(n,d),
                                 "G":G,"H":H,"oriented_result":out})
                break
            else:
                continue
            break
        else:
            raise AssertionError("no oriented divisor")
    assert controls[-1]["gcd"]==5
    C,r=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
    M=C-2370**2
    assert not r and M%24==5
    def square_twice(value):
        q=pow(value%M,(M-1)//4,M)
        return q,q*q%M
    imaginary=pow(2,(M-1)//4,M)
    letters=(1,1,M-1,imaginary,M-imaginary)
    assert imaginary*imaginary%M==M-1
    for value,root in zip((5,4740,-4740,9480,-9480),letters):
        q,leg=square_twice(value)
        assert q==root and leg==pow(value%M,(M-1)//2,M)
    for sign,ea,et in product((-1,1),range(2),range(2)):
        assert ((pow(5,ea,3)-pow(M,et,3)-sign*948)%3 !=0 or
                (pow(5,ea,8)-pow(M,et,8)-sign*948)%8 !=0)
    return {"controls":controls,"literal_quartic_classes":["1","1","-1","i","-i"],
            "literal_even_support_mod3_and_mod8_joint_survivors":0}


def verify_blobs():
    for row in read("source-map.json")["files"]:
        raw=(ROOT/row["local"]).read_bytes()
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==row["sha"]


def verify_bundle():
    files=read("manifest.json")["files"]
    assert set(files)=={str(p.relative_to(ROOT)) for p in ROOT.rglob("*")
                       if p.is_file() and p.name!="manifest.json"}
    for name,hash_value in files.items():
        assert sha256((ROOT/name).read_bytes()).hexdigest()==hash_value
    receipts=read("receipt-index.json")["receipts"]
    assert set(receipts)=={"frozen-1301","frozen-1302","auxiliary-1178","floor-sum-1299","independent"}
    for name,row in receipts.items():
        assert row==read(f"receipts/{name}.json") and row["exit_code"]==0
        for stream in ("stdout","stderr"):
            assert files[row[stream]["path"]]==row[stream]["sha256"]
    assert (ROOT/"receipts/independent.stdout").read_bytes()==(ROOT/"arithmetic.json").read_bytes()


if __name__=="__main__":
    verify_blobs()
    data=loads(dumps({"1301":controls_rank7(),"1302":crt_controls()}))
    if sys.argv[1:]==["--arithmetic"]:
        print(dumps(data,indent=2))
    else:
        assert not sys.argv[1:] and data==read("arithmetic.json")
        verify_bundle()
        print("PASS Wave 72: joint CRT and marginal, finite Bonferroni, noncoprime Gaussian orientation, pinned receipts")
