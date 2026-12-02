from collections import Counter
from fractions import Fraction as F
from hashlib import sha1, sha256
from itertools import product
from json import loads
from math import gcd, isqrt, prod
from pathlib import Path

HERE=Path(__file__).resolve().parent
P=(7,19,31,11,71)
BLOCK=(43,127,211,631,883)


def frozen():
    entries=loads((HERE/"source-map.json").read_text())["sources"]
    for row in entries:
        p=(HERE/row["local_path"]).read_bytes()
        assert sha1(f"blob {len(p)}\0".encode()+p).hexdigest()==row["git_blob"],row
    manifest=HERE/"manifest.json"
    if manifest.exists():
        for row in loads(manifest.read_text())["files"]:
            p=(HERE/row["path"]).read_bytes()
            assert len(p)==row["bytes"] and sha256(p).hexdigest()==row["sha256"],row
    print("frozen Git blobs",len(entries))


def gap(ell,b,x):
    return (x-ell)*(x-b)**2/(ell*b*b*x)


def convex(ell,b,x):
    return gap(ell,b,x) if x>b else F(0)


def baseline(ell,b,x):
    return (1-ell/b)*max(F(0),x-b)**2/(ell*b*b)


def algebra_controls():
    ell,b=F(1,2),F(3,2)
    assert gap(ell,b,ell)==gap(ell,b,b)==0
    # Polynomial expansion: g=Q-1/x, with explicit first/second derivatives.
    for x in (ell,b,F(7,4),F(2),F(9,4)):
        Q=(x*x-(2*b+ell)*x+b*b+2*ell*b)/(ell*b*b)
        assert Q-1/x==gap(ell,b,x)
        derivative=(2*x-2*b-ell)/(ell*b*b)+1/x**2
        second=2/(ell*b*b)-2/x**3
        if x==b:
            assert derivative==0 and second>0  # right second derivative
        if x>b:
            assert derivative>0 and second>0
            delta=convex(ell,b,x)-baseline(ell,b,x)
            assert delta==(x-b)**3/(b**3*x)
            assert delta!=(x-b)**3/(ell*b**3*x)
    assert convex(ell,b,F(2))-baseline(ell,b,F(2))==F(1,54)
    print("README formula countercontrol: true difference 1/54; displayed difference 1/27")


def seed_fixture():
    address=566731091
    r=address%216
    modulus=prod(P)
    phases=[(c,d) for c,d in product(range(2),range(18))
            if (r-3**c-5**d)%8 in (0,1,2,4,5)
            and ((r-5**d)%3 or (r-5**d)%27 in (9,18))]
    def literal(phase):
        c,d=phase
        return [(u,v) for u,v in product(range(315),range(5))
                if gcd(pow(3,c+2*u,modulus)+pow(5,d+18*v,modulus)-address,modulus)==1]
    by={p:literal(p) for p in phases}
    phase=min(by,key=lambda p:(-len(by[p]),p))
    assert (r,phase,len(by[phase]))==(11,(0,5),1341)
    old=by[phase]
    c,d=phase
    def lab(u,v,p):
        return (pow(3,c+2*u,p)+pow(5,d+18*v,p))%p
    h=Counter((lab(u,v+5*j,43),lab(u,v+5*j,127))
              for u,v in old for j in range(7))
    n=7*len(old)
    assert sum(h.values())==n and len(h)==429
    p,q=43,127
    A=[sum(h[x,y] for y in range(q)) for x in range(p)]
    B=[sum(h[x,y] for x in range(p)) for y in range(q)]
    first=[F(p*(n-a),(p-1)*n) for a in A]
    ratio=F(p*q,n*(p-1)*(q-1))
    joint=[[ratio*(n-a-B[y]+h[x,y]) for y in range(q)] for x,a in enumerate(A)]
    assert all(sum(row)==q*f for row,f in zip(joint,first))
    assert sum(first)==p
    peaks=[max(Counter(lab(u,v,p) for u,v in product(range(315),range(35))).values())
           for p in BLOCK]
    ell=(1-sum(min(F(1,7),F(x,n)) for x in peaks))/prod(F(l-1,l) for l in BLOCK)
    assert ell==F(5407686363684509,5796623360354400)
    V=F(6596538701637223364875576721456129,77162428309189300957372500000000000000)
    b=1+V/(1-ell)
    assert min(first)>=ell and min(x for row in joint for x in row)>=ell
    short=sum(baseline(ell,b,x) for x in first)/p
    better=sum(convex(ell,b,x) for x in first)/p
    joint_cut=sum(convex(ell,b,x) for row in joint for x in row)/(p*q)
    assert better-short==sum((x-b)**3/(b**3*x) for x in first if x>b)/p
    d0=prod(F(l-1,l) for l in P)
    m=F(len(old),1575)/d0
    inert=[l for l in range(7,35802,4) if all(l%j for j in range(2,isqrt(l)+1))]
    assert len(inert)==1913 and prod(F(l,l-1) for l in inert if l not in P)<F(7,4)
    K5=F(15007470831624601,14371504259765625)/prod(
        1+F(l-z,l*l*(z-1)) for l,z in zip(BLOCK,(7,6,5,4,3)))
    C,D,E=(F(z,10**24) for z in (271772074279126736580,759407019371064967,291803558458345998))
    k=C-D
    scored=[]
    for refund in (short,better,joint_cut):
        J=K5*(1+V/(ell*b)-refund)/m
        U=F(7,4)*m
        c=(U-m)/(U*J-1)
        value=E+(1-E)*k*(1/(U+k)+(U-m)/((U+k)*(c+k)))
        val=-((-10**20*value.numerator)//value.denominator)
        assert F(val-1,10**20)<value<=F(val,10**20)
        scored.append(val)
    assert scored==[23274095035629925,23274090531659224,23274082968842353]
    print("single seed 566731091 p43 old, p43 convex, joint 43/127",*scored)


def replay_readback():
    old=(HERE/"inputs/wave50-1174.stdout").read_text().splitlines()
    new=(HERE/"receipts/1180-original.stdout").read_text().splitlines()
    def result(lines):
        return [x for x in lines if x.split() and x.split()[0].isdigit()]
    assert result(new)[:8]==result(old)
    assert result(new)[8:]==["8 224883809328005 227576308591905 [23, 131]"]
    assert "score tables sha256 53e7b48081218b6e9afd8dce5751cbe88f0dec2b2b292ceddc29c900213d71dc" in new
    n0=next(x for x in old if x.startswith("native slice 11 values"))
    n1=next(x for x in new if x.startswith("native slice 11 values"))
    assert n1==n0+" 227576249265114"
    print("matched all eight regression rows, new result, tensor SHA, and slice 11")


if __name__=="__main__":
    frozen()
    algebra_controls()
    seed_fixture()
    replay_readback()
