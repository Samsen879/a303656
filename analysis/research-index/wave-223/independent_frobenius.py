"""Reconstruct all torus roots and Frobenius generator signatures."""
from hashlib import sha256
from math import gcd,isqrt
from itertools import product
from pathlib import Path
raw=Path("sources/1943/h91_crossphase.py").read_bytes()
assert sha256(raw).hexdigest()=="5a1e64ef53410a871eaf9620fff63d2d1a570e44048910364d309854cf57fa70"
d=dict(l.split(" = ") for l in raw.decode().splitlines() if l.startswith(("E = ","S = ")))
E,S=(int(d[k]) for k in "ES")
assert E%27==9 and S%81==0
assert (44**2+1100,45**2+1100)==(4*3*11*23,5**5)
assert 2*2**4*2*2*6*9**2==62208
for p,chi,wanted,frozen in (
    (20431,1,([1,1],[3,3]),2963),
    (4211,-1,([1,3],[3,9]),3992),
):
    assert p%4==3 and (p-chi)%9==0 and S%p
    assert all(p%d for d in range(2,isqrt(p)+1))
    assert pow(250,(p-1)//2,p)==chi%p
    def mul(a,b):
        x,z=a
        y,w=b
        return (x*y+250*z*w)%p,(x*w+y*z)%p
    def power(a,e):
        x=(1,0)
        for c in bin(e)[2:]:
            x=mul(x,x)
            if c=="1": x=mul(x,a)
        return x
    def W(z): return 100*z**4+36*z*z+5
    roots={}
    for x in range(p): roots.setdefault(x*x%p,[]).append(x)
    branches=[]
    for s in roots[-11%p]:
        y=roots[(-44+10*s)%p]
        z=roots[((-45+10*s)*pow(250,-1,p))%p]
        assert len(y)==len(z)==2
        pairs={power((x,u),2) for x,u in product(y,z)}
        assert len(pairs)==2 and all(W(u)%p==0 and (x*x-250*u*u)%p==1
                                     for x,u in product(y,z))
        a=next(iter(pairs))
        assert power(a,p)==(a[0],chi*a[1]%p)
        m=p-chi
        def cub_order(k):
            assert power(a,k*9)==(1,0)
            return next(o for o in (1,3,9) if power(a,k*o)==(1,0))
        branches.append((cub_order(m//3),cub_order(m//9)))
    assert tuple(sorted(row[j] for row in branches) for j in (0,1))==wanted
    assert W(power((39480499,2496966),E)[1])%p==frozen
    o=6 if chi==1 else 18
    gens=[j for j in range(1,o) if gcd(j,o)==1]
    assert len(gens)==(2 if chi==1 else 6) and all(j%2 and j%3 for j in gens)
    print(p,chi,wanted,"Frobenius order",o,"generators",gens)
