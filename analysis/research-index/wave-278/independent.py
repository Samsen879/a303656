"""Reconstruct the original D13 chart, both certified witnesses, and supplied controls."""
from collections import Counter
from functools import cache
from hashlib import sha256
from itertools import combinations
from math import gcd, isqrt, prod
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parent
SRC=ROOT/"sources"
ARC=ROOT/"archive-excerpts"
B,C=3**92378,3**22610
A,S=(B-C)//2,(B+C)//2
H=25+B*B
E=(20748,45220,13260,184756,15708,20020,12540)
F=(73,1181,29,5501,53,956353,5301533)
I=(7,11,19,23,31,101399)
MIDDLE_INDICES=(144,272,304,432,816,912,2448,2736,5168,7344,8208,15504,46512,139536)
EXPECTED=tuple(tuple((k&j).bit_count()%2 for j in range(1,8)) for k in range(1,8))


def prime(n):
    return n>1 and all(n%k for k in range(2,isqrt(n)+1))


def exact(x,d):
    q,r=divmod(x,d)
    assert r==0
    return q


@cache
def cyclotomic(n,power=1):
    # Prime-step composition, separate from both pinned Phi evaluators.
    if n==1:
        return 3**power-1
    p=next((k for k in range(2,isqrt(n)+1) if n%k==0),n)
    m=n//p
    f=cyclotomic(m,power*p)
    return f if m%p==0 else exact(f,cyclotomic(m,power))


def valuation(x,p):
    assert x>0
    if p == 3:
        low,high=0,1
        while x%3**high==0:
            low,high=high,2*high
        while high-low>1:
            mid=(low+high)//2
            if x%3**mid==0:
                low=mid
            else:
                high=mid
        return low
    k=0
    while x%p==0:
        x//=p
        k+=1
    return k


def digest(x):
    return sha256(format(x,"x").encode()).hexdigest()


def complex_product(z,w):
    # Three real multiplications, without conversion to floating complex.
    x,y=z
    u,v=w
    along,across=x*u,y*v
    return along-across,(x+y)*(u+v)-along-across


def reorder(z,w):
    return tuple(a+b for a,b in zip(z,w))


def norm(z):
    return sum(x*x for x in z)


def reconstruct(a,d):
    s,t=exact(A,a),exact(S,d)
    assert min(a,s,d,t)>0
    assert (d-5*(a//13))%13==0 and a%13==0
    ell=valuation(d,3)
    assert 0<ell<22610 and d*t==S and a*s==A
    L,R=s-13*a,t-13*d

    # Solve the original 2*z-bar linear equations as actual integers.
    raw=complex_product((3,-2),(L,R))
    w0=tuple(exact(x,26) for x in raw)
    x,y=w0
    assert (6*x-4*y,4*x+6*y)==(L,R)
    reverse_orientation=complex_product((3,2),(L,R))
    assert any(q%13 for q in reverse_orientation)
    az=(3*a,-2*a)
    dz=(2*d,3*d)
    assert sum(j*k for j,k in zip(az,dz))==0
    w1,w2=reorder(w0,az),reorder(w0,dz)
    w3=reorder(w1,dz)

    U=exact(169*(a*a+d*d)+s*s+t*t,26)
    assert U>B and tuple(2*norm(w) for w in (w0,w1,w2,w3))==(U-B,U-C,U+C,U+B)
    pairB=tuple(2*v for v in complex_product(w0,w3))
    pairC=tuple(2*v for v in complex_product(w1,w2))
    n=U*U+25
    assert n==25+3**184756+norm(pairB)==25+3**45220+norm(pairC)
    assert tuple(c-b for b,c in zip(pairB,pairC))==(24*a*d,10*a*d)
    assert (U%64,U%3)==(27,2)
    assert valuation(a,2) in (1,3) and valuation(a,13)==1
    assert valuation(a,3) in (0,22610) and valuation(t,3)==22610-ell
    assert d%13 and t%13 and s%13

    differences=tuple(U*U-3**j for j in E)
    assert all(v>0 for v in differences)
    marks=tuple(tuple(valuation(v,p) for p in F) for v in differences)
    for row,v in zip(marks,differences):
        for e,p in zip(row,F):
            assert (v%(p*p)==0)==(e>=2) and (v%p==0)==(e>=1)
    inert=tuple((i,p) for i,v in enumerate(differences,1) for p in I if v%p==0)
    assert (n<=2*H)==(U<=isqrt(2*B*B+25))
    return {"marks":marks,"inert":inert,"U":U,"n":n,"height":n<=2*H,
            "height_code":10**18*n//H,"tag":U%2**32,"pairs":(pairB,pairC)}


def head_constants():
    assert all(map(prime,F+I+(13,))) and all(p%4==3 for p in I)
    assert valuation(A,2)==4 and valuation(A,13)==1
    assert valuation(A,3)==valuation(S,3)==22610
    assert valuation(S,2)==0 and S%128==25 and (A//13%13,S%13)==(4,9)
    for d in range(1,128,2):
        assert (169*d*d+(25*pow(d,-1,128))**2)%128==26
    for h in (1,2,3):
        for u in range(1,128,2):
            a=2**h*u
            s=2**(4-h)*(A//16)*pow(u,-1,128)
            read=(169*a*a+s*s)%128==36
            need=(h==1 and u%16 in (7,9)) or (h==3 and u%16 in (1,15))
            assert read==need
    for k,b in enumerate(E,1):
        for j,p in enumerate(F,1):
            assert (pow(3,b,p)==1)==bool(EXPECTED[k-1][j-1])
    print("original head constants, all odd plus residues, and Fano base equivalence verified")


def stock_control():
    minus=(1,3,6,17,18,34,36,153,204,216,408,459,612,1224,3672)
    def odd(x):
        return x//(x&-x)
    a=exact(2*prod(odd(cyclotomic(j,19)) for j in minus),7)
    d=97*3**951*prod(odd(cyclotomic(j)) for j in (432,816,912,2448,5168,139536))
    q=reconstruct(a,d)
    assert q["tag"]==174009051 and q["height"] and not q["inert"]
    got=tuple(p for j,p in enumerate(F) if all(actual[j]==need[j] for actual,need in zip(q["marks"],EXPECTED)))
    assert got==F[:5]
    U=q["U"]
    j=0
    for p in F[5:]:
        cells=tuple(i for i,e in enumerate(E,1) if (U*U-pow(3,e,p))%p==0)
        assert cells==()
        print("1912 fixed-plus control missing row",p,"none of the seven labels divisible")
        j+=1
    assert j==2
    return a,d


def original_blocks(a_old):
    # Exact gcd partition for the 71 blocks in the original #1912 panel.
    divs=sorted({d for k in range(1,isqrt(69768)+1) if 69768%k==0
                    for d in (k,69768//k)})
    drop={2,13,73,956353,5301533}
    pool={cyclotomic(j) for j in divs}|drop|{a_old,exact(exact(A,C),a_old)}
    for n in divs:
        if n%12==6:
            j=n//6
            pool.update(gcd(cyclotomic(n),3**j+1+sign*3**((j+1)//2)) for sign in (-1,1))
    pool.discard(1)
    while True:
        split=next(((x,y,g) for x,y in combinations(sorted(pool),2)
                  if (g:=gcd(x,y))>1),None)
        if split is None:
            break
        x,y,g=split
        pool.difference_update((x,y))
        pool.update({g,x//g,y//g}-{1})
    blocks=tuple(sorted(pool-drop))
    caps=tuple(valuation(A,p) for p in blocks)
    assert len(blocks)==71 and sorted(caps)==[1]*70+[2]
    assert C*16*13*73*956353*5301533*prod(p**c for p,c in zip(blocks,caps))==A
    return blocks


def controls(old):
    a_old,d_old=old
    old_blocks=original_blocks(a_old)
    inner=ARC/"inner"
    atoms=tuple((int(row[0],16),row[1]) for row in json.loads(
        (inner/"results/refined_minus_cunningham.json").read_bytes())["atoms"])
    assert len(atoms)==168 and sorted(k for _,k in atoms)==[1]*167+[2]
    assert list(atoms)==sorted(atoms)
    forbidden=2*3*13*prod(F)
    assert all(p>1 and gcd(p,forbidden)==1 for p,_ in atoms)
    assert all(gcd(x[0],y[0])==1 for x,y in combinations(atoms,2))
    assert prod(p**e for p,e in atoms)*C*2**4*13*73*956353*5301533==A

    refs=json.loads((SRC/"2339/axes.json").read_bytes())
    cross=json.loads((ARC/"outer/audit_agent/seven_hits_failure_classification.json").read_bytes())
    rows=json.loads((inner/"frozen_outputs/direct_reconstruction.json").read_bytes())["records"]
    log=(inner/"search_agent/seven_integer_run.out").read_text().splitlines()
    addresses=[list(map(int,l.split()[1:9])) for l in log if l.startswith("HIT ")]
    assert len(rows)==len(addresses)==len(cross["records"])==20
    totals=Counter()
    positive=[]
    tags=[]
    hash_axes=[]
    for i,(row,addr,classed) in enumerate(zip(rows,addresses,cross["records"])):
        assert row["address"]==addr==classed["address"] and classed["record"]==i
        anchor=row["anchor"]
        h,k,b73,bp,bq=(anchor[key] for key in ("h","k","b73","bP","bQ"))
        assert addr[0]%32==anchor["index"] and 0<=addr[0]%32<32
        a=13*2**h*3**k*73**b73*956353**bp*5301533**bq
        for g,word in enumerate(addr[1:]):
            for p,cap in atoms[g::7]:
                word,digit=divmod(word,4 if cap==2 else 2)
                assert digit<=cap
                a*=p**digit
            assert word==0
        plus=row["plus"]
        js=[j for f,j in enumerate(MIDDLE_INDICES) if plus["mask"] & (1<<f)]
        assert plus["mask"]<1<<len(MIDDLE_INDICES)
        d=plus["q"]*3**plus["ell"]*prod(cyclotomic(j) for j in js)
        assert d%13==plus["d_mod13"]
        q=reconstruct(a,d)
        assert valuation(a,3)==k and valuation(d,3)==plus["ell"]
        assert digest(a)==row["a_sha256_hex"] and digest(q["U"])==row["U_sha256_hex"]
        assert digest(q["n"])==row["n_sha256_hex"] and q["tag"]==row["U_mod2_32"]
        assert q["height_code"]==int(row["floor1e18_n_over_H"]) and q["height"]==row["ordinary_height"]
        assert [list(x) for x in q["marks"]]==row["physical_matrix"]
        assert [list(x) for x in q["inert"]]==row["inert_failures"]
        assert all(tuple(bool(x) for x in m)==tuple(bool(x) for x in e) for m,e in zip(q["marks"],EXPECTED))
        bad=tuple((ii,p,x,e) for ii,(mr,er) in enumerate(zip(q["marks"],EXPECTED),1)
                  for p,x,e in zip(F,mr,er) if x!=e)
        assert [{"i":g,"p":p,"actual":x,"required":e} for g,p,x,e in bad]==classed["bad_valuation_cells"]
        assert [{"i":g,"p":p} for g,p in q["inert"]]==classed["bad_inert_pairs"]
        assert q["height"]==classed["height"]
        assert (not bad)==classed["all_49_valuations"]
        assert (not q["inert"])==classed["all_42_inert"]
        tags.append(q["tag"])
        totals["base"]+=1
        totals["height"]+=q["height"]
        totals["49"]+=not bad
        totals["42"]+=not q["inert"]
        if q["height"] and not bad and not q["inert"]:
            ref=refs[len(positive)]
            assert a==int(ref["a_hex"],16) and js==ref["J"]
            assert plus["q"]==ref["q"] and plus["ell"]==ref["ell"] and k==ref["k"]
            assert digest(q["U"])==ref["expected_U_hex_sha256"]
            positive.append((i,d,q["n"]))
            print("positive",i,(k,plus["ell"]),"tag",q["tag"],"height",q["height_code"])
            print("positive digests",*(digest(v) for v in (a,d,q["U"],q["n"])))
            print("Gaussian coordinate digests",*(digest(v) for pair in q["pairs"] for v in pair))
            print("valuation matrix", " ".join("".join(map(str,row)) for row in q["marks"]), "inert passes",42)
            hash_axes.append((a,d))
            partial=[(r,gcd(a,r)) for r in old_blocks if 1<gcd(a,r)<r]
            assert partial
            p,z=partial[0]
            print("partial #1912 blocks",len(partial),"first block and gcd",p,z)
        if i in (2,5,8):
            expected={2:(309476251,True,(),((1,7),(3,7),(5,7),(7,7))),
                      5:(1690580443,False,(),()),
                      8:(2796719835,True,((2,29,2,1),),())}[i]
            assert (q["tag"],q["height"],bad,q["inert"])==expected
            print("negative",i,"tag",q["tag"],"height code",q["height_code"],"marked mismatches",bad,"inert failures",q["inert"])
    assert totals=={"base":20,"height":14,"49":13,"42":5}
    assert len(set(tags))==20
    assert [i for i,_,_ in positive]==[1,19]
    assert len({d for _,d,_ in positive}|{d_old})==3
    assert len({int(n) for _,_,n in positive})==2
    for (a,_),(_,other_d) in (hash_axes,hash_axes[::-1]):
        assert (other_d-5*(a//13))%13!=0
    print("crossed plus axes fail the fixed 3-2i integrality gate")
    print("20 supplied exact candidates only",dict(totals),"complete positives",[i for i,_,_ in positive])


if __name__=="__main__":
    head_constants()
    controls(stock_control())
