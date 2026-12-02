"""Reconstruct and read the two exact-height controls with independent predicates."""
from math import gcd
from pathlib import Path
from runpy import run_path

root=Path(__file__).resolve().parent
s=run_path(str(root/"sources/1780/verify.py"))
N=s["C"]
rows=s["F"]
labels=s["labels"]
args=[
    (3,1,114994634546402468287928558101007790393733057869377288906044949,
     138693046735692616127695819793516411284452489600600847729597536),
    (2,3557,436993,511584),
]
for k,u,a,m in args:
    Dn=u*N
    # Recover the first compatible base in the fixed interval.
    floor=s["nthfloor"]
    L=(Dn+s["hi"]-1)//s["hi"]
    base=floor(L-1,k)+1
    base+= (a-base)%m
    E=base**k
    H=s["h"]*Dn*Dn+s["R"]*E*E
    V=2*Dn*E
    assert V*s["b"]**2 < H and H*H<=V*V*(2*s["b"]**4+25)
    assert Dn*pow(E,-1,96)%96 in (37,49)
    assert N%E

    def flags(j,p,precision):
        q=p**precision
        # Clear U^2's unit denominator independently.
        D=Dn*pow(E,-1,q)%q
        vals=[((s["h"]*D*D+s["R"])**2-4*D*D*pow(3,e,q))%q for e in labels]
        return all((x%p==0)==bool((i&j).bit_count()%2)
                   and (precision==1 or x!=0) for i,x in enumerate(vals,1))

    if k==3:
        assert all(flags(j,p,2) for j,p in enumerate(rows,1))
        assert E.bit_length()==74688 and N%E%2**32==1391272931
        for p in s["I"]:
            assert gcd(E,p)==1
            D=Dn*pow(E,-1,p)%p
            assert all(((s["h"]*D*D+s["R"])**2-4*D*D*pow(3,e,p))%p for e in labels)
    else:
        assert E.bit_length()==74699 and flags(1,73,2) and not flags(3,29,1)
print("two native height controls read with cleared-denominator equations")

