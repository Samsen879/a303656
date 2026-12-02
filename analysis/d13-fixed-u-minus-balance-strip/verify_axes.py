#!/usr/bin/env python3
"""Independent verifier of the literal D=13 witness axes; no search or generator import."""
import json
from hashlib import sha256
from math import prod
from pathlib import Path

def phi_at_3(n):
    ps, left, p = [], n, 2
    while p*p <= left:
        if left % p == 0:
            ps.append(p)
            while left % p == 0:
                left //= p
        p += 1
    if left > 1:
        ps.append(left)
    above, below = [], []
    for mask in range(1 << len(ps)):
        d = prod(q for k,q in enumerate(ps) if (mask >> k) & 1)
        (below if mask.bit_count() & 1 else above).append(3**(n//d)-1)
    v, r = divmod(prod(above), prod(below))
    assert not r
    return v

B, C = 3**92378, 3**22610
A, S = (B-C)//2, (B+C)//2
H = 25+B*B
E = (20748,45220,13260,184756,15708,20020,12540)
F = (73,1181,29,5501,53,956353,5301533)
I = (7,11,19,23,31,101399)
refs = [(0,19486,1694572635,1975165424043182580),
        (22610,21179,337744603,1962447964874440035)]
axes=json.loads(Path(__file__).with_name("axes.json").read_text())
assert len(axes) == len(refs)
ns=set()
for row,(k,e,tag,height) in zip(axes,refs):
    a=int(row["a_hex"],16)
    d=row["q"]*3**e*prod(phi_at_3(j) for j in row["J"])
    s,rs=divmod(A,a)
    t,rt=divmod(S,d)
    assert a>0 and d>0 and not rs and not rt
    for v,j in ((a,k),(d,e)):
        w, rem=divmod(v,3**j)
        assert not rem and w%3 != 0
    L, R = s-13*a, t-13*d
    x,rx=divmod(3*L+2*R,26)
    y,ry=divmod(3*R-2*L,26)
    assert not rx and not ry and (6*x-4*y,4*x+6*y)==(L,R)
    U=B+2*(x*x+y*y)
    assert 26*U==169*(a*a+d*d)+s*s+t*t
    xp,yp=x+3*a,y-2*a
    xq,yq=x+2*d,y+3*d
    xr,yr=xp+2*d,yp+3*d
    assert 2*(xp*xp+yp*yp)==U-C
    assert 2*(xq*xq+yq*yq)==U+C
    assert 2*(xr*xr+yr*yr)==U+B
    u1,v1 = 2*(x*xr-y*yr), 2*(x*yr+y*xr)
    u2,v2 = 2*(xp*xq-yp*yq), 2*(xp*yq+yp*xq)
    n=25+U*U
    assert 25+B*B+u1*u1+v1*v1 == n == 25+C*C+u2*u2+v2*v2
    assert (u2-u1,v2-v1)==(24*a*d,10*a*d)
    assert H<n<=2*H and (U%64,U%3)==(27,2)
    for i,b in enumerate(E,1):
        for j,p in enumerate(F,1):
            q2=p*p
            residue=(pow(U,2,q2)-pow(3,b,q2))%q2
            bit=(i&j).bit_count()&1
            assert (residue%p==0 and residue!=0) if bit else (residue%p!=0)
        for p in I:
            assert pow(U,2,p)!=pow(3,b,p)
    assert U%2**32==tag and 10**18*n//H==height
    assert sha256(format(U,'x').encode()).hexdigest()==row["expected_U_hex_sha256"]
    ns.add(n)
    print(f"D13 seven rows: v3(a)={k}, v3(d)={e}; all 49 exact cells, 42 inert tests and both norms PASS")
assert len(ns)==2

