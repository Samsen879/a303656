from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha256
from math import gcd
from pathlib import Path
from runpy import run_path

fixture=Path(__file__).resolve().parent.parent/"a303656-gap24-transverse-displacement-jacobian"/"verify.py"
assert sha256(fixture.read_bytes()).hexdigest()==(
    "b6c0c0f7ce80b320048404268947dce7f1283d40d9e7c11a74a3797a8c809bb1"
)
pinned=run_path(str(fixture))
native=pinned["native"]
X,H=pinned["X"],pinned["H"]
dot,det=pinned["dot"],pinned["det"]
mul,conj=pinned["mul"],pinned["conj"]


def diff(a,b):
    return tuple(x-y for x,y in zip(a,b))


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def qform(v):
    x,y,z=v
    return x*x+y*z


def polar2(v,h):
    return 2*v[0]*h[0]+v[1]*h[2]+v[2]*h[1]


def traceless(u):
    a,b,c,d=u
    return a-d,2*b,2*c


def relative(src,other):
    rho,s=src[:2]
    p,v=other[:2]
    return det(p,s),det(v,s),det(rho,p),det(rho,v)


def conic_control():
    # This auxiliary small quadric checks (1) independently of the native pencils.
    D=5
    vectors=[(x,y,z) for x in range(-5,6) for y in range(-8,9)
             for z in range(-8,9) if qform((x,y,z))==D]
    tangent=0
    repeats=Counter()
    for a in vectors:
        for b in vectors:
            h=diff(b,a)
            if not any(h):
                continue
            mid=add(a,b)
            assert polar2(mid,h)==0 and qform(mid)==4*D-qform(h)
            assert qform(h)!=0
            if qform(h)==4*D:
                assert not any(mid)
                tangent+=1
            repeats[h]+=1
    assert tangent>0 and max(repeats.values())>=2
    # If the original non-square condition is dropped, a null shift can repeat.
    base=(1,0,0)
    null=(0,1,0)
    assert qform(null)==0 and qform(base)==qform(add(base,null))==1


def make_pencils():
    f,g0,e=(296866,24705),(11746,295569),(297751,-482114)
    dirs=(mul(mul(f,g0),e),mul(mul(conj(f),g0),e),mul(mul(f,conj(g0)),e))
    D=dot(dirs[0],dirs[0])
    assert all(dot(d,d)==D for d in dirs)
    pencils=[pinned["Pencil"].make(d,k,sign,phase,r,q)
             for d,k,sign,phase,r,q in zip(
                 dirs,(405,0,432),(1,1,-1),(73,181,181),(0,0,3),(41,61,53))]
    return pencils,D


def center_index(pencil,Z,D):
    q=pencil.anchor
    roots=[n for n in range(q) if pencil.norm(1080*n)%q==0]
    assert roots and q in native["DYAD"]
    base=roots[0]
    coef=D*(36+(6*216+2)**2)
    i=native["previous_index"](lambda j:coef*(1080*(base+q*j))**2,Z+H//2)
    return base,q,i


def native_control():
    ps,D=make_pencils()
    Z=X//2
    source=[]
    for pencil in ps[:2]:
        base,q,i=center_index(pencil,Z,D)
        source.append(pinned["hit"](pencil,1080*(base+q*i),Z))

    partner=ps[2]
    base,q,i=center_index(partner,Z,D)
    live=[pinned["hit"](partner,1080*(base+q*(i+n)),Z) for n in range(16)]
    for src in source:
        matrices=[]
        traces=set()
        for row in live:
            k=diff(row[0],src[0])
            d=gcd(*k)
            primitive=tuple(x//d for x in k)
            assert dot(primitive,primitive)**3>X**2
            assert abs(F(row[0][1],row[0][0])-F(src[0][1],src[0][0]))**5*X>1
            assert abs(row[3]-src[3])*X<H
            assert src[5]*row[5]>0>-3*src[5]*row[5]
            T=det(k,diff(row[1],src[1]))
            matrix=relative(src,row)
            assert T%1080==0 and abs(T)**3>X
            a,b,c,dd=matrix
            assert a*dd-b*c==9 and a+dd==6-T
            assert qform(traceless(matrix))==T*(T-12)
            traces.add(T)
            matrices.append(matrix)

        assert len(traces)==len(live)
        step=diff(matrices[1],matrices[0])
        assert any(step) and all(diff(b,a)==step for a,b in zip(matrices,matrices[1:]))
        repeats=defaultdict(F)
        for i,a in enumerate(matrices):
            for j,b in enumerate(matrices):
                if i!=j:
                    repeats[diff(b,a)]+=live[i][5]*live[j][5]
        assert len(repeats)==2*(len(live)-1)
        assert repeats[step]==sum(a[5]*b[5] for a,b in zip(live,live[1:]))
        assert repeats[step]**2>sum((a[5]*b[5])**2 for a,b in zip(live,live[1:]))


def main():
    conic_control()
    native_control()
    print("fixed-trace conic identity, isotropic exclusion and exact tangent case")
    print("native same-window cluster: distinct T values, identical nonzero oriented steps")
    print("both phases, original split anchors and adverse Brun sign, both physical endpoint atoms")
    print("PASS")


if __name__=="__main__":
    main()
